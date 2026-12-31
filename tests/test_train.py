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
    pg.clock.install(time='2027-01-04T10:00:00+05:30')  # a Monday: Push in the default split
    pg.goto(URL); pg.wait_for_timeout(200)
    pg.fill('#u-w', '80'); pg.fill('#u-gl', '70'); pg.fill('#u-gh', '73'); pg.fill('#u-gd', '2027-06-30'); pg.click('#setupForm .cta'); pg.wait_for_timeout(100)

    pg.goto(URL + '#train'); pg.wait_for_timeout(150)
    body = pg.inner_text('body')
    check('Today · Push' in body and 'Bench press' in body, 'Monday shows the Push plan')
    pg.click('[data-tr=start]'); pg.wait_for_timeout(100)
    pg.click('[data-tr=finish]')
    check(pg.is_visible('#tr-err'), 'finish needs at least one set')
    pg.fill('#r-0', ''); pg.click('[data-tr=logset][data-i="0"]')
    check(pg.is_visible('#tr-err'), 'log set rejects empty reps')
    pg.fill('#w-0', '40'); pg.fill('#r-0', '10'); pg.click('[data-tr=logset][data-i="0"]'); pg.wait_for_timeout(80)
    check(pg.is_visible('#rest'), 'rest timer appears after a set')
    check(pg.input_value('#w-0') == '40' and pg.input_value('#r-0') == '10', 'next set is pre-filled')
    pg.click('[data-tr=logset][data-i="0"]'); pg.click('[data-tr=logset][data-i="0"]'); pg.wait_for_timeout(80)
    check(pg.locator('.setc').count() == 3, 'three sets logged')
    pg.set_viewport_size({'width': 360, 'height': 780}); pg.wait_for_timeout(80)
    check(pg.evaluate("document.documentElement.scrollWidth <= 360 && ![...document.querySelectorAll('#view *')].some(e => e.offsetParent && e.getBoundingClientRect().right > 361)"), 'workout fits a 360px screen')
    pg.screenshot(path=f'{SHOTS}/train-workout.png', full_page=True)
    pg.set_viewport_size({'width': 390, 'height': 844})
    pg.click('[data-tr=finish]'); pg.click('[data-seg=pain] [data-v="3-4"]'); pg.click('#fi-go'); pg.wait_for_timeout(100)
    body = pg.inner_text('body')
    check('Push · done' in body and '1,200 kg volume' in body, 'summary shows volume 1,200 kg')
    check(pg.evaluate("window.__aura.S.days['2027-01-04'].habits.gym") is True, 'finishing ticks the Gym habit')
    rec = pg.evaluate("window.__aura.records().bench")
    check(rec and rec['best'] == 40 and round(rec['e1']) == 53, f'record best 40, est 1RM 53 ({rec})')

    pg.click('[data-tr=act]'); pg.click('#ac [data-v=bad_s]'); pg.fill('#ac-min', '60'); pg.wait_for_timeout(50)
    check('440' in pg.inner_text('#ac-est'), 'badminton 60 min at 80 kg ≈ 440 kcal (5.5 MET)')
    pg.click('#ac-go'); pg.wait_for_timeout(80)
    check('440 kcal today' in pg.inner_text('body'), 'activity total on Train')
    pg.click('[data-tr=mob][data-i="0"]'); pg.click('[data-tr=mob][data-i="3"]'); pg.wait_for_timeout(50)
    check('2/8 done' in pg.inner_text('body'), 'mobility checklist counts')
    pg.fill('#coach', 'Warm up 10 min'); pg.click('[data-tr=savecoach]')
    pg.screenshot(path=f'{SHOTS}/train-done.png', full_page=True)

    # A week later: progression hint, last-time pre-fill
    pg.clock.set_fixed_time('2027-01-11T10:00:00+05:30'); pg.reload(); pg.wait_for_timeout(150)
    check(pg.evaluate("window.__aura.S.settings.coachNotes") == 'Warm up 10 min', 'coach notes persist')
    pg.click('[data-tr=start]'); pg.wait_for_timeout(80)
    body = pg.inner_text('body')
    check('Last: 40×10, 40×10, 40×10' in body, 'shows last time')
    check('add 2.5 kg' in body, 'suggests (not applies) a weight increase')
    check(pg.input_value('#w-0') == '40', 'weight not raised automatically')
    pg.click('[data-tr=discard]')

    # Easy-return phase swaps lower-body work (Wednesday = Legs)
    pg.clock.set_fixed_time('2027-01-13T10:00:00+05:30'); pg.reload(); pg.wait_for_timeout(150)
    check('Back squat' in pg.inner_text('body'), 'normal Legs day has squats')
    pg.click('[data-tr=easy]'); pg.wait_for_timeout(80); body = pg.inner_text('body')
    check('Easy return' in body and 'Back squat' not in body and 'Glute bridge' in body, 'easy phase swaps to joint-friendly moves')
    pg.clock.set_fixed_time('2027-01-28T10:00:00+05:30'); pg.reload(); pg.wait_for_timeout(150)
    check(not pg.evaluate('window.__aura.easyOn()'), 'easy phase ends after 14 days')

    # Sleep stats from Start my day
    pg.goto(URL + '#today'); pg.wait_for_timeout(100); pg.click('[data-act=checkin]')
    pg.fill('#c-bed', '01:00'); pg.fill('#c-wake', '08:00'); pg.click('#c-go'); pg.wait_for_timeout(80)
    st = pg.evaluate('window.__aura.sleepStats()')
    check(st['n'] == 1 and abs(st['avg'] - 7) < 0.01, 'sleep average reads check-in (7 h)')

    ext = [u for u in reqs if not u.startswith(('file://', 'data:'))]
    check(not ext, f'zero network requests ({ext})')
    check(not errors, f'no JS errors {errors}')
    b.close()
print('\n%d failure(s)' % len(fails)); sys.exit(1 if fails else 0)
