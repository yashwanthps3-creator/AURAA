import os, subprocess, sys, time
sys.path.insert(0, os.path.dirname(__file__))
from _browser import launch
from playwright.sync_api import sync_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
SHOTS = os.path.join(os.path.dirname(__file__), 'shots'); os.makedirs(SHOTS, exist_ok=True)
URL = 'http://127.0.0.1:8766/'
fails = []
def check(cond, msg):
    print(('PASS ' if cond else 'FAIL ') + msg)
    if not cond: fails.append(msg)
CUT = "document.documentElement.scrollWidth <= 360 && ![...document.querySelectorAll('#view *')].some(e => e.offsetParent && e.getBoundingClientRect().right > 361)"
srv = subprocess.Popen([sys.executable, '-m', 'http.server', '8766', '--bind', '127.0.0.1'], cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
try:
    time.sleep(1)
    with sync_playwright() as p:
        b = launch(p)
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, timezone_id='Asia/Kolkata', service_workers='block')
        pg = ctx.new_page(); errors, reqs = [], []
        pg.on('pageerror', lambda e: errors.append(str(e))); ctx.on('request', lambda r: reqs.append(r.url))
        pg.goto(URL); pg.wait_for_timeout(200)
        pg.fill('#u-w', '80'); pg.fill('#u-gl', '70'); pg.fill('#u-gh', '73'); pg.fill('#u-gd', '2027-06-30'); pg.click('#setupForm .cta'); pg.wait_for_timeout(100)
        pg.goto(URL + '#learn'); pg.wait_for_selector('[data-ln=track]', timeout=10000)
        check('0 / 24' in pg.inner_text('body'), '24 lessons load, progress 0/24')

        # Python: wrong first, then the answer
        pg.click('[data-ln=open][data-id=py1]'); pg.wait_for_timeout(100)
        pg.click('[data-ln=run]'); pg.wait_for_function("document.querySelector('#out').textContent.includes('Not yet') || document.querySelector('#out').textContent.includes('Correct')", timeout=90000)
        check('Not yet' in pg.inner_text('#out'), 'starter code is not accepted as correct')
        pg.click('[data-ln=answer]'); pg.click('[data-ln=run]'); pg.wait_for_function("document.querySelector('#out').textContent.includes('Correct')", timeout=30000)
        check('Closing balance: 125000' in pg.inner_text('#out'), 'Python runs on the page and prints the right output')
        check(pg.evaluate("Object.values(window.__aura.S.days).some(d => d.habits && d.habits.study)"), 'finishing a lesson ticks Study AI')
        pg.set_viewport_size({'width': 360, 'height': 780}); pg.wait_for_timeout(80)
        check(pg.evaluate(CUT), 'lesson screen fits a 360px screen')
        pg.screenshot(path=f'{SHOTS}/learn-lesson.png', full_page=True)
        pg.set_viewport_size({'width': 390, 'height': 844})

        # A stuck loop is stopped and Python still works afterwards
        r = pg.evaluate("window.__aura.runPython('while True:\\n    pass', 3000)")
        check(not r['ok'] and 'Stopped' in r['err'], 'endless loop is stopped')
        r = pg.evaluate("window.__aura.runPython('print(2+2)')")
        check(r['ok'] and r['out'].strip() == '4', 'Python restarts after a stop')
        r = pg.evaluate("window.__aura.runPython('import os\\nos.listdir(\"/nope\")')")
        check(not r['ok'] and 'FileNotFoundError' in r['err'], 'errors are shown, short')

        # SQL
        pg.click('[data-ln=back]'); pg.click('[data-ln=track][data-v=SQL]'); pg.click('[data-ln=open][data-id=sql7]'); pg.wait_for_timeout(100)
        pg.fill('#code', 'SELECT id, ref, amount FROM bank_txn'); pg.click('[data-ln=run]'); pg.wait_for_function("document.querySelector('#out').textContent.includes('Not yet') || document.querySelector('#out').textContent.includes('Correct')", timeout=30000)
        check('Not yet' in pg.inner_text('#out') and 'expected 3 rows' in pg.inner_text('#out'), 'wrong SQL is caught with a hint')
        pg.click('[data-ln=answer]'); pg.click('[data-ln=run]'); pg.wait_for_function("document.querySelector('#out').textContent.includes('Correct')", timeout=30000)
        check('REF1007' in pg.inner_text('#out'), 'recon query finds the unmatched bank line')

        # AI: quiz + code both needed
        pg.click('[data-ln=back]'); pg.click('[data-ln=track][data-v=AI]'); pg.click('[data-ln=open][data-id=ai1]'); pg.wait_for_timeout(100)
        pg.click('[data-seg=quiz] [data-v="0"]'); check('Not quite' in pg.inner_text('#qz'), 'wrong quiz answer')
        pg.click('[data-seg=quiz] [data-v="1"]'); pg.wait_for_timeout(50)
        check('ai1' not in pg.evaluate("Object.keys(window.__aura.S.settings.learn.done)"), 'quiz alone does not finish a lesson with an exercise')
        pg.click('[data-ln=answer]'); pg.click('[data-ln=run]'); pg.wait_for_function("document.querySelector('#out').textContent.includes('Correct')", timeout=30000)
        check('ai1' in pg.evaluate("Object.keys(window.__aura.S.settings.learn.done)"), 'quiz + exercise finishes it')
        pg.click('[data-ln=back]'); pg.wait_for_timeout(100)
        check('3 / 24' in pg.inner_text('body'), 'progress 3/24')

        bad = pg.evaluate('''async () => { const out = []; for (const l of window.AURA_LESSONS) { if (l.starter == null) continue;
          if (l.track === 'SQL') { const a = await window.__aura.runSQL(l.solution); if (!a.values.length) out.push(l.id + ' empty'); }
          else { const r = await window.__aura.runPython(l.solution); if (!r.ok || r.out.trim().split('\\n').map(x => x.trim()).join('\\n') !== l.expect) out.push(l.id + ': ' + (r.err || r.out)); } } return out; }''')
        check(not bad, f'every lesson answer passes its own check on the phone engine ({bad})')
        outside = [u for u in reqs if not u.startswith(('http://127.0.0.1:8766/', 'data:', 'blob:'))]
        check(not outside, f'no requests outside your site ({outside[:3]})')
        check(not errors, f'no JS errors {errors[:3]}')
        b.close()
finally:
    srv.terminate()
print('\n%d failure(s)' % len(fails)); sys.exit(1 if fails else 0)
