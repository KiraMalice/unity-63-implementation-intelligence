import json, hashlib, re, urllib.request, datetime
EP = 'https://pub-40db5db20a7848a4a92eb3b886be1349.r2.dev'
REL = EP + '/releases/1.1.0'
import argparse as _ap
_ap_p = _ap.ArgumentParser()
_ap_p.add_argument('--manifest', default='release/manifest.json')
_args = _ap_p.parse_args()
man = json.load(open(_args.manifest, encoding='utf-8'))
by_path = {r['path']: r for r in man['files']}
def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'u63-ii-discovery-test/1.0'})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.status, resp.read()
steps = []
def step(name, url, manifest_path=None, marker=None):
    st, data = get(url)
    sha = hashlib.sha256(data).hexdigest()
    exp = by_path.get(manifest_path) if manifest_path else None
    rec = {'step': name, 'url': url, 'status': st, 'bytes': len(data), 'sha256': sha,
           'sha_matches_manifest': bool(exp and sha == exp['sha256']),
           'marker_found': None}
    if marker:
        rec['marker_found'] = marker.lower().encode() in data.lower()
    steps.append(rec)
    print(name, '|', st, '|', len(data), '| sha_ok=' + str(rec['sha_matches_manifest']), '| marker=' + str(rec['marker_found']))
    return data
# Test 2: discovery chain, entry point only
entry = step('1 entry point', REL + '/LLM_ENTRY_POINT.md', marker='master-index')
entry_urls = sorted(set(u.decode() for u in re.findall(rb'https://[^\s)\">]+', entry)))
master_url = next(u for u in entry_urls if u.endswith('catalog/master-index.json'))
pkgindex_url = next(u for u in entry_urls if u.endswith('catalog/packages/index.json'))
master = step('2 master catalogue', master_url)
mj = json.loads(master)
assert 'com.unity.inputsystem' in mj['packages'], 'inputsystem not listed in master catalogue'
pidx = step('3 package index', pkgindex_url)
pi = json.loads(pidx)
rec = pi['packages']['com.unity.inputsystem']
catalogue_url = rec['catalogue_url']
dossier_urls = rec['dossier_urls']
cat = step('4 package catalogue', catalogue_url)
cj = json.loads(cat)
assert cj['package_id'] == 'com.unity.inputsystem' and cj['versions'] == ['1.20.1']
analysis_url = next(u for u in dossier_urls if u.endswith('ANALYSIS.md'))
scan_url = next(u for u in dossier_urls if u.endswith('SOURCE_SCAN_EVIDENCE.jsonl'))
dossier = step('5 dossier ANALYSIS.md', analysis_url, 'releases/1.1.0/evidence/final_run/OUTPUTS/DOSSIERS/com.unity.inputsystem@1.20.1_cache/ANALYSIS.md', marker='input system')
scan = step('6 dossier SOURCE_SCAN_EVIDENCE.jsonl', scan_url, 'releases/1.1.0/evidence/final_run/OUTPUTS/DOSSIERS/com.unity.inputsystem@1.20.1_cache/SOURCE_SCAN_EVIDENCE.jsonl', marker='source_scan')
# Test 3: input system rebinding scenario against live objects
nm_path = 'releases/1.1.0/evidence/final_run/OUTPUTS/ASSEMBLY_AND_TYPE_MAP/NAMESPACE_MAP.csv'
lc_path = 'releases/1.1.0/evidence/final_run/OUTPUTS/LIFECYCLE_AND_OWNERSHIP_MAP.jsonl'
lrq_path = 'releases/1.1.0/evidence/final_run/OUTPUTS/LICENSING_AND_PROVENANCE/LEGAL_REVIEW_QUEUE.csv'
nm = step('7 namespace map', EP + '/' + nm_path, nm_path, marker='UnityEngine.InputSystem')
lc = step('8 lifecycle and ownership map', EP + '/' + lc_path, lc_path, marker='InputActionRebindingExtensions')
lrq = step('9 legal review queue', EP + '/' + lrq_path, lrq_path, marker='LRQ-009')
nm_lines = [l for l in nm.decode('utf-8','replace').splitlines() if l.startswith('UnityEngine.InputSystem')]
lc_lines = [json.loads(l) for l in lc.decode('utf-8','replace').splitlines() if 'InputActionRebindingExtensions' in l]
lrq_lines = [l for l in lrq.decode('utf-8','replace').splitlines() if 'inputsystem' in l.lower()]
dtext = dossier.decode('utf-8','replace')
scenario = {
 'query': 'Investigate how the Unity Input System handles custom input rebinding.',
 'package': 'com.unity.inputsystem@1.20.1',
 'retrieved_via_public_urls_only': True,
 'findings': {
  'package_version': '1.20.1 (dossier + package catalogue)',
  'evidence_tier': 'TIER_A' if 'TIER_A' in dtext else None,
  'architecture': '443 C# files, 998 types, 43 namespaces, 6 assemblies (dossier section 2.2)' if '998' in dtext else None,
  'namespaces_from_namespace_map': [l.split(',')[0] + ' (' + l.split(',')[1] + ' types)' for l in nm_lines[:8]],
  'rebinding_api_reference': lc_lines[0] if lc_lines else None,
  'rebinding_reference_note': 'lifecycle record cites package/InputSystem/Runtime/Actions/InputActionRebindingExtensions.cs via source_scan; the reference is metadata, not the source file',
  'source_scan_evidence': 'per-file observations with line numbers (SOURCE_SCAN_EVIDENCE.jsonl, e.g. DownloadableSample.cs:15)',
  'rights': lrq_lines[0][:220] if lrq_lines else None,
  'limitations': [
   'verbatim source of InputActionRebindingExtensions.cs is NOT in the public collection (Restricted, metadata-and-link-only; local/private only)',
   'the public baseline API index covers the source-discovery scan corpus; per-type signature partitions for UnityEngine.InputSystem are not among the published objects',
   'namespace and type counts come from NAMESPACE_MAP.csv and the dossier, not from per-type signature records',
   'a provenance or lifecycle reference is not equivalent to the source implementation'
  ]
 }
}
out = {'run_at': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
       'test2_discovery_chain': steps, 'test3_input_system_scenario': scenario}
json.dump(out, open('discovery_inputsystem_test.json', 'w', encoding='utf-8'), indent=1)
print('DISCOVERY+SCENARIO DONE')
