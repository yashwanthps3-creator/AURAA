import os, subprocess, sys, time
sys.path.insert(0, os.path.dirname(__file__))
from _browser import launch
from playwright.sync_api import sync_playwright
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
srv = subprocess.Popen([sys.executable, '-m', 'http.server', '8765', '--bind', '127.0.0.1'], cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
ok = True
try:
    time.sleep(1)
    with sync_playwright() as p:
        b = launch(p)
        ctx = b.new_context(viewport={'width': 390, 'height': 844})
        pg = ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto('http://127.0.0.1:8765/'); pg.evaluate('navigator.serviceWorker.ready.then(() => 1)'); pg.reload(); pg.wait_for_timeout(500)
        m = pg.evaluate("fetch('manifest.webmanifest').then(r=>r.json()).then(j=>j.name)")
        print('manifest', m); ok &= m == 'AURA'
        ctx.set_offline(True); pg.reload(); pg.wait_for_timeout(500)
        txt = pg.inner_text('h1'); print('offline h1:', txt); ok &= len(txt) > 0
        ok &= not errs; print('errors', errs)
        b.close()
finally:
    srv.terminate()
print('OFFLINE TEST', 'PASS' if ok else 'FAIL'); sys.exit(0 if ok else 1)
