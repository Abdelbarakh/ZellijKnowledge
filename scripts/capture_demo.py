import os
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

from playwright.sync_api import sync_playwright


def capture(browser, scheme):
    page = browser.new_page(
        viewport={"width": 1440, "height": 1200},
        device_scale_factor=1,
        color_scheme=scheme,
    )
    page.goto("http://127.0.0.1:8510")
    page.get_by_role("button", name="Load demo documents").wait_for(timeout=30000)
    page.get_by_role("button", name="Load demo documents").click()
    page.get_by_text("3", exact=True).first.wait_for(timeout=20000)
    page.get_by_role("textbox", name="Search or ask a question").fill("multifactor authentication")
    page.get_by_role("button", name="Search", exact=True).click()
    page.get_by_text("IT security guide.pdf · Page 1", exact=True).first.wait_for(timeout=20000)
    page.screenshot(path=f"artifacts/dashboard-{scheme}.png", full_page=True)
    page.set_viewport_size({"width": 430, "height": 932})
    page.wait_for_timeout(800)
    page.screenshot(path=f"artifacts/mobile-{scheme}.png", full_page=True)
    page.close()


Path("artifacts").mkdir(exist_ok=True)
env = dict(os.environ, ZELLIJ_ALLOW_UPLOADS="0")
p = subprocess.Popen(
    [sys.executable, "-m", "streamlit", "run", "app.py", "--server.port", "8510", "--server.address", "127.0.0.1"],
    env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
)
try:
    for _ in range(60):
        try:
            urllib.request.urlopen("http://127.0.0.1:8510/_stcore/health", timeout=1)
            break
        except OSError:
            time.sleep(.5)
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for scheme in ("light", "dark"):
            capture(browser, scheme)
        browser.close()
finally:
    p.terminate()
    p.wait(timeout=10)
