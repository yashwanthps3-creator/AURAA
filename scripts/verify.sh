#!/usr/bin/env bash
# npm run verify — prove AURA still works. Uses a throwaway browser profile, never real data.
set -euo pipefail
cd "$(dirname "$0")/.."
echo "→ interaction tests (iPhone viewport)"; python3 tests/test_v1.py
echo "→ train tests"; python3 tests/test_train.py
echo "→ food tests"; python3 tests/test_food.py
echo "→ focus, money, jobs, report tests"; python3 tests/test_focus_more.py
echo "→ learn tests"; python3 tests/test_learn.py
echo "→ money, price files, themes, motion"; python3 tests/test_money.py
echo "→ low-effort mode, habits, sharing, Android"; python3 tests/test_light.py
echo "→ offline test (service worker)"; python3 tests/test_offline.py
echo "→ privacy check: no background network calls, outside links only to an allowlist (opened by your tap)"
if grep -nE "https?://" index.html sw.js | grep -vE "w3.org/2000/svg|https://open\.spotify\.com/search/|https://podcasts\.apple\.com/search\?term="; then echo "FAILED: app code references an outside host. AURA must not call out."; exit 1; fi
if grep -noE "https?://[^\"' )]+" learn/lessons.js learn/py-worker.mjs | grep -vE "py4e\.com|sqlbolt\.com|developers\.google\.com/machine-learning|huggingface\.co/learn|karpathy\.ai/zero-to-hero"; then echo "FAILED: Learn files reference an unexpected outside host."; exit 1; fi
if grep -nE "XMLHttpRequest|sendBeacon|new WebSocket|EventSource|<script[^>]+src=|<img[^>]+src=.http|fetch\(" index.html; then echo "FAILED: app code makes a network call."; exit 1; fi
echo "verify: all good"
