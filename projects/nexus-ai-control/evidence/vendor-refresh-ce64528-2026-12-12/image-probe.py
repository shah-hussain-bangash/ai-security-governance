from pathlib import Path
import datetime, hashlib, json, subprocess
root=Path(__file__).resolve().parents[1]
base=root/'outputs/github-publication-evidence/ce64528'
config=root/'work/vendor-image-identity-config-readonly-20261212'
config.mkdir(exist_ok=False)
results=[]
for folder,receipt in [('pilot-image-evidence','build-evidence.json'),('candidate-image-evidence','candidate-build-evidence.json')]:
    build=json.loads((base/folder/receipt).read_bytes())
    sbom=json.loads((base/folder/'sbom.syft.json').read_bytes())
    metadata=sbom['source']['metadata']
    identities={'recorded_build_identifier':build['local_image_id'], 'sbom_config_image_id':metadata['imageID'], 'sbom_manifest_digest':metadata['manifestDigest']}
    for kind,identifier in identities.items():
        response=subprocess.run(['C:/Program Files/Docker/Docker/resources/bin/docker.exe','--config',str(config),'image','inspect',identifier,'--format','{{.Id}}'],capture_output=True,text=True,timeout=20)
        outcome='available' if response.returncode==0 else 'not_found_for_identifier' if 'No such image:' in response.stderr else 'probe_blocked_or_failed'
        results.append({'image_path':folder,'identifier_kind':kind,'identifier':identifier,'exit_code':response.returncode,'result':outcome,'returned_id':response.stdout.strip() if response.returncode==0 else None,'stderr':response.stderr.strip()})
out={'checked_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'application_source':'ce645280d3252b027fe0e067264292825175ac88','results':results,'successful_lookups':sum(r['result']=='available' for r in results),'scope':'Read-only identifier lookups using a new empty task Docker configuration. Build receipt, SBOM config and manifest are distinct identifiers; failed lookups are not filesystem absence or vulnerability applicability evidence. No pull, build, container, service, credential or settings change. Earlier two build-identifier probes retain their narrower scope.'}
(root/'work/vendor-image-identity-probe-readonly-20261212.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out))
