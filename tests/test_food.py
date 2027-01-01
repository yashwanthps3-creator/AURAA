import os, sys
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
    pg = ctx.new_page(); errors, reqs = [], []
    pg.on('pageerror', lambda e: errors.append(str(e))); pg.on('request', lambda r: reqs.append(r.url))
    pg.clock.install(time='2027-01-04T13:00:00+05:30')
    pg.goto(URL); pg.wait_for_timeout(200)
    pg.fill('#u-w', '80'); pg.fill('#u-gl', '70'); pg.fill('#u-gh', '73'); pg.fill('#u-gd', '2027-06-30'); pg.click('#setupForm .cta'); pg.wait_for_timeout(100)

    m = pg.evaluate("window.__aura.recipe('r1').m")
    check(round(m['p'], 1) == 46.4 and round(m['kcal']) == 309, f"tandoori chicken per serving 46.4 g / 309 kcal ({m})")
    check(pg.evaluate("document.querySelectorAll('[data-fd=recipe]').length") == 0, 'not on Food yet')
    pg.goto(URL + '#food'); pg.wait_for_timeout(150)
    check(pg.locator('[data-fd=recipe]').count() == 20, '20 dishes listed')
    check('Meal prep' not in pg.inner_text('body'), 'meal prep hidden until switched on')
    pg.click('[data-fd=extras]'); pg.wait_for_timeout(80)
    pg.click('[data-fd=log]'); pg.click('#lm-go')
    check(pg.is_visible('#lm-err'), 'log needs a dish')
    pg.click('#lm-list [data-v=r1]'); pg.fill('#lm-roti', '2'); pg.wait_for_timeout(50)
    check('54 g protein' in pg.inner_text('#lm-est'), 'estimate includes 2 rotis (54 g)')
    pg.click('#lm-go'); pg.wait_for_timeout(100)
    check('54 / 120 g' in pg.inner_text('body'), 'protein tile updates on Food')
    pg.goto(URL + '#today'); pg.wait_for_timeout(100)
    check('54 / 120 g' in pg.inner_text('body'), 'protein tile updates on Today')
    pg.goto(URL + '#food'); pg.wait_for_timeout(100)

    pg.click('[data-fd=cook]'); pg.click('[data-seg=dish] [data-v=r14]'); pg.fill('#pd-n', '4'); pg.click('#pd-go'); pg.wait_for_timeout(80)
    check('4 left' in pg.inner_text('body'), 'batch of 4 saved')
    pg.click('[data-fd=log]'); pg.click('#lm-list [data-v=r14]'); pg.wait_for_timeout(50)
    check('4 left' in pg.inner_text('#lm-stock'), 'log sheet mentions the batch')
    pg.click('#lm-go'); pg.wait_for_timeout(80)
    body = pg.inner_text('body')
    check('3 left' in body and '83 / 120 g' in body, 'logging takes a portion from the batch; protein 83 g')

    pg.click('[data-fd=plan]'); pg.click('[data-seg=dish] [data-v=r1]'); pg.fill('#pd-n', '3'); pg.click('#pd-go'); pg.wait_for_timeout(50)
    pg.click('[data-fd=plan]'); pg.click('[data-seg=dish] [data-v=r20]'); pg.fill('#pd-n', '2'); pg.click('#pd-go'); pg.wait_for_timeout(80)
    gl = {x['n']: x['q'] for x in pg.evaluate('window.__aura.groceryList()')}
    check(gl.get('Chicken breast') == '600 g' and gl.get('Curd') == '320 g' and gl.get('Rolled oats') == '100 g' and gl.get('Milk') == '400 g', f'grocery list adds up ({gl})')
    pg.click('[data-fd=wk][data-id=r1][data-d="-1"]'); pg.wait_for_timeout(50)
    check(pg.evaluate("window.__aura.groceryList().find(x => x.n === 'Chicken breast').q") == '400 g', 'minus button updates the list')

    pg.click('[data-fd=budget]'); pg.fill('#mn', '6000'); pg.click('#mn-go'); pg.wait_for_timeout(50)
    pg.click('[data-fd=spend]'); pg.fill('#mn', '1500'); pg.click('#mn-go'); pg.wait_for_timeout(50)
    body = pg.inner_text('body')
    check('₹1,500' in body and '₹4,500 left' in body, 'budget tracking in rupees')

    pg.click('[data-fd=custom]'); pg.fill('#cf-n', 'Protein shake'); pg.fill('#cf-p', '24'); pg.fill('#cf-k', '120'); pg.click('#cf-go'); pg.wait_for_timeout(50)
    check(pg.locator('[data-fd=recipe]').count() == 21 and 'Protein shake' in pg.inner_text('body'), 'custom food added')
    pg.click('[data-fd=recipe][data-id=r10]'); pg.wait_for_timeout(50)
    check('air-fry at 200°C' in pg.inner_text('#panel'), 'recipe shows the method')
    pg.click('#rc-log'); pg.wait_for_timeout(50)
    check(pg.locator('#lm-list [data-v=r10][aria-pressed=true]').count() == 1, 'Log this pre-selects the dish')
    pg.keyboard.press('Escape')

    pg.set_viewport_size({'width': 360, 'height': 780}); pg.wait_for_timeout(80)
    check(pg.evaluate('document.documentElement.scrollWidth <= 360'), 'Food fits a 360px screen')
    cut = pg.evaluate("[...document.querySelectorAll('#view *')].filter(e => e.offsetParent && e.getBoundingClientRect().right > 361).map(e => e.tagName + ':' + (e.textContent||'').trim().slice(0,30)).slice(0,5)")
    check(not cut, f'nothing cut off at the right edge ({cut})')
    pg.screenshot(path=f'{SHOTS}/food.png', full_page=True)
    pg.set_viewport_size({'width': 390, 'height': 844})

    pg.clock.set_fixed_time('2027-01-07T13:00:00+05:30'); pg.reload(); pg.wait_for_timeout(150)
    check('eat today or bin it' in pg.inner_text('body'), 'batch older than 3 days is flagged')
    check('0 / 120 g' in pg.inner_text('body'), 'new day starts at 0 g')

    ext = [u for u in reqs if not u.startswith(('file://', 'data:'))]
    check(not ext, f'zero network requests ({ext})')
    check(not errors, f'no JS errors {errors}')
    b.close()
print('\n%d failure(s)' % len(fails)); sys.exit(1 if fails else 0)
