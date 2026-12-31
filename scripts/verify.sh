#!/usr/bin/env bash
# npm run verify — prove AURA still works. Uses a throwaway browser profile, never real data.
set -euo pipefail
cd "$(dirname "$0")/.."
echo "→ interaction tests (iPhone viewport)"; python3 tests/test_v1.py
echo "→ train tests"; python3 tests/test_train.py
echo "→ food tests"; python3 tests/test_food.py
echo "→ offline test (service worker)"; python3 tests/test_offline.py
echo "→ privacy check: no outside hosts in app code"
if grep -nE "https?://" index.html sw.js | grep -vE "w3.org/2000/svg"; then echo "FAILED: app code references an outside host. AURA must not call out."; exit 1; fi
echo "verify: all good"
