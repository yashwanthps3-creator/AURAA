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
CUT = "document.documentElement.scrollWidth <= 360 && ![...document.querySelectorAll('#view *')].some(e => e.offsetParent && e.getBoundingClientRect().right > 361)"

with sync_playwright() as p:
    b = launch(p)
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2, is_mobile=True, has_touch=True, timezone_id='Asia/Kolkata')
    ctx.grant_permissions(['clipboard-read', 'clipboard-write'])
    pg = ctx.new_page(); errors, reqs = [], []
    pg.on('pageerror', lambda e: errors.append(str(e))); pg.on('request', lambda r: reqs.append(r.url))
    pg.clock.install(time='2027-01-04T13:00:00+05:30')
    pg.goto(URL); pg.wait_for_timeout(200)
    pg.fill('#u-w', '80'); pg.fill('#u-gl', '70'); pg.fill('#u-gh', '73'); pg.fill('#u-gd', '2027-06-30'); pg.click('#setupForm .cta'); pg.wait_for_timeout(100)

    # Focus timer survives closing the app: start 50 min, jump 51 min, reopen
    pg.goto(URL + '#focus'); pg.wait_for_timeout(150)
    pg.click('[data-seg=fm] [data-v="50"]'); pg.fill('#f-label', 'SQL practice'); pg.click('[data-fc=start]'); pg.wait_for_timeout(100)
    check(pg.locator('#ft').count() == 1 and 'SQL practice' in pg.inner_text('body'), 'focus session running')
    pg.clock.set_fixed_time('2027-01-04T13:51:00+05:30'); pg.reload(); pg.wait_for_timeout(200)
    check(pg.evaluate("window.__aura.focusMins(window.__aura.S.days['2027-01-04'])") == 50, 'finished session logged after reopening (50 min)')
    check('50 min' in pg.inner_text('body'), 'focused today shows 50 min')
    # second session ended early at 45 min -> 95 total ticks Focused work (goal 90)
    pg.click('[data-fc=start]'); pg.clock.set_fixed_time('2027-01-04T14:36:00+05:30'); pg.click('[data-fc=stop]'); pg.wait_for_timeout(100)
    check(pg.evaluate("window.__aura.S.days['2027-01-04'].habits.work") is True, 'reaching the 90-min goal ticks Focused work')
    pg.click('[data-fc=start]'); pg.clock.set_fixed_time('2027-01-04T14:38:00+05:30'); pg.click('[data-fc=stop]'); pg.wait_for_timeout(80)
    check(pg.evaluate("window.__aura.focusMins(window.__aura.S.days['2027-01-04'])") == 95, 'sessions under 5 min are not logged')

    pg.click('[data-fc=urge]'); pg.wait_for_timeout(80)
    check(pg.is_visible('#panel') and 'Urge logged' in pg.inner_text('#panel'), 'urge opens the swap sheet')
    href = pg.get_attribute('#panel a.cta', 'href')
    check(href.startswith('https://open.spotify.com/search/'), f'podcast swap links to a Spotify search ({href})')
    pg.keyboard.press('Escape'); pg.wait_for_timeout(50)
    pg.click('[data-fc=scrolled]'); pg.fill('#n-in', '20'); pg.click('#n-go'); pg.wait_for_timeout(80)
    check('20 min' in pg.inner_text('body') and '1 urge caught' in pg.inner_text('body'), 'scrolled minutes and urges counted')
    pg.click('[data-fc=podapp][data-v=apple]'); pg.wait_for_timeout(50)
    check(pg.get_attribute('.list a', 'href').startswith('https://podcasts.apple.com/search?term='), 'switch to Apple Podcasts')
    pg.fill('#pod-new', 'My finance show'); pg.click('[data-fc=addpod]'); pg.wait_for_timeout(50)
    check('My finance show' in pg.inner_text('body'), 'add a podcast')
    pg.set_viewport_size({'width': 360, 'height': 780}); pg.wait_for_timeout(80)
    check(pg.evaluate(CUT), 'Focus fits a 360px screen')
    pg.screenshot(path=f'{SHOTS}/focus.png', full_page=True)
    pg.set_viewport_size({'width': 390, 'height': 844})

    # Money
    pg.goto(URL + '#money'); pg.wait_for_timeout(150)
    pg.click('[data-mo=exp]'); pg.click('#ex-go')
    check(pg.is_visible('#ex-err'), 'expense needs an amount')
    pg.fill('#ex-a', '450'); pg.click('[data-seg=cat] [data-v=Transport]'); pg.fill('#ex-n', 'Uber'); pg.click('#ex-go'); pg.wait_for_timeout(50)
    pg.click('[data-mo=exp]'); pg.fill('#ex-a', '1200'); pg.click('#ex-go'); pg.wait_for_timeout(80)
    body = pg.inner_text('body')
    check('₹1,650' in body and 'Transport' in body and 'Uber' in body, 'month total ₹1,650 by category')
    pg.goto(URL + '#food'); pg.wait_for_timeout(100); pg.click('[data-fd=extras]'); pg.wait_for_timeout(80)
    check('₹1,200' in pg.inner_text('body'), 'grocery expense shows in the Food budget')
    pg.goto(URL + '#more'); pg.wait_for_timeout(100)

    # Jobs
    pg.click('[data-mo=addjob]'); pg.click('#jb-go')
    check(pg.is_visible('#jb-err'), 'job needs company and role')
    pg.fill('#jb-c', 'Example Bank'); pg.fill('#jb-r', 'Treasury Analyst'); pg.click('#jb-go'); pg.wait_for_timeout(80)
    check('Example Bank · Treasury Analyst' in pg.inner_text('body') and '1 application in the last 7 days' in pg.inner_text('body'), 'job added as Applied')
    pg.click('[data-mo=job]'); pg.click('[data-seg=st] [data-v=Interview]'); pg.fill('#jb-n', 'HR call Friday'); pg.click('#jb-go'); pg.wait_for_timeout(80)
    check('Interview · next: HR call Friday' in pg.inner_text('body'), 'job status updates')

    # Weekly report + copy
    r = pg.evaluate('window.__aura.weekReport()')
    check(r['foc'] == 95 and r['scr'] == 20 and r['spent'] == 1650 and r['apps'] == 1, f'weekly report adds up ({r})')
    pg.click('[data-mo=copyrep]'); pg.wait_for_timeout(100)
    clip = pg.evaluate('navigator.clipboard.readText()')
    check(clip.startswith('AURA weekly summary') and 'Spent: ₹1650' in clip, 'weekly summary copied')

    # Health paste
    pg.evaluate("navigator.clipboard.writeText('AURA steps=8123')")
    pg.goto(URL + '#today'); pg.wait_for_timeout(100); pg.click('[data-mo=paste]'); pg.wait_for_timeout(150)
    check(pg.evaluate("window.__aura.S.days['2027-01-04'].steps") == 8123, 'steps pasted from the Health shortcut')
    pg.goto(URL + '#more'); pg.set_viewport_size({'width': 360, 'height': 780}); pg.wait_for_timeout(80)
    check(pg.evaluate(CUT), 'More fits a 360px screen')
    pg.screenshot(path=f'{SHOTS}/more.png', full_page=True)

    ext = [u for u in reqs if not u.startswith(('file://', 'data:'))]
    check(not ext, f'zero network requests ({ext})')
    check(not errors, f'no JS errors {errors}')
    b.close()
print('\n%d failure(s)' % len(fails)); sys.exit(1 if fails else 0)
