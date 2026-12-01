"""Build docs/calendars.html, the live calibration page, from the engine:  python3 build_web.py ../docs/calendars.html"""
import sys, os, json, tempfile, subprocess
here = os.path.dirname(os.path.abspath(__file__))
tdir = tempfile.mkdtemp(); tmp = os.path.join(tdir, 'data.json'); tmp2 = os.path.join(tdir, 'pack.json')
env = {k: v for k, v in os.environ.items() if k not in ('AME_PACK', 'AME_EDITION')}
subprocess.run([sys.executable, os.path.join(here, 'export_web.py'), tmp], check=True, stdout=subprocess.DEVNULL, env=env)
# the Invisible Planet Pack (optional): its 30 sheets and their sky figures, shown on request
subprocess.run([sys.executable, os.path.join(here, 'export_web.py'), tmp2], check=True, stdout=subprocess.DEVNULL, env=dict(env, AME_PACK='invisible'))
d, p = json.load(open(tmp)), json.load(open(tmp2))
d['pack'] = p['sheets']
for k in ('rate', 'radius', 'pairs'): d['sky'][k].update(p['sky'][k])
d['sky']['still'] = p['sky']['still']
json.dump(d, open(tmp, 'w'), separators=(',', ':'))
page = open(os.path.join(here, 'web', 'calendars_template.html'), encoding='utf-8').read()
data = open(tmp).read().replace('</', '<\\/')
assert page.count('/*DATA*/') == 1
open(sys.argv[1], 'w', encoding='utf-8').write(page.replace('/*DATA*/', data))
