import sys, os, importlib
sys.path.insert(0, '/tmp/tw/gen')
os.environ['PLAYWRIGHT_BROWSERS_PATH'] = '/opt/pw-browsers'
from playwright.sync_api import sync_playwright
from base import page

mod, w, h, outdir = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
only = sys.argv[5:]
m = importlib.import_module(mod)
os.makedirs(outdir, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg = b.new_page(viewport={'width': w, 'height': h}, device_scale_factor=2)
    for name, body in m.P.items():
        if only and name not in only: continue
        hh = getattr(m, 'H', {}).get(name, h)
        pg.set_viewport_size({'width': w, 'height': hh})
        html = page(body, w, hh, getattr(m, 'EXTRA', ''))
        fn = f'/tmp/tw/html/{name}.html'
        os.makedirs('/tmp/tw/html', exist_ok=True)
        open(fn, 'w').write(html)
        pg.goto('file://' + fn); pg.wait_for_timeout(500)
        tmp=f'/tmp/tw/_big_{name}.png'
        pg.screenshot(path=tmp, clip={'x': 0, 'y': 0, 'width': w, 'height': hh})
        from PIL import Image
        Image.open(tmp).convert('RGB').resize((w, hh), Image.LANCZOS).save(f'{outdir}/{name}.png', optimize=True)
        print('ok', name)
    b.close()
