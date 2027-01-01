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
