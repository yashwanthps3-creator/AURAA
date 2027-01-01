# Lessons
- 26 Nov 2026: User wants AURA fully private: no AI integration, no cloud sync, no data leaving the phone, nothing any AI can read. Never add network calls, cloud storage, AI features or third-party fonts. Any "AI review" is at most a manual copy-out the user triggers.
- 26 Nov 2026: Day boundary is 4 AM, not midnight, for late sleepers. Test time-dependent logic with a fixed clock.
- 31 Dec 2026: Work that only lives in the session workspace can vanish. Push to the repo as soon as it is reachable.
- 31 Dec 2026: The repo is public. Never put the user's personal details (name, body stats, goals, health, routine) in code, defaults, tests or task notes. Use generic defaults and on-phone setup.
- 31 Dec 2026: scrollWidth checks miss clipped content because body uses overflow-x:clip. Also check element bounding boxes against the viewport width.
- 31 Dec 2026: Pyodide 314.x needs a module worker ({type:'module'} + pyodide.mjs); classic workers throw. Validate every lesson answer against real sample data (an answer with zero rows is a broken lesson).
- 2 Jan 2027: a list row and an Add button shared the same data attribute (data-my=hold); the test clicked the row. Give add buttons a distinct selector, and in tests target `.ghost[data-my=…]`.
- 2 Jan 2027: `[hidden]` loses to a class that sets display (e.g. `.two{display:grid}`). Keep `.panel [hidden]{display:none!important}`.
- 2 Jan 2027: AMFI NAVAll.txt changed to 8 columns (Plan, Option added). Parse files by header names, never by column position.
