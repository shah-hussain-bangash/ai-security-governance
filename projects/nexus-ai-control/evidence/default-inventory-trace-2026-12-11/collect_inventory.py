"""Reproduce a bounded trace from immutable NEXUS evidence, without Docker/network."""
import argparse, base64, hashlib, json, subprocess
from pathlib import Path

REV = '2383cbd5adf86a5ea1a55dc8f1d3f3dd33fb89f5'
BASE = 'projects/nexus-ai-control/evidence/procurement-409cf90-2026-12-10/'
VENDOR = 'projects/nexus-ai-control/evidence/default-high-vendor-2026-12-11/vendor-review.json'
SOURCE = '409cf909b45505c3028e57ade63c28e815c6a32c'

def sha(raw): return hashlib.sha256(raw).hexdigest()
def require(condition, message):
    if not condition: raise ValueError(message)
def decoded(raw, expected):
    value = base64.b64decode(raw, validate=True)
    require('sha256:' + sha(value) == expected, 'Embedded image identity mismatch')
    return json.loads(value)

def collect(repository):
    inputs = {}
    def read(path):
        raw = subprocess.check_output(['git', '-c', 'safe.directory=' + repository.as_posix(),
                                       'show', REV + ':' + path], cwd=repository)
        inputs[path] = sha(raw)
        return json.loads(raw), raw
    build, _ = read(BASE + 'pilot-image-evidence/build-evidence.json')
    sbom, sb = read(BASE + 'pilot-image-evidence/sbom.syft.json')
    scan, sc = read(BASE + 'pilot-image-evidence/vulnerabilities.json')
    vendor, _ = read(VENDOR)
    require(sha(sb) == build['sbom_sha256'] and sha(sc) == build['scan_sha256'], 'Scan/SBOM hash mismatch')
    metadata = sbom['source']['metadata']
    manifest = decoded(metadata['manifest'], metadata['manifestDigest'])
    config = decoded(metadata['config'], metadata['imageID'])
    require(manifest['config']['digest'] == metadata['imageID'], 'Manifest/config linkage mismatch')
    require(build['image_inventory_identity'] == {k: metadata[k] for k in ['imageID','manifestDigest','repoDigests']}, 'Build/inventory identity mismatch')
    require(any(x.endswith('@' + build['local_image_id']) for x in metadata['repoDigests']), 'Recorded repository association missing')
    rows = [m for m in scan['matches'] if m['vulnerability']['severity'] == 'High']
    rowkeys = {(m['vulnerability']['id'],m['artifact']['id'],m['artifact']['name'],m['artifact']['version']) for m in rows}
    require(rowkeys == {(r['cve'],r['sbom_artifact_id'],r['package'],r['binary_version']) for r in vendor['rows']}, 'Vendor/scan row mismatch')
    packages = {m['artifact']['id'] for m in rows}
    artifacts = {a['id']:(i,a) for i,a in enumerate(sbom['artifacts'])}
    owned = [(i,j,a,f) for i,a in enumerate(sbom['artifacts']) for j,f in enumerate(a.get('metadata',{}).get('files',[]))]
    queries = {
        'ncurses_infocmp': ('exact', '/usr/bin/infocmp'),
        'mount_helper': ('exact', '/usr/bin/mount'),
        'umount_helper': ('exact', '/usr/bin/umount'),
        'namespace_helper': ('exact', '/usr/bin/nsenter'),
        'acl_library': ('exact', '/usr/lib/x86_64-linux-gnu/libacl.so.1.1.2302'),
        'sqlite_library': ('exact', '/usr/lib/x86_64-linux-gnu/libsqlite3.so.0.8.6'),
        'cxx_library': ('exact', '/usr/lib/x86_64-linux-gnu/libstdc++.so.6.0.33'),
        'perl_archive_tar': ('suffix', '/Archive/Tar.pm'),
        'perl_pod_text': ('suffix', '/Pod/Text.pm'),
        'glibc_conversion_modules': ('prefix', '/usr/lib/x86_64-linux-gnu/gconv/'),
    }
    def matches(path, kind, value):
        return path == value if kind == 'exact' else path.endswith(value) if kind == 'suffix' else path.startswith(value)
    results = {}
    for name,(kind,value) in queries.items():
        package_records = [{'package':a['name'],'artifact_id':a['id'],'json_pointer':f'/artifacts/{i}/metadata/files/{j}','record':f}
                           for i,j,a,f in owned if matches(f['path'],kind,value)]
        file_records = [{'json_pointer':f'/files/{i}','record':f} for i,f in enumerate(sbom['files']) if matches(f['location']['path'],kind,value)]
        results[name] = {'predicate':{'kind':kind,'value':value},'package_records':package_records,'catalog_file_records':file_records,
                         'interpretation':'recorded_in_inventory' if package_records or file_records else 'no_matching_retained_record_not_runtime_absence'}
    package_summary = []
    for aid in sorted(packages):
        i,a = artifacts[aid]
        require(all(m['artifact']['name'] == a['name'] and m['artifact']['version'] == a['version'] for m in rows if m['artifact']['id'] == aid), 'Package identity mismatch')
        package_summary.append({'name':a['name'],'version':a['version'],'artifact_id':aid,'json_pointer':f'/artifacts/{i}',
                                'package_file_records':len(a.get('metadata',{}).get('files',[])),
                                'high_advisories':sorted({m['vulnerability']['id'] for m in rows if m['artifact']['id'] == aid})})
    require(len(rows)==57 and len(packages)==21 and len({m['vulnerability']['id'] for m in rows})==16, 'Coverage mismatch')
    return {'review_date':'2026-12-11','original_scan_date':'2026-12-10','application_source':SOURCE,'evidence_commit':REV,
            'inputs_sha256':inputs,'image_identity':{'build_receipt_image':build['local_image_id'],'config_digest':metadata['imageID'],
            'manifest_digest':metadata['manifestDigest'],'repository_associations':metadata['repoDigests'],
            'embedded_manifest_and_config_hashes_verified':True,'config_user':config['config'].get('User'),
            'boundary':'Build-receipt repository association retained; no raw repository/index manifest is independently reconstructed.'},
            'coverage':{'high_rows':len(rows),'high_packages':len(packages),'high_advisories':16,'catalog_files':len(sbom['files']),
            'all_package_file_records':len(owned)},'packages':package_summary,'queries':results,
            'runtime_probe':{'status':'blocked_exact_image_unavailable','initial_restricted_inspection':'Docker pipe/config access denied',
            'elevated_read_only_inspection':'Docker reachable; No such image for build-receipt image identifier',
            'containers_started':0,'images_pulled_or_built':0},
            'limitations':['Inventory records are historical scanner observations, not a fresh filesystem or execution measurement.',
            'No matching catalog record does not prove absence; catalog scope and package metadata can be incomplete.',
            'File hashes and metadata are copied from the retained SBOM, not independently rehashed from image bytes.',
            'Numeric Syft mode values are preserved without POSIX/setuid decoding; deployed capabilities, mounts and privileges are unmeasured.',
            'Compile flags, function reachability, locale configuration, runtime module paths and configured APT candidates remain unmeasured.',
            'Embedded image config is not compiler/header provenance or a fresh runtime identity proof.',
            'Zero findings closed, no suppression or risk acceptance; adoption HOLD.']}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repository',type=Path,required=True)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    report=collect(args.repository.resolve())
    with args.output.open('x',encoding='utf-8',newline='\n') as stream: stream.write(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps(report['coverage']))
if __name__=='__main__': main()
