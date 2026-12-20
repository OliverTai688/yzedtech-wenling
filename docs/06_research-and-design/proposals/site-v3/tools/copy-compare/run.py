import json, subprocess, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from spec import SHOTS
D = pathlib.Path(__file__).parent
LIB = (D / 'lib.js').read_text()
CDP = '/private/tmp/claude-501/s/012959542033/scratchpad/v3/cdp.mjs'
only = sys.argv[1:]
(D / 'out').mkdir(exist_ok=True)
for k, s in SHOTS.items():
    if only and k not in only: continue
    for mode in ('before', 'after'):
        extra = s.get(mode, '') + (s.get('after_tail', '') if mode == 'after' else '')
        off = s['off']
        go = f"__go({off}, {json.dumps(s.get('sel'))})" if off < 9999 else "(scrollTo(0,0),0)"
        js = ("(async () => { for (let y = 0; y < document.body.scrollHeight; y += 800) { scrollTo(0, y); await new Promise(r => setTimeout(r, 90)); } scrollTo(0,0); "
              + LIB + "; " + s.get('pre', '') + f" const r = __rep({json.dumps(s['pairs'], ensure_ascii=False)}, '{mode}'); " + extra
              + f" await new Promise(r => setTimeout(r, 300)); const y = {go}; window.__res = {{ r, y }}; return 1; }})()")
        job = [{'url': s['url'], 'width': s['w'], 'height': s['h'], 'wait': 3500 if s['url'].startswith('http') else 1200,
                'eval': js, 'metric': str(D / 'res.js'), 'out': str(D / 'out' / f'{k}-{mode}.jpg')}]
        (D / 'job.json').write_text(json.dumps(job, ensure_ascii=False))
        o = subprocess.run(['node', CDP, str(D / 'job.json')], capture_output=True, text=True).stdout
        line = next((l for l in o.splitlines() if l.startswith('{')), '{}')
        print(k, mode, json.loads(line).get('metric'))
