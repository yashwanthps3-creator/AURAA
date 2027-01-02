import os, sys, tempfile, zipfile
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

# made-up price files in the layouts NSE and AMFI publish
tmp = tempfile.mkdtemp()
udiff = ('TradDt,BizDt,Sgmt,Src,FinInstrmTp,FinInstrmId,ISIN,TckrSymb,SctySrs,XpryDt,FininstrmActlXpryDt,StrkPric,OptnTp,FinInstrmNm,OpnPric,HghPric,LwPric,ClsPric,LastPric,PrvsClsgPric\n'
         '2026-12-31,2026-12-31,CM,NSE,STK,1,INF204KB14I2,NIFTYBEES,EQ,,,,,"Nippon India ETF, Nifty 50",280,282,279,281.50,281.6,279\n'
         '2026-12-31,2026-12-31,CM,NSE,STK,2,INE000A01010,TESTCO,BE,,,,,Test Co BE,10,10,10,99.00,99,98\n'
         '2026-12-31,2026-12-31,CM,NSE,STK,2,INE000A01010,TESTCO,EQ,,,,,Test Co,10,10,10,100.00,100,98\n')
zp = os.path.join(tmp, 'BhavCopy_NSE_CM_0_0_0_20261231_F_0000.csv.zip')
with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED) as z: z.writestr('BhavCopy_NSE_CM_0_0_0_20261231_F_0000.csv', udiff)
old = os.path.join(tmp, 'sec_bhavdata_full.csv')
open(old, 'w').write('SYMBOL, SERIES, DATE1, PREV_CLOSE, OPEN_PRICE, CLOSE_PRICE\nNIFTYBEES, EQ, 30-Dec-2026, 279, 280, 280.00\n')
amfi = os.path.join(tmp, 'NAVAll.txt')
open(amfi, 'w').write('Scheme Code;ISIN Div Payout/ ISIN Growth;ISIN Div Reinvestment;Scheme Name;Plan;Option;Net Asset Value;Date\n \n'
                      'Open Ended Schemes(Equity Scheme - Flexi Cap Fund)\n \nExample Mutual Fund\n'
                      '999001;INF000X01AB1;-;Example Flexi Cap Fund - Direct Growth;Direct;Growth;85.4321;31-Dec-2026\n'
                      '999002;INF000X01AC9;-;Example Liquid Fund;Direct;Growth;N.A.;31-Dec-2026\n')
# made-up bank statements in common Indian bank layouts
csvb = os.path.join(tmp, 'statement.csv')
open(csvb, 'w').write('Account statement,,,,,,\nName: TEST,,,,,,\n,,,,,,\n'
  'Date,Narration,Chq./Ref.No.,Value Dt,Withdrawal Amt.,Deposit Amt.,Closing Balance\n'
  '02/01/27,UPI-SWIGGY-swiggy@icici-123456789012-Dinner,0000123,02/01/27,"1,250.00",,"50,000.00"\n'
  '03/01/27,UPI-ZERODHA BROKING-zerodha@hdfc-998877665544,0000124,03/01/27,"10,000.00",,"40,000.00"\n'
  '04/01/27,NEFT CR-EMPLOYER PVT LTD SALARY,0000125,04/01/27,,"90,000.00","130,000.00"\n'
  '05/01/27,UPI-BLINKIT-blinkit@axis-1122334455,0000126,05/01/27,640.50,,"129,359.50"\n'
  '06/01/27,POS 4XXX AMAZON PAY,0000127,06/01/27,"2,999.00",,"126,360.50"\n')
xl = os.path.join(tmp, 'statement.xlsx')
import openpyxl, datetime
wb = openpyxl.Workbook(); ws = wb.active
ws.append(['Statement of account']); ws.append([])
ws.append(['Txn Date', 'Value Date', 'Description', 'Ref No./Cheque No.', 'Debit', 'Credit', 'Balance'])
ws.append([datetime.datetime(2027, 1, 7), datetime.datetime(2027, 1, 7), 'UPI/UBER INDIA/uber@axl/Trip', '123', 350, None, 1000])
ws.append(['08 Jan 2027', '08 Jan 2027', 'TO TRANSFER-UPI/DR/4455667788/Mr Ravi', '124', 500, None, 500])
wb.save(xl)
htm = os.path.join(tmp, 'statement.xls')
open(htm, 'w').write('<html><body><table><tr><td>Tran Date</td><td>Particulars</td><td>Amount</td><td>Dr/Cr</td></tr>'
  '<tr><td>09-01-2027</td><td>ATM WDL CHENNAI</td><td>2,000.00</td><td>DR</td></tr><tr><td>09-01-2027</td><td>INTEREST</td><td>12.00</td><td>CR</td></tr></table></body></html>')
junk = os.path.join(tmp, 'notes.txt'); open(junk, 'w').write('hello\nworld\n')

with sync_playwright() as p:
    b = launch(p)
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2, is_mobile=True, has_touch=True, timezone_id='Asia/Kolkata')
    pg = ctx.new_page(); errors, reqs = [], []
    pg.on('pageerror', lambda e: errors.append(str(e))); pg.on('request', lambda r: reqs.append(r.url))
    pg.clock.install(time='2027-01-10T20:00:00+05:30')
    pg.goto(URL); pg.wait_for_timeout(200)
    pg.fill('#u-w', '80'); pg.fill('#u-gl', '70'); pg.fill('#u-gh', '73'); pg.fill('#u-gd', '2027-06-30'); pg.click('#setupForm .cta'); pg.wait_for_timeout(100)

    # Look: default Aurora, theme cycle, swatches, calm, liquid tab bar
    check(pg.evaluate("document.documentElement.dataset.theme") == 'aurora', 'Aurora is the default theme')
    check(pg.locator('.lq').count() == 1 and '0' in pg.inner_text('.lq'), 'Today shows the liquid habit circle')
    pg.click('[data-theme-cycle]'); pg.wait_for_timeout(80)
    check(pg.evaluate("document.documentElement.dataset.theme") == 'ember', 'tapping AURA switches to the next theme')
    pg.goto(URL + '#more'); pg.wait_for_timeout(120)
    pg.click('[data-theme-set=sakura]'); pg.wait_for_timeout(80)
    check(pg.evaluate("document.documentElement.dataset.theme") == 'sakura' and pg.evaluate("window.__aura.S.settings.theme") == 'sakura', 'theme swatch saves Sakura')
    pg.click('[data-sw=calm]'); pg.wait_for_timeout(200)
    check(pg.evaluate("document.documentElement.classList.contains('calm')") and pg.get_attribute('[data-sw=calm]', 'aria-checked') == 'true', 'Calm motion switch works')
    pg.click('[data-sw=calm]'); pg.wait_for_timeout(100)
    check(pg.locator('a[href="#learn"]').count() >= 1, 'Learn is reachable from More')
    lens = pg.evaluate("getComputedStyle(document.getElementById('lens')).transform")
    check(lens not in ('none', 'matrix(1, 0, 0, 1, 0, 0)'), f'tab lens sits under More ({lens})')

    # habits: confetti when the last habit is ticked
    pg.goto(URL + '#today'); pg.wait_for_timeout(100)
    ids = pg.evaluate("window.__aura.S.settings.habits.map(h => h.id)")
    for i in ids[:-1]: pg.click(f'[data-habit="{i}"]'); pg.wait_for_timeout(30)
    check(pg.locator('#confetti').count() == 0, 'no confetti before the day is full')
    pg.click(f'[data-habit="{ids[-1]}"]'); pg.wait_for_timeout(120)
    check(pg.locator('#confetti').count() == 1, 'confetti when every habit is done')
    check(pg.locator(f'[data-habit="{ids[-1]}"].draw svg').count() == 1, 'ticked chip draws its check')
    pg.wait_for_timeout(1500)
    check(pg.evaluate("document.getElementById('lqg').style.transform") == 'translateY(22px)', 'liquid rises to full')

    # Money: hidden amounts
    pg.goto(URL + '#money'); pg.wait_for_timeout(150)
    pg.click('[data-my=budget]'); pg.fill('#bd-inc', '90000'); pg.fill('#bd-0', '8000'); pg.fill('#bd-1', '3000'); pg.click('#bd-go'); pg.wait_for_timeout(80)
    body = pg.inner_text('#view')
    check('90,000' not in body and '₹ ••••' in body, 'income hidden by default')
    check('₹11,000' in body, 'budget total shows (₹11,000)')
    pg.click('[data-mo=exp]'); pg.fill('#ex-a', '7000'); pg.click('#ex-go'); pg.wait_for_timeout(80)
    check('Groceries' in pg.inner_text('#view') and pg.locator('.bar i.warn').count() >= 1, 'category past 80% turns amber')
    pg.click('[data-sw=reveal]'); pg.wait_for_timeout(250)
    body = pg.inner_text('#view')
    check('₹90,000' in body and pg.get_attribute('[data-sw=reveal]', 'aria-checked') == 'true', 'switch reveals income')
    check('92%' in body, 'savings so far 92% ((90000-7000)/90000)')
    pg.goto(URL + '#today'); pg.wait_for_timeout(60); pg.goto(URL + '#money'); pg.wait_for_timeout(100)
    check('₹90,000' not in pg.inner_text('#view'), 'amounts hide again after leaving Money')

    # bills
    pg.click('[data-my=bill]'); pg.click('#bl-go'); check(pg.is_visible('#bl-err'), 'bill needs name, amount, day')
    pg.fill('#bl-n', 'Rent'); pg.fill('#bl-a', '15000'); pg.fill('#bl-d', '5'); pg.click('#bl-go'); pg.wait_for_timeout(80)
    check('overdue by 5 days' in pg.inner_text('#view'), 'bill due on the 5th shows overdue on the 10th')
    pg.click('[data-my=paid]'); pg.wait_for_timeout(80)
    check('Paid ✓' in pg.inner_text('#view') and pg.evaluate("window.__aura.expMonth('2027-01').some(x => x.billId && x.amt === 15000)"), 'Mark paid logs the rent expense')

    # holdings
    pg.click('.ghost[data-my=hold]'); pg.click('[data-seg=it] [data-v="Stock/ETF"]'); pg.fill('#iv-n', 'Nifty ETF'); pg.fill('#iv-i', '2700'); pg.click('#iv-go')
    check(pg.is_visible('#iv-err'), 'stock needs units and symbol')
    pg.fill('#iv-u', '10'); pg.fill('#iv-s', 'niftybees'); pg.click('#iv-go'); pg.wait_for_timeout(60)
    pg.click('.ghost[data-my=hold]'); pg.click('[data-seg=it] [data-v="Stock/ETF"]'); pg.fill('#iv-n', 'Test Co'); pg.fill('#iv-u', '5'); pg.fill('#iv-s', 'TESTCO'); pg.fill('#iv-i', '450'); pg.click('#iv-go'); pg.wait_for_timeout(60)
    pg.click('.ghost[data-my=hold]'); pg.fill('#iv-n', 'Flexi fund'); pg.fill('#iv-c', '999001'); pg.fill('#iv-u', '100'); pg.fill('#iv-i', '8000'); pg.fill('#iv-sip', '2000'); pg.fill('#iv-sd', '5'); pg.click('#iv-go'); pg.wait_for_timeout(60)
    pg.click('.ghost[data-my=hold]'); pg.click('[data-seg=it] [data-v="Mutual fund"]'); pg.fill('#iv-n', 'Unknown fund'); pg.fill('#iv-c', '123'); pg.fill('#iv-u', '1'); pg.click('#iv-go'); pg.wait_for_timeout(60)
    pg.click('.ghost[data-my=hold]'); pg.click('[data-seg=it] [data-v="Cash/bank"]'); pg.fill('#iv-n', 'Savings account'); pg.fill('#iv-v', '50000'); pg.click('#iv-go'); pg.wait_for_timeout(60)
    check(pg.evaluate("window.__aura.invTotals().val") == 2700 + 450 + 8000 + 50000, 'before prices, values fall back to amount invested')

    # price files
    pg.set_input_files('#pxfile', zp); pg.wait_for_timeout(400)
    t = pg.inner_text('#panel')
    check('NSE prices loaded' in t and 'Nifty ETF' in t and 'Test Co' in t, f'NSE UDiFF zip read and matched ({t[:120]})')
    pg.click('#panel [data-close]')
    px = pg.evaluate("window.__aura.S.settings.px")
    vals = sorted(round(v['p'], 2) for v in px.values())
    check(vals == [100.0, 281.5], f'EQ series preferred over BE, quoted commas handled ({vals})')
    check(len(px) == 2, 'only held prices are stored')
    pg.set_input_files('#pxfile', amfi); pg.wait_for_timeout(300)
    t = pg.inner_text('#panel')
    check('Mutual fund NAVs loaded' in t and 'Flexi fund' in t and 'Not found: Unknown fund' in t, 'AMFI NAVAll.txt (new 8-column layout) read')
    pg.click('#panel [data-close]')
    v = pg.evaluate("window.__aura.invTotals().val")
    check(abs(v - (2815 + 500 + 8543.21 + 0 + 50000)) < 0.01, f'net worth uses file prices ({v})')
    pg.set_input_files('#pxfile', old); pg.wait_for_timeout(300); pg.click('#panel [data-close]')
    check(abs(pg.evaluate("window.__aura.hVal(window.__aura.S.settings.inv[0])") - 2800) < 0.01, 'older NSE column names (SYMBOL, CLOSE_PRICE) also read')
    pg.set_input_files('#pxfile', junk); pg.wait_for_timeout(200)
    check('Not a price file' in pg.inner_text('#panel'), 'a random file is refused politely'); pg.click('#panel [data-close]')
    check(pg.locator('.alloc i').count() == 3, 'allocation bar by type')
    check('₹ ••••' in pg.inner_text('#view') and '50,000' not in pg.inner_text('#view'), 'investment values hidden by default')
    check('%' in pg.inner_text('.card:has(.alloc)'), 'gain and allocation percentages stay visible')
    pg.screenshot(path=f'{SHOTS}/money.png', full_page=True)
    pg.set_viewport_size({'width': 360, 'height': 780}); pg.wait_for_timeout(80)
    check(pg.evaluate(CUT), 'Money fits a 360px screen')
    pg.click('[data-sw=reveal]'); pg.wait_for_timeout(200)
    check(pg.evaluate(CUT), 'Money fits 360px with amounts showing')
    pg.screenshot(path=f'{SHOTS}/money-open.png', full_page=True)
    pg.goto(URL + '#today'); pg.wait_for_timeout(200)
    check(pg.evaluate(CUT), 'Today fits 360px with the hero')
    pg.screenshot(path=f'{SHOTS}/today-sakura.png')

    # XIRR
    check(abs(pg.evaluate("window.__aura.xirr([{d:'2026-01-10',a:-10000},{d:'2027-01-10',a:11000}])") - 0.10) < 1e-4, 'XIRR: ₹10,000 to ₹11,000 in a year is 10%')
    check(pg.evaluate("window.__aura.xirr([{d:'2027-01-01',a:-100},{d:'2027-01-10',a:110}])") is None, 'XIRR not shown for under 30 days')
    pg.set_viewport_size({'width': 390, 'height': 844}); pg.goto(URL + '#money'); pg.wait_for_timeout(100)
    pg.click('[data-my=hold][data-id]:has-text("Flexi fund")'); pg.fill('#iv-since', '2026-01-10'); pg.click('#iv-go'); pg.wait_for_timeout(80)
    x = pg.evaluate("window.__aura.hXirr(window.__aura.S.settings.inv.find(h => h.name === 'Flexi fund'))")
    check(x is not None and 'XIRR' in pg.inner_text('#view'), f'SIP holding with a start date shows XIRR ({x})')
    # bank statements
    n0 = pg.evaluate("window.__aura.S.settings.exp.length")
    pg.set_input_files('#bkfile', csvb); pg.wait_for_timeout(300)
    t = pg.inner_text('#panel')
    check('3 spends' in t and 'Left out 1' in t, f'CSV statement: 3 spends, Zerodha left out ({t[:160]})')
    pg.click('#bk-go'); pg.wait_for_timeout(100)
    e = pg.evaluate("window.__aura.S.settings.exp.filter(x => x.src === 'bank')")
    cats = sorted((x['cat'], x['amt']) for x in e)
    check(cats == [('Eating out', 1250), ('Groceries', 641), ('Shopping', 2999)], f'auto categories and amounts ({cats})')
    check(not any(any(ch.isdigit() for ch in x['note'][:0]) or '123456789012' in x['note'] for x in e), 'long reference numbers removed from notes')
    pg.set_input_files('#bkfile', csvb); pg.wait_for_timeout(300)
    check('3 already imported' in pg.inner_text('#panel') and pg.locator('#bk-go').count() == 0, 'same statement twice adds nothing')
    pg.click('#panel [data-close]')
    pg.set_input_files('#bkfile', xl); pg.wait_for_timeout(400)
    t = pg.inner_text('#panel'); check('2 spends' in t, f'Excel .xlsx statement read ({t[:120]})'); pg.click('#bk-go'); pg.wait_for_timeout(80)
    check(pg.evaluate("window.__aura.S.settings.exp.some(x => x.date === '2027-01-07' && x.amt === 350 && x.cat === 'Transport')"), 'xlsx date cell and Uber category')
    pg.set_input_files('#bkfile', htm); pg.wait_for_timeout(300)
    t = pg.inner_text('#panel'); check('1 spends' in t and '2,000' in t, f'HTML-style .xls with Dr/Cr column read ({t[:120]})'); pg.click('#bk-go'); pg.wait_for_timeout(80)
    check(pg.evaluate("window.__aura.S.settings.exp.length") == n0 + 6, 'six bank expenses in total')
    pg.click('[data-my=allexp]'); pg.wait_for_timeout(60)
    pg.click('[data-my=recat]:has-text("ATM")'); pg.click('[data-seg=rc] [data-v="Family"]'); pg.click('#rc-go'); pg.wait_for_timeout(60)
    check(pg.evaluate("window.__aura.S.settings.exp.some(x => x.amt === 2000 && x.cat === 'Family')"), 'tap an expense to change its category')
    pg.set_viewport_size({'width': 360, 'height': 780}); pg.wait_for_timeout(80)
    check(pg.evaluate(CUT), 'Money with bank expenses fits 360px')
    check(pg.evaluate("window.__aura.parseDate('31-Dec-2026')") == '2026-12-31' and pg.evaluate("window.__aura.parseDate('5/1/27')") == '2027-01-05', 'date formats dd-Mon-yyyy and d/m/yy')

    # daily rhythm, goals, Mint theme
    pg.set_viewport_size({'width': 390, 'height': 844}); pg.goto(URL + '#money'); pg.wait_for_timeout(150)
    check(pg.locator('.rhy .rb').count() == 7, 'daily rhythm shows 7 days')
    pg.click('.rb[data-d="2027-01-06"]'); pg.wait_for_timeout(800)
    check(pg.inner_text('#rhy-amt') == '₹2,999' and pg.get_attribute('.rb[data-d="2027-01-06"]', 'aria-pressed') == 'true', 'tapping a day shows its spend (₹2,999 on 6 Jan)')
    pg.click('[data-my=rwk][data-v="-1"]'); pg.wait_for_timeout(100)
    check(pg.locator('.rb[data-d="2027-01-03"]').count() == 1 and pg.locator('.rb[data-d="2027-01-10"]').count() == 0, 'previous week')
    pg.click('[data-my=rwk][data-v="1"]'); pg.wait_for_timeout(100)
    pg.click('button.ghost[data-my=goal]'); pg.click('#gl-go'); check(pg.is_visible('#gl-err'), 'goal needs name and target')
    pg.fill('#gl-n', 'Camera fund'); pg.fill('#gl-t', '60000'); pg.fill('#gl-s', '36000'); pg.fill('#gl-b', '2027-12-31'); pg.click('#gl-go'); pg.wait_for_timeout(100)
    check(pg.locator('[data-goal] .blocks i.f').count() == 6, '60% saved fills 6 of 10 blocks')
    check(pg.inner_text('[data-goal] .st') == 'On track', 'goal ahead of pace shows On track')
    pg.click('[data-goal] [data-my=gadd][data-a="5000"]'); pg.wait_for_timeout(120)
    check(pg.locator('.coin').count() == 1, 'coin drops into the goal')
    pg.wait_for_timeout(900)
    g = pg.evaluate("window.__aura.S.settings.goals[0]")
    check(g['saved'] == 41000 and pg.locator('[data-goal] .blocks i.pt').count() == 1, 'goal saved ₹41,000 with a part-filled block')
    check(pg.evaluate("window.__aura.goalState({saved:100,target:1000,start:'2026-01-10',by:'2027-07-10'})")[0] == 'Behind', 'goal behind pace shows Behind')
    check(pg.evaluate(CUT.replace('360', '390').replace('361', '391')), 'rhythm and goals fit (390)')
    pg.goto(URL + '#more'); pg.wait_for_timeout(80); pg.click('[data-theme-set=mint]'); pg.wait_for_timeout(100)
    check(pg.evaluate("document.documentElement.dataset.theme") == 'mint' and pg.evaluate("getComputedStyle(document.documentElement).colorScheme") == 'light', 'Mint light theme')
    for t in ['today', 'food', 'train', 'focus', 'money', 'more']:
        pg.goto(URL + '#' + t); pg.wait_for_timeout(700); pg.screenshot(path=f'{SHOTS}/mint-{t}.png', full_page=(t == 'money'))
    pg.set_viewport_size({'width': 360, 'height': 780}); pg.wait_for_timeout(80)
    check(pg.evaluate(CUT), 'Money fits 360px in Mint')

    ext = [u for u in reqs if not u.startswith(('file://', 'data:', 'blob:'))]
    check(not ext, f'zero network requests ({ext})')
    check(not errors, f'no JS errors {errors}')
    b.close()
print('\n%d failure(s)' % len(fails)); sys.exit(1 if fails else 0)
