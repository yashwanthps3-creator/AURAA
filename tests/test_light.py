import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from _browser import launch
from playwright.sync_api import sync_playwright

URL = 'file://' + os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'index.html'))
fails = []
def check(cond, msg):
    print(('PASS ' if cond else 'FAIL ') + msg)
    if not cond: fails.append(msg)
CUT = "document.documentElement.scrollWidth <= 360 && ![...document.querySelectorAll('#view *')].some(e => e.offsetParent && e.getBoundingClientRect().right > 361)"
def setup(pg):
    pg.goto(URL); pg.wait_for_timeout(200)
    pg.fill('#u-w', '80'); pg.fill('#u-gl', '70'); pg.fill('#u-gh', '73'); pg.fill('#u-gd', '2027-06-30'); pg.click('#setupForm .cta'); pg.wait_for_timeout(100)

with sync_playwright() as p:
    b = launch(p)
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, timezone_id='Asia/Kolkata')
    ctx.grant_permissions(['clipboard-read', 'clipboard-write'])
    pg = ctx.new_page(); errors = []; pg.on('pageerror', lambda e: errors.append(str(e)))
    pg.clock.install(time='2027-01-03T10:00:00+05:30')  # Sunday
    setup(pg)
    # Day 1: detailed check-in with an early bedtime -> Sleep on time ticks itself
    pg.click('[data-act=checkin]'); pg.fill('#c-bed', '23:10'); pg.fill('#c-wake', '07:00'); pg.click('#c-go'); pg.wait_for_timeout(80)
    check(pg.evaluate("window.__aura.S.days['2027-01-03'].habits.sleep") is True, 'bedtime before target ticks Sleep on time')
    pg.goto(URL + '#food'); pg.wait_for_timeout(80)
    for _ in range(3):
        pg.click('[data-fd=log]'); pg.click('#lm-list [data-v=r1]'); pg.click('#lm-go'); pg.wait_for_timeout(50)
    check(pg.evaluate("window.__aura.S.days['2027-01-03'].habits.food") is True, 'hitting the protein target ticks Good food')

    # Day 2 (Monday): one-tap morning, weigh-in card, quick food, same as yesterday, all-good checkout
    pg.clock.set_fixed_time('2027-01-04T10:00:00+05:30'); pg.goto(URL + '#today'); pg.wait_for_timeout(150)
    check('Usual morning uses 23:10–07:00' in pg.inner_text('body'), 'usual morning offers last sleep times')
    pg.click('[data-act=quickam]'); pg.wait_for_timeout(80)
    d = pg.evaluate("window.__aura.S.days['2027-01-04']")
    check(d['checkin']['workout'] == 'Push' and d['sleep']['bed'] == '23:10', 'one tap starts the day with the planned workout and usual sleep')
    check('Weigh-in day' in pg.inner_text('body'), 'Monday shows the weekly weigh-in')
    pg.fill('#wq', '79.4'); pg.click('[data-act=wq]'); pg.wait_for_timeout(80)
    check(pg.evaluate("window.__aura.S.days['2027-01-04'].weight") == 79.4 and 'Weigh-in day' not in pg.inner_text('body'), 'weigh-in saved in one tap')
    check(pg.locator('[data-fd=quick][data-id=r1]').count() == 1, 'favourite dish appears as a quick button on Today')
    pg.click('[data-fd=yday]'); pg.wait_for_timeout(80)
    check(len(pg.evaluate("window.__aura.S.days['2027-01-04'].meals")) == 3, 'same as yesterday copies 3 meals')
    pg.click('[data-act=checkout]'); pg.wait_for_timeout(50)
    check(pg.locator('[data-seg=meals]').count() == 0 and pg.locator('[data-seg=protein]').count() == 0, 'check-out skips food questions when meals are logged')
    pg.click('#co-good'); pg.wait_for_timeout(80)
    co = pg.evaluate("window.__aura.S.days['2027-01-04'].checkout")
    check(co['mood'] == 4 and co['breathing'] == 'None' and co['meals'] == 'Logged', 'All good closes the day in one tap')

    # Habits editor
    pg.goto(URL + '#more'); pg.wait_for_timeout(100)
    pg.fill('#hab-new', 'Read 10 pages'); pg.click('[data-mo=addhab]'); pg.wait_for_timeout(50)
    pg.fill('[data-hid=gym]', 'Gym or sport'); pg.click('[data-mo=savehab]'); pg.wait_for_timeout(50)
    pg.click('[data-mo=delhab][data-id=noscroll]'); pg.wait_for_timeout(50)
    labels = pg.evaluate("window.__aura.S.settings.habits.map(h => h.label)")
    check('Read 10 pages' in labels and 'Gym or sport' in labels and 'No doom scrolling' not in labels, f'habits can be added, renamed, removed ({labels})')
    pg.click('[data-mo=copylink]'); pg.wait_for_timeout(80)
    check(pg.evaluate('navigator.clipboard.readText()').endswith('index.html'), 'share card copies the app link')
    pg.set_viewport_size({'width': 360, 'height': 780}); pg.wait_for_timeout(50)
    check(pg.evaluate(CUT), 'More fits 360px')
    pg.goto(URL + '#today'); pg.wait_for_timeout(80)
    check(pg.evaluate(CUT), 'Today fits 360px')
    pg.screenshot(path=os.path.join(os.path.dirname(__file__), 'shots', 'today-light.png'), full_page=True)

    # Android: no iPhone-only bits, Android guide shown
    actx = b.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, user_agent='Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Mobile Safari/537.36')
    ap = actx.new_page(); ap.on('pageerror', lambda e: errors.append(str(e)))
    setup(ap)
    check(ap.locator('[data-mo=paste]').count() == 0, 'Android: no Apple Health paste button')
    ap.goto(URL + '#focus'); ap.wait_for_timeout(80)
    body = ap.inner_text('body')
    check('Digital Wellbeing' in body and 'Screen Time → App Limits' not in body, 'Android: Digital Wellbeing guide instead of iPhone steps')
    ap.goto(URL + '#more'); ap.wait_for_timeout(80)
    check('Apple Health steps' not in ap.inner_text('body'), 'Android: Apple Health guide hidden')
    check(not errors, f'no JS errors {errors}')
    b.close()
print('\n%d failure(s)' % len(fails)); sys.exit(1 if fails else 0)
