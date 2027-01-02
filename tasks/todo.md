# AURA — Build Plan

Web app installed via Safari > Share > Add to Home Screen, hosted on the user's GitHub Pages (yashwanthps3-creator/AURAA).
PRIVATE BY DESIGN: no AI, no cloud, zero network calls from app code; data only in the phone's storage + user-saved backup file.

## Milestones (checkpoint with user after each)
- [x] v1 Core: first-open setup, design system, Morning check-in, Evening check-out, habits + streaks, water, steps, weight trend + needed pace, focus goal, targets, backup/restore/delete, offline PWA
- [x] Learn: Pyodide 314.0.8 (module worker, 60 s stop) + sql.js 1.17.0 self-hosted in learn/vendor; 24 original lessons (8 Python, 8 SQL on made-up treasury data, 8 AI with quiz); answers verified on CPython and in-app engines; completing a lesson ticks Study AI; builder at learn/src/build_lessons.py
- [ ] CMA question of the day (not built: needs a trustworthy question source)
- [x] Food: 20 high-protein dishes (chicken/paneer/soya/eggs, any cuisine) with macros computed from verified per-ingredient values, food log with portions + extra roti/rice, live protein/calorie tiles on Today, meal-prep batches (3-day fridge flag), weekly plan -> grocery list, monthly budget in INR, custom foods
- [x] Train: workout logger from split (rest timer, last-time prefill, suggested-not-automatic progression), athletic plan (single-leg, carries, core), easy-return joint-friendly phase (14 days), daily 10-min mobility, sport/cardio calories (2024 Compendium METs), records + weekly volume, 14-night sleep stats, coach notes on phone
- [x] Focus: timer that survives app close, auto-tick Focused work at goal, scroll-urge swap (podcast search link / mobility / lesson / breathing), focused vs scrolled 7-day chart, Screen Time + Shortcuts nudge guide
- [x] Money (in More): expenses by category in INR, month vs last month; Food budget reads the Groceries category
- [x] Jobs tracker, weekly report + copy summary, Apple Health steps via Shortcut + clipboard paste

## Decisions
- No personal details in this repo (it is public). Name, weight and goals are entered on first open and stored only on the phone.
- App shows the pace a goal needs and flags anything above 1 kg/week.
- Day rolls over at 4 AM, not midnight, for late sleepers.
- No external feeds into the app (it makes no network calls).

## Verification
`npm run verify`: 25 Playwright checks on 390/360px iPhone viewports, offline test, privacy grep.

## Review
- v1 (26 Nov): all checks pass. Removed cloud db sync, AI capabilities, Google Fonts.
- 31 Dec: workspace was reset; v1 rebuilt from the surviving copy with all fixes reapplied; verify passes again.
- 31 Dec: removed hard-coded personal defaults (name, age, height, weight, goal) from public code; added first-open setup. verify passes.
- 31 Dec: Train tab built; 23 Train checks pass. Order agreed: Train -> Food -> Focus -> Learn.
- 31 Dec: Food tab built (21 checks). Added stricter 'nothing cut off at right edge' checks to all suites after a clipped-layout bug the old overflow check missed.
- 31 Dec: Focus, Money, Jobs, report, Health paste built (23 checks). Privacy check now allows only tap-to-open podcast search links and blocks fetch/XHR/beacons/external scripts.
- 31 Dec: Learn built (17 checks incl. every answer passing on the phone engines). Found and fixed sql5 returning no rows; builder now refuses empty answers.
- 2 Jan: Low-effort mode: Usual morning (one tap), weekly weigh-in card, auto-ticked habits (sleep on time, good food via protein, gym, study, focused work), shorter check-out with All good, quick-add favourite meals + same as yesterday, food extras hidden by default. Habits editable; Share card; Android shows Digital Wellbeing guide and hides Apple Health bits. Reminders live in iOS Reminders (web apps can't schedule notifications without a server). Blocking reels needs a native app + Apple Family Controls entitlement, so ScreenZen is recommended instead.

## 2 Jan 2027 — Aurora look, themes, motion, Money tab, price files
- [x] Aurora glass look (design option D2) with 4 switchable themes: Aurora, Ember, Mercury, Sakura (More → Look and feel, or tap AURA at the top)
- [x] Calm motion switch; Reduce Motion respected
- [x] Liquid-glass tab bar with springy lens; tabs now Today/Food/Train/Focus/Money/More; Learn opens from More
- [x] Today: liquid habit circle that rises per tick; chips pop and draw a check; confetti on full day and on close day
- [x] Haptics: iPhone switch-control tap (iOS 18+), Android vibrate; on/off switch
- [x] Money tab: income/savings/investments hidden until the switch is flipped (auto-hides on leave, after 60 s, or app hidden); budgets with 80% amber / over red; daily allowance; bills with Mark paid; recent expenses; investments with allocation; emergency fund
- [x] Price files read on the phone: NSE bhavcopy (UDiFF zip/csv and older SYMBOL/CLOSE_PRICE csv) and AMFI NAVAll.txt (8-column 2026 layout); keeps only held prices
- [x] tests/test_money.py added to verify; sw cache aura-v8
### Review
- All 8 suites pass, privacy check passes. Not yet verified on a real iPhone: haptic switch trick, backdrop blur performance, DecompressionStream zip read (Safari 16.4+).
### Parked (needs Yashwanth)
- XIRR for SIPs needs purchase dates; not built.
- Separate scheduled market task (NSE/AMFI pull + rule-based scan) needs hosts allowed in claude.ai settings and a private repo.

## 2 Jan 2027 (later) — XIRR, bank statements
- [x] "First invested on" date per holding; XIRR per holding and for the portfolio (SIP dates generated monthly, so approximate); hidden under 30 days
- [x] Bank statement import on the phone: CSV, .xlsx, and HTML tables saved as .xls; finds Date/Narration/Withdrawal or Amount+Dr/Cr columns by name; auto category by merchant words; leaves out investments, card bills and self transfers; skips credits; de-duplicates; strips long reference numbers from notes
- [x] Tap any expense to change category or delete; "Show all" for the month
- [x] Tests in test_money.py; sw cache aura-v9
### Parked
- Old binary .xls and PDF statements: user exports CSV/xlsx instead (message shown in app)
- Broker tradebook CSV import (to fill holdings and exact XIRR) — not built

## 2 Jan 2027 (evening) — interactions from the Mintday reference (own code)
- [x] Daily rhythm card: last 7 days of spend as bars, tap a day to see its amount (count-up) and purchases, week arrows
- [x] Savings goals: 10-block progress, +₹1k/+₹3k/+₹5k chips, coin drops into the block, On track/Behind/Done chip, confetti when reached
- [x] Category emoji on expense rows; Mint light theme (5th theme) with pastel tinted cards
- [x] Tests added; sw cache aura-v10
