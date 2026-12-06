#!/usr/bin/env python3
"""Tests for ctab.py Packages-folder support. Builds a fake My Tableau Repository with data app packages laid out as
Tableau Desktop keeps them (Packages/<id>/content + Packages/<id>/extensions/data-app.trex), then checks:
detection, flattening, read_manifest on the result, the 'two packages' refusal, the packages listing, that the
source folder is untouched, and that a plain viz-extension folder and a .twbx still take their old routes.
No network, no account. Run:  python -P tools/test_ctab_packages.py"""
import importlib.util, io, os, sys, tempfile, zipfile, contextlib
from pathlib import Path

spec = importlib.util.spec_from_file_location('ctab', Path(__file__).resolve().parent / 'ctab.py')
ctab = importlib.util.module_from_spec(spec); spec.loader.exec_module(ctab)

TREX = '''<?xml version="1.0" encoding="utf-8"?>
<manifest manifest-version="0.1" xmlns="http://www.tableau.com/xml/extension_manifest">
  <dashboard-extension id="com.example.{id}" extension-version="1.0.0">
    <default-locale>en_US</default-locale><name resource-id="name"/><description>Test app</description>
    <author name="" email="" organization="" website=""/><min-api-version>1.4</min-api-version>
    <source-location><url>index.html</url></source-location><icon/><permissions><permission>full data</permission></permissions>
  </dashboard-extension>
  <resources><resource id="name"><text locale="en_US">{name}</text></resource></resources>
</manifest>'''

fails, checks = [], 0
def check(cond, label):
    global checks; checks += 1
    print(('PASS ' if cond else 'FAIL ') + label)
    if not cond: fails.append(label)

def make_pkg(root, pid, name):
    p = root / pid
    (p / 'content' / 'assets').mkdir(parents=True)
    (p / 'extensions').mkdir()
    (p / 'content' / 'index.html').write_text('<html><script src="assets/app.js"></script></html>')
    (p / 'content' / 'assets' / 'app.js').write_text('console.log(1)')
    (p / 'extensions' / 'data-app.trex').write_text(TREX.format(id=pid, name=name), encoding='utf-8')
    return p

home = Path(tempfile.mkdtemp())
pk = home / 'OneDrive' / 'Documents' / 'My Tableau Repository' / 'Packages'
pk.mkdir(parents=True)
a = make_pkg(pk, 'pkg-aaa', 'Sales Pulse')
before = sorted(str(x.relative_to(a)) for x in a.rglob('*'))

check(ctab.is_package_folder(a), 'a Packages/<id> folder is detected')
check(not ctab.is_package_folder(pk), 'the Packages folder itself is not a package')
check(ctab.holds_packages(pk), 'a Packages folder holding one package is detected')

out = Path(ctab.unpack_package_folder(str(a)))
check((out / 'index.html').is_file() and (out / 'assets' / 'app.js').is_file() and (out / 'data-app.trex').is_file(),
      'flattened: index.html, assets/app.js and the .trex sit at the root')
root, files, skipped = ctab.read_folder(str(out))
m = ctab.read_manifest(files)
check(m['entry_path'] == 'index.html' and m['name'] == 'Sales Pulse', f'read_manifest accepts it (entry {m["entry_path"]}, name {m["name"]})')

out2 = Path(ctab.unpack_package_folder(str(pk)))
check((out2 / 'index.html').is_file(), 'passing the Packages folder with one package picks that package')

check(sorted(str(x.relative_to(a)) for x in a.rglob('*')) == before, 'source package folder is unchanged')

# Negative control: without the new step, the raw folder fails read_manifest (the bug this fixes).
_, rawfiles, _ = ctab.read_folder(str(a))
try:
    ctab.read_manifest(rawfiles); raw_ok = True
except ctab.CtabError:
    raw_ok = False
check(not raw_ok, 'control: the raw package folder alone is refused by read_manifest (so the new step is what makes it work)')

make_pkg(pk, 'pkg-bbb', 'Second App')
try:
    ctab.unpack_package_folder(str(pk)); refused = False
except ctab.CtabError as e:
    refused = 'pkg-aaa' in str(e) and 'pkg-bbb' in str(e)
check(refused, 'a Packages folder with two packages is refused and names both')

# packages listing finds the OneDrive Documents repository
old = Path.home
Path.home = staticmethod(lambda: home)
try:
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        ctab.cmd_packages()
    txt = buf.getvalue()
finally:
    Path.home = old
print(txt)
check('2 data app packages' in txt and 'Sales Pulse' in txt and 'Second App' in txt and 'ctab.py upload' in txt,
      'packages lists both apps by name with an upload line')

# Celia's real install (seen 12/05/2026): Packages/<id>/ also holds a manifest.json, the .trex is a
# worksheet-extension, and the app's files sit in content/src/. It must list by name and flatten the same way.
c = pk.parent.parent.parent.parent / 'celia-home' / 'OneDrive' / 'Documents' / 'My Tableau Repository' / 'Packages'
c.mkdir(parents=True)
cp = c / 'loss-leader-market-basket-and-cohort-analysis-b44402d6'
(cp / 'content' / 'src').mkdir(parents=True); (cp / 'extensions').mkdir()
(cp / 'manifest.json').write_text('{"id": "loss-leader-market-basket-and-cohort-analysis-b44402d6"}')
(cp / 'content' / 'index.html').write_text('<!doctype html><html><head><link rel="stylesheet" href="src/styles.css" /></head><body>'
                                          '<div id="app"></div><script src="src/tableau.extensions.1.latest.min.js"></script>'
                                          '<script src="src/app.js"></script></body></html>')
for f in ('app.js', 'styles.css', 'tableau.extensions.1.latest.min.js'):
    (cp / 'content' / 'src' / f).write_text('/* */')
(cp / 'extensions' / 'data-app.trex').write_text('''<?xml version="1.0" encoding="utf-8"?>
<manifest manifest-version="0.1" xmlns="http://www.tableau.com/xml/extension_manifest">
  <worksheet-extension id="com.tableau.mcp.loss-leader-market.basket-and-cohort-analysis.b44402d6" extension-version="1.0.0">
    <default-locale>en_US</default-locale>
    <name resource-id="name" />
    <description>Tableau data app: queries its published datasource live via the Extensions API.</description>
    <author name="Tableau MCP" email="noreply@tableau.com" website="https://www.tableau.com" />
    <min-api-version>1.11</min-api-version>
    <source-location><url>index.html</url></source-location>
    <icon>iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNkYAAAAAYAAjCB0C8AAAAASUVORK5CYII=</icon>
    <permissions><permission>full data</permission></permissions>
    <encoding id="field">
      <display-name>Data</display-name>
      <role-spec><role-type>discrete-dimension</role-type><role-type>discrete-measure</role-type>
        <role-type>continuous-dimension</role-type><role-type>continuous-measure</role-type></role-spec>
      <fields max-count="50" /><encoding-icon token="level" />
    </encoding>
  </worksheet-extension>
  <resources><resource id="name"><text locale="en_US">Loss Leader Market Basket and Cohort Analysis</text></resource></resources>
</manifest>''', encoding='utf-8')
co = Path(ctab.unpack_package_folder(str(cp)))
cfiles = sorted(str(x.relative_to(co)).replace(os.sep, '/') for x in co.rglob('*') if x.is_file())
check(cfiles == ['data-app.trex', 'index.html', 'src/app.js', 'src/styles.css', 'src/tableau.extensions.1.latest.min.js'],
      f'real Desktop layout (manifest.json beside content/) flattens to the app alone ({cfiles})')

# The upload line `packages` prints must run as printed from the repo root (python tools/ctab.py ...), not name a
# ctab.py that is not there. Run the real command the way a partner does.
import subprocess
repo = Path(__file__).resolve().parent.parent
env = dict(os.environ, USERPROFILE=str(c.parent.parent.parent.parent), HOME=str(c.parent.parent.parent.parent))
r = subprocess.run([sys.executable, os.path.join('tools', 'ctab.py'), 'packages'], cwd=repo, env=env, capture_output=True, text=True)
print(r.stdout + r.stderr)
up = [l.strip() for l in r.stdout.splitlines() if ' upload "' in l]
script = up[0].split()[1] if up else ''
check(r.returncode == 0 and 'Loss Leader Market Basket and Cohort Analysis' in r.stdout and up and (repo / script).is_file(),
      f'the printed upload line names a script that exists from the repo root ({script or "no upload line"})')

# Old routes untouched: a plain viz extension folder is not treated as a package
v = home / 'vizext'; v.mkdir()
(v / 'index.html').write_text('<html></html>')
(v / 'ext.trex').write_text(TREX.format(id='viz', name='Viz'), encoding='utf-8')
check(not ctab.holds_packages(str(v)), 'a plain extension folder is not mistaken for a package')

# .twbx route still unpacks
tw = home / 'App.twbx'
with zipfile.ZipFile(tw, 'w') as z:
    z.writestr('App.twb', '<workbook/>')
    z.writestr('Packages/pkg-zzz/content/index.html', '<html></html>')
    z.writestr('Packages/pkg-zzz/extensions/data-app.trex', TREX.format(id='zzz', name='Twbx App'))
o3 = Path(ctab.unpack_data_app(str(tw)))
check((o3 / 'index.html').is_file() and (o3 / 'data-app.trex').is_file(), '.twbx route still unpacks as before')

# End to end: `upload <package folder>` sends the flattened files, with the stub API standing in for C-Tableau
sent = {}
def fake_call(method, path, body=None, **kw):
    if method == 'POST' and path == '/extensions':
        sent['body'] = body; return {'id': 'ext-test'}
    if path.endswith('/submit'):
        return {'status': 'approved', 'visibility': 'private', 'auto_approved': True}
    return {}
ctab.call = fake_call
ctab.put_all = lambda ext_id, files: sent.setdefault('put', [f['path'] for f in files])
with contextlib.redirect_stdout(io.StringIO()):
    ctab.cmd_upload(str(a))
paths = sorted(f['path'] for f in sent.get('body', {}).get('files', []))
check(paths == ['assets/app.js', 'data-app.trex', 'index.html'] and sent['body'].get('entry_path') == 'index.html',
      f'upload <package folder> sends the flattened app (files {paths})')

print(f'\n{checks} checks, {len(fails)} failed')
if checks < 15: print('RED: fewer checks than declared (15)'); sys.exit(1)
sys.exit(1 if fails else 0)
