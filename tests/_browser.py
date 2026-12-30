import os
def launch(p):
    exe = os.environ.get('CHROME_PATH') or next((c for c in ['/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'] if os.path.exists(c)), None)
    return p.chromium.launch(executable_path=exe) if exe else p.chromium.launch()
