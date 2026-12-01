"""Build docs/calendars.html, the live calibration page, from the engine:  python3 build_web.py ../docs/calendars.html"""
import sys, os, json, tempfile, subprocess
here = os.path.dirname(os.path.abspath(__file__))
tmp = os.path.join(tempfile.mkdtemp(), 'data.json')
subprocess.run([sys.executable, os.path.join(here, 'export_web.py'), tmp], check=True, stdout=subprocess.DEVNULL)
page = open(os.path.join(here, 'web', 'calendars_template.html'), encoding='utf-8').read()
data = open(tmp).read().replace('</', '<\\/')
assert page.count('/*DATA*/') == 1
open(sys.argv[1], 'w', encoding='utf-8').write(page.replace('/*DATA*/', data))
