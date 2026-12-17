"""Verify a pinned public evidence export; no application execution or dependency install.

Use Python without -O: the frozen verifier uses assertions. This is a consistency
check of trusted pinned code, not a security boundary for arbitrary Python.
"""
from pathlib import Path
import argparse, datetime, hashlib, json, os, shutil, subprocess, sys, tempfile, zipfile

PIN='c459de06b157a643bfe34fbfb2856dee0285f9cb'
PRODUCT='7309990cb39bea01586ea3fa5651871504814d56'
FOLDER='projects/nexus-ai-control/evidence/forced-surface-7309990-2026-12-17'
p=argparse.ArgumentParser()
p.add_argument('--security-checkout',type=Path,required=True)
p.add_argument('--application-checkout',type=Path,required=True)
p.add_argument('--scratch-parent',type=Path,required=True)
p.add_argument('--output',type=Path,required=True)
args=p.parse_args()
if sys.flags.optimize:
    raise SystemExit('Run without -O: assertion checks must remain enabled.')
repo=args.security_checkout.resolve(strict=True)
app=args.application_checkout.resolve(strict=True)
parent=args.scratch_parent.resolve(strict=True)
gitbase=['git','-c','safe.directory='+repo.as_posix(),'-c','core.longpaths=true']
def git(*parts):
    return subprocess.check_output(gitbase+list(parts),cwd=repo)
before=git('status','--porcelain')
manifest=git('show',PIN+':'+FOLDER+'/manifest.json')
root=Path(tempfile.mkdtemp(prefix='nexus-evidence-export-',dir=parent)).resolve()
if root.parent!=parent or root.is_symlink():
    raise RuntimeError('Unexpected scratch root')
checks=[]
try:
    archive=root/'packet.zip'
    subprocess.run(gitbase+['archive','--format=zip','--output='+str(archive),PIN,'--',FOLDER],cwd=repo,check=True,capture_output=True)
    exported=root/'export'
    exported.mkdir()
    with zipfile.ZipFile(archive) as z:
        for entry in z.infolist():
            target=(exported/entry.filename).resolve()
            if not target.is_relative_to(exported) or (entry.external_attr>>16)&0o170000==0o120000:
                raise RuntimeError('Unsafe archive member')
        z.extractall(exported)
    packet=exported/FOLDER
    if (packet/'manifest.json').read_bytes()!=manifest or any(exported.rglob('.git')):
        raise RuntimeError('Export must match pin and contain no Git metadata')
    empty=root/'empty-cwd'
    empty.mkdir()
    def verify(name,source=False,expected_failure=None):
        cmd=[sys.executable,'-I','-B',str(packet/'verify.py')]
        if source:
            cmd+=['--application-checkout',str(app)]
        result=subprocess.run(cmd,cwd=empty,capture_output=True,text=True,timeout=90)
        record={'name':name,'exit_code':result.returncode,'application_binding_requested':source}
        if expected_failure:
            if result.returncode==0 or expected_failure not in result.stderr:
                raise RuntimeError('Damaged export was not rejected as expected: '+name)
            record.update(expected_rejection=True,error=expected_failure)
        else:
            if result.returncode:
                raise RuntimeError('Verification failed: '+name+' '+result.stderr)
            summary=json.loads(result.stdout)
            if summary['application_source']!=PRODUCT or summary['source_binding_checked']!=source or summary['payload_hashes']!=128 or summary['production_acceptance']:
                raise RuntimeError('Unexpected verification scope')
            record['summary']=summary
        checks.append(record)
    verify('export-only consistency')
    verify('export plus existing application Git source binding',source=True)
    payload=packet/'ci-completion.json'
    original=payload.read_bytes()
    try:
        payload.write_bytes(original+b' ')
        verify('changed payload',expected_failure='AssertionError: ci-completion.json')
    finally:
        payload.write_bytes(original)
    capture=packet/'captures/forced-motion-320-dark-close.png'
    original=capture.read_bytes()
    try:
        capture.unlink()
        verify('missing capture',expected_failure='FileNotFoundError')
    finally:
        capture.write_bytes(original)
    # Direct restored-byte verification; no need to rerun every report assertion.
    m=json.loads(manifest)
    if not all(hashlib.sha256((packet/n).read_bytes()).hexdigest()==h for n,h in m['files_sha256'].items()):
        raise RuntimeError('Restored export differs')
    if git('status','--porcelain')!=before:
        raise RuntimeError('Original security checkout changed')
finally:
    # Only this exact, newly created child is removed; no primary state is read.
    if root.parent!=parent or not root.name.startswith('nexus-evidence-export-') or root.is_symlink():
        raise RuntimeError('Refusing unexpected cleanup target')
    shutil.rmtree(root)
out={'checked_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'application_source':PRODUCT,'packet_commit':PIN,'packet_folder':FOLDER,'manifest_sha256':hashlib.sha256(manifest).hexdigest(),'driver_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'python':sys.version.split()[0],'checks':checks,'check_count':len(checks),'unexpected_failures':0,'expected_rejections':2,'export_has_git_metadata':False,'existing_application_checkout_used_for_source_binding':True,'fresh_application_install_or_runtime_test':False,'scratch_removed':not root.exists(),'source_packet_unchanged':True,'production_acceptance':False,'images':'HOLD/HOLD','independent_bilingual_review':'PENDING BY USER DECISION','limits':'Local pinned export consistency and two corruption probes; not a remote download, clean application install, application execution, independent provenance, acceptance or arbitrary-code isolation.'}
args.output.write_bytes((json.dumps(out,indent=2)+'\n').encode())
print(json.dumps(out))
