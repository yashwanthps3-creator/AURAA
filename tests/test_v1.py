import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from _browser import launch
from playwright.sync_api import sync_playwright

URL = 'file://' + os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'index.html'))
SHOTS = os.path.join(os.path.dirname(__file__), 'shots'); os.makedirs(SHOTS, exist_ok=True)
fails = []
def check(cond, msg):
    print(('PASS ' if cond else 'FAIL ') + msg)
    if not cond: fails.append(msg)

with sync_playwright() as p:
    b = launch(p)
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2, is_mobile=True, has_touch=True, timezone_id='Asia/Kolkata')
    pg = ctx.new_page()
    errors, requests = [], []
    pg.on('pageerror', lambda e: errors.append(str(e)))
    pg.on('request', lambda r: requests.append(r.url))
    pg.goto(URL); pg.wait_for_timeout(400)
    check(pg.locator('h1').inner_text() == 'Set up AURA', 'first open shows setup')
    pg.fill('#u-w', '80'); pg.fill('#u-gl', '75'); pg.fill('#u-gh', '70'); pg.click('#setupForm .cta')
    check(pg.is_visible('#u-err'), 'setup rejects goal low > high')
    pg.fill('#u-name', 'Test'); pg.fill('#u-gl', '70'); pg.fill('#u-gh', '73'); pg.click('#setupForm .cta'); pg.wait_for_timeout(200)
    check(pg.locator('h1').inner_text().startswith(('Still up', 'Good morning', 'Good afternoon', 'Good evening')) and 'Test' in pg.locator('h1').inner_text(), 'greeting after setup')

    t = pg.evaluate('window.__aura.today()')
    days = {}
    for i, w in [(10, 94.0), (6, 93.4), (2, 92.9)]:
        d = pg.evaluate(f"(()=>{{const d=new Date('{t}T12:00:00');d.setDate(d.getDate()-{i});return d.toISOString().slice(0,10)}})()")
        days[d] = {'date': d, 'habits': {'gym': True, 'study': True}, 'water': 3000, 'weight': w, 'steps': 8000, 'sleep': None, 'checkin': None, 'checkout': None}
    pg.goto(URL + '#more'); pg.wait_for_timeout(200)
    pg.click('[data-act=restore]')
    pg.fill('#rs', 'not json'); pg.click('#rs-go')
    check(pg.is_visible('#rs-err'), 'restore rejects bad input')
    pg.fill('#rs', json.dumps({'app': 'AURA', 'v': 1, 'settings': {'name': 'Test', 'startWeight': 94, 'goalLow': 75, 'goalHigh': 78, 'goalDate': '2027-03-31'}, 'days': days})); pg.click('#rs-go')
    pg.wait_for_timeout(200)
    check(pg.locator('.list li').count() >= 3, 'restore imports weigh-ins')

    pg.goto(URL + '#today'); pg.wait_for_timeout(200)
    pg.click('[data-act=checkin]')
    pg.fill('#c-w', '500'); pg.click('#c-go')
    check(pg.is_visible('#c-err'), 'check-in rejects 500 kg')
    pg.fill('#c-w', '92.6'); pg.fill('#c-focus', 'SQL joins lesson + 2 applications')
    pg.click('#c-go'); pg.wait_for_timeout(200)
    check('92.6' in pg.inner_text('.big'), 'weight from check-in shows on card')
    check('SQL joins' in pg.inner_text('body'), 'focus goal shows')
    tr = pg.evaluate('window.__aura.trendPerWeek()')
    check(tr is not None and -1.2 < tr < -0.6, f'trend computed sensibly ({tr})')

    pg.click('[data-habit=gym]'); pg.wait_for_timeout(100)
    check(pg.evaluate("window.__aura.streak('gym')") == 1, 'streak counts today')
    pg.click('[data-act=water]'); pg.click('#w-add [data-ml="500"]'); pg.click('#w-add [data-ml="250"]'); pg.click('#w-undo')
    check(pg.evaluate("window.__aura.S.days[window.__aura.today()].water") == 500, 'water add + undo = 500 ml')
    pg.click('[data-close]')
    pg.screenshot(path=f'{SHOTS}/today-started.png', full_page=True)

    pg.click('[data-act=checkout]')
    pg.click('[data-seg=meals] [data-v=Yes]'); pg.click('[data-seg=breathing] [data-v=None]'); pg.click('[data-seg=mood] [data-v="4"]')
    if pg.locator('[data-seg=workout]').count(): pg.click('[data-seg=workout] [data-v=Yes]')
    pg.fill('#co-steps', '7200'); pg.click('#co-go'); pg.wait_for_timeout(200)
    check('Today, closed' in pg.inner_text('body'), 'summary card after checkout')
    check('7,200 steps' in pg.inner_text('body'), 'steps in summary (en-IN format)')

    pg.reload(); pg.wait_for_timeout(300)
    check('Today, closed' in pg.inner_text('body') and '92.6' in pg.inner_text('.big'), 'data survives reload')

    pg.goto(URL + '#more'); pg.wait_for_timeout(200)
    pg.fill('#f-gl', '80'); pg.fill('#f-gh', '78'); pg.click('#setForm .cta')
    check(pg.evaluate('window.__aura.S.settings.goalLow') == 75, 'rejects goal low > high')
    pg.fill('#f-gl', '75'); pg.fill('#f-pr', '140'); pg.click('#setForm .cta'); pg.wait_for_timeout(100)
    check(pg.evaluate('window.__aura.S.settings.protein') == 140, 'protein target saves')

    for tb in ['food', 'train', 'focus', 'learn']:
        pg.goto(URL + '#' + tb); pg.wait_for_timeout(100)
        check(pg.locator('h1').count() == 1, f'{tb} tab renders')

    pg.goto(URL + '#more'); pg.wait_for_timeout(100)
    pg.click('[data-act=wipe]'); pg.fill('#wp', 'delete'); pg.click('#wp-go')
    check(pg.is_visible('#wp-err'), 'wipe needs exact DELETE')
    pg.fill('#wp', 'DELETE'); pg.click('#wp-go'); pg.wait_for_timeout(200)
    check(pg.evaluate('Object.keys(window.__aura.S.days).length') <= 1, 'wipe clears data')
    check(pg.locator('h1').inner_text() == 'Set up AURA', 'after wipe, setup shows again')

    pg.set_viewport_size({'width': 360, 'height': 780}); pg.goto(URL + '#today'); pg.wait_for_timeout(200)
    check(pg.evaluate("document.documentElement.scrollWidth <= 360 && ![...document.querySelectorAll('#view *')].some(e => e.offsetParent && e.getBoundingClientRect().right > 361)"), 'no sideways scroll at 360px')

    pg2 = ctx.new_page(); pg2.clock.install(time='2026-11-27T01:30:00+05:30'); pg2.goto(URL); pg2.wait_for_timeout(200)
    check(pg2.evaluate('window.__aura.today()') == '2026-11-26', '01:30 counts as previous day')
    pg2.clock.set_fixed_time('2026-11-27T04:30:00+05:30')
    check(pg2.evaluate('window.__aura.today()') == '2026-11-27', '04:30 starts the new day')

    ext = [u for u in requests if not u.startswith(('file://', 'data:'))]
    check(not ext, f'zero network requests ({ext})')
    check(not errors, f'no JS errors {errors}')
    b.close()

print('\n%d failure(s)' % len(fails)); sys.exit(1 if fails else 0)
