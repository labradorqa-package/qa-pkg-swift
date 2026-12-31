"""스캔 결과를 expected.json 과 대조한다. 다른 점이 있으면 종료 코드 1.
사용: python3 tools/check.py <libraryOutput.json | *_scanOutput.zip> [--no-dev]
--no-dev: 개발용 의존성을 제외하고 스캔한 결과를 대조할 때"""
import json
import sys
import zipfile
from pathlib import Path

NO_DEV = '--no-dev' in sys.argv
ROOT = Path(__file__).resolve().parent.parent
src = Path(sys.argv[1])
if src.suffix == '.zip':
    with zipfile.ZipFile(src) as z:
        out = json.loads(z.read(next(n for n in z.namelist() if n.endswith('libraryOutput.json'))))
        # CMake 의 FetchContent · CPM 결과는 다른 파일에 들어 있다
        for n in z.namelist():
            if n.endswith('buildScriptOutput.json'):
                out['dependencies'] += json.loads(z.read(n))
else:
    out = json.loads(src.read_text())

expected = json.loads((ROOT / 'expected.json').read_text())['folders']
actual = {}
for f in out['dependencies']:
    if '/' not in f['file']:
        continue
    folder = actual.setdefault(f['file'].split('/')[0], {})
    for d in f.get('dependencies') or []:
        k = (d['artifactId'].lower(), d.get('version'))
        row = ('direct' if d['depth'] == 1 else 'transitive', 'dev' if d.get('scope') in ('dev', 'test') else 'prod')
        old = folder.get(k)
        # 여러 파일에서 나오면 직접, 운영용을 우선한다
        folder[k] = row if not old else ('direct' if 'direct' in (row[0], old[0]) else 'transitive', 'prod' if 'prod' in (row[1], old[1]) else 'dev')

bad = 0
for folder in sorted(set(expected) | set(actual)):
    spec = expected.get(folder, {})
    want = {(p['name'].lower(), p['version']): p for p in spec.get('packages', []) if not (NO_DEV and p['scope'] == 'dev')}
    have = {k: v for k, v in actual.get(folder, {}).items() if k[0] not in [o.lower() for o in spec.get('optional', [])]}
    diffs = [f'빠짐 {n}@{v}' for n, v in sorted(want.keys() - have.keys())]
    diffs += [f'더 나옴 {n}@{v}' for n, v in sorted(have.keys() - want.keys(), key=str)]
    for k in sorted(want.keys() & have.keys()):
        for label, w, h in zip(('직접/하위', '개발용'), (want[k]['relation'], want[k]['scope']), have[k]):
            if w != h:
                diffs.append(f'{k[0]} {label}: 정답 {w}, 결과 {h}')
    bad += len(diffs)
    print(f"{'일치' if not diffs else '다름'}  {folder}  (정답 {len(want)}개, 버전 일치 {len(want.keys() & have.keys())}개)")
    for d in diffs:
        print('      -', d)
sys.exit(1 if bad else 0)
