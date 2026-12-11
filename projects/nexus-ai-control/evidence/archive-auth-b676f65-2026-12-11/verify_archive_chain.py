"""Offline Ubuntu archive-index verification for retained NEXUS evidence.

Runs only the explicitly supplied verifier. Never installs or executes archive content.
"""
from pathlib import Path
import argparse,datetime,email.utils,hashlib,json,lzma,os,subprocess,tempfile
FINGERPRINT='F6ECB3762474EDA9D21B7022871920D1991BC93C'
KEY_SHA256='aff7b0bd431039349cfd2b8e97e722f360f61dd02f1c2087f911d80c5bd57614'
EXPECTED_CANONICAL_SHA256='c3681b5cb21277708e0cd68c12cbb3aca31ce2908d7066e8a886c76b7ea6babe'
SUITES=('resolute','resolute-updates','resolute-security')
def require(ok,message):
    if not ok:raise ValueError(message)
def sha(raw):return hashlib.sha256(raw).hexdigest()
def fields(raw):
    record={};last=None
    for line in raw.decode('utf-8').splitlines()+['']:
        if not line:
            if record:yield record
            record={};last=None;continue
        if line.startswith((' ','\t')):
            require(last is not None,'invalid_continuation');record[last]+='\n'+line[1:];continue
        key,value=line.split(':',1);require(key not in record,'duplicate_index_field')
        record[key]=value.lstrip();last=key
def release_hashes(raw):
    records=list(fields(raw));require(len(records)==1,'release_record_count');record=records[0];hashes={}
    for line in record['SHA256'].splitlines():
        if not line.strip():continue
        h,size,path=line.split();require(path not in hashes,'duplicate_release_hash_path');hashes[path]=(h,int(size))
    return record,hashes
def verify(root,gpgv,expected,binary_root=None,source_root=None):
    require(sha(json.dumps(expected,sort_keys=True,separators=(',',':')).encode())==EXPECTED_CANONICAL_SHA256,'expected_archive_pin_mismatch')
    root=Path(root).resolve();gpgv=Path(gpgv).resolve();key=root/'archive-key.gpg'
    require(sha(key.read_bytes())==KEY_SHA256,'keyring_pin_mismatch')
    result={'signer':FINGERPRINT,'releases':[],'binary_index_bindings':[],'source_index_bindings':[],'binary_archives_rehashed':0,'source_archives_rehashed':0}
    package_records=[];source_records=[]
    # Only this task's empty home is visible to gpgv; no global/operator keyring.
    with tempfile.TemporaryDirectory(prefix='nexus-archive-verify-',dir=root.parent) as temp:
        scratch=Path(temp);home=scratch/'home';home.mkdir()
        for suite in SUITES:
            output=scratch/(suite+'.Release')
            # Relative paths also work with Git-for-Windows' MSYS gpgv.
            relative=lambda p:os.path.relpath(p,scratch).replace('\\','/')
            run=subprocess.run([str(gpgv),'--homedir','./home','--keyring',relative(key),'--status-fd','1','--output',output.name,relative(root/(suite+'.InRelease'))],cwd=scratch,env={**os.environ,'GNUPGHOME':'./home'},capture_output=True,timeout=30)
            statuses=run.stdout.decode('utf-8',errors='replace').splitlines();valid=[l for l in statuses if l.startswith('[GNUPG:] VALIDSIG ')]
            require(run.returncode==0 and len(valid)==1 and valid[0].split()[2]==FINGERPRINT,'release_signature_invalid')
            require(not any(l.startswith(('[GNUPG:] BADSIG','[GNUPG:] ERRSIG','[GNUPG:] EXPKEYSIG','[GNUPG:] REVKEYSIG')) for l in statuses),'release_signature_invalid')
            record,hashes=release_hashes(output.read_bytes())
            require(record['Origin']=='Ubuntu' and record['Suite']==suite and record['Codename']=='resolute','release_scope_mismatch')
            selected={k:record[k] for k in ['Origin','Suite','Codename','Date','Valid-Until'] if k in record}
            indexes=[]
            for path,kind in [('main/binary-amd64/Packages.xz','Packages'),('main/source/Sources.xz','Sources')]:
                h,size=hashes[path];require(size<=4_000_000,'index_compressed_bound')
                file=root/'indexes'/(suite+'-'+kind+'.xz');raw=file.read_bytes()
                require(len(raw)==size and sha(raw)==h,'index_hash_mismatch')
                with lzma.open(file) as stream:plain=stream.read(32_000_001)
                require(len(plain)<=32_000_000,'index_expansion_bound')
                rows=list(fields(plain));target=package_records if kind=='Packages' else source_records
                target.extend((suite,row) for row in rows)
                indexes.append({'path':path,'sha256':h,'bytes':size,'uncompressed_sha256':sha(plain),'uncompressed_bytes':len(plain)})
            result['releases'].append({'suite':suite,'status':statuses,'inrelease_sha256':sha((root/(suite+'.InRelease')).read_bytes()),'release_sha256':sha(output.read_bytes()),'fields':selected,'indexes':indexes})
    for target in expected['binary']:
        matches=[]
        for suite,row in package_records:
            if (row.get('Package'),row.get('Version'),row.get('Architecture'))!=(target['package'],target['version'],target['architecture']):continue
            require((row['Filename'],int(row['Size']),row['SHA256'])==(target['filename'],target['bytes'],target['sha256']),'binary_index_binding_mismatch')
            matches.append(suite)
        require(bool(matches),'binary_version_not_indexed')
        if binary_root is not None:
            raw=(Path(binary_root)/(target['package']+'.deb')).read_bytes()
            require(len(raw)==target['bytes'] and sha(raw)==target['sha256'],'binary_archive_hash_mismatch');result['binary_archives_rehashed']+=1
        result['binary_index_bindings'].append({**target,'suites':matches})
    for target in expected['source']:
        matches=[]
        for suite,row in source_records:
            if (row.get('Package'),row.get('Version'))!=('rust-coreutils','0.10.0-1ubuntu2~26.04.1'):continue
            for line in row['Checksums-Sha256'].splitlines():
                if not line.strip():continue
                h,size,name=line.split()
                if name!=target['filename']:continue
                require(h==target['sha256'] and int(size)==target['bytes'],'source_index_binding_mismatch');matches.append(suite)
        require(bool(matches),'source_version_not_indexed')
        if source_root is not None:
            raw=(Path(source_root)/target['filename']).read_bytes()
            require(len(raw)==target['bytes'] and sha(raw)==target['sha256'],'source_archive_hash_mismatch');result['source_archives_rehashed']+=1
        result['source_index_bindings'].append({**target,'suites':matches})
    require(len(result['binary_index_bindings'])==4 and len(result['source_index_bindings'])==3,'expected_archive_coverage')
    result['scope']='Pinned vendor key and signed snapshot/index integrity. No Valid-Until field in these snapshots; no anti-rollback/latest-repository guarantee. Optional archives are only rehashed when directories supplied. No source-to-binary proof, configured APT resolution, finding disposition or new image assessment.'
    return result
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--evidence-root',type=Path,required=True);p.add_argument('--gpgv',type=Path,required=True);p.add_argument('--binary-archives',type=Path);p.add_argument('--source-archives',type=Path);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
    expected=json.loads((a.evidence_root/'expected-archives.json').read_text(encoding='utf-8'))
    result=verify(a.evidence_root,a.gpgv,expected,a.binary_archives,a.source_archives)
    with a.output.open('x',encoding='utf-8',newline='\n') as f:json.dump(result,f,indent=2);f.write('\n')
    print(json.dumps({'valid_signatures':len(result['releases']),'binary_index_bindings':len(result['binary_index_bindings']),'source_index_bindings':len(result['source_index_bindings']),'binary_archives_rehashed':result['binary_archives_rehashed'],'source_archives_rehashed':result['source_archives_rehashed']}))
