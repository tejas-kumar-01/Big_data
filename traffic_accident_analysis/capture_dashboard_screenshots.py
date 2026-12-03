"""
Automated Screenshot Capture Script for Streamlit Dashboard.
Spawns the Streamlit dashboard on localhost and uses Selenium headless Chrome
to capture high-resolution screenshots of every page for documentation and reporting.
"""

import os
import sys
import time
import subprocess
import requests
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def capture_all_screenshots():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    screenshots_dir = os.path.join(base_dir, "screenshots")
    os.makedirs(screenshots_dir, exist_ok=True)

    port = 8501
    url = f"http://localhost:{port}"

    print(f"[SCREENSHOT] Starting Streamlit server on {url}...")
    app_path = os.path.join(base_dir, "app.py")
    server_process = subprocess.Popen(
        [
            sys.executable, "-m", "streamlit", "run", app_path,
            "--server.port", str(port),
            "--server.headless", "true",
            "--browser.gatherUsageStats", "false"
        ],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        cwd=base_dir
    )

    # Poll until server responds
    server_ready = False
    for attempt in range(30):
        time.sleep(1)
        try:
            r = requests.get(url, timeout=2)
            if r.status_code == 200:
                server_ready = True
                print(f"[SCREENSHOT] Streamlit server is ready after {attempt + 1} seconds.")
                break
        except Exception:
            pass

    if not server_ready:
        print("[ERROR] Streamlit server failed to start within 30 seconds.")
        server_process.kill()
        return

    # Setup Selenium Headless Chrome
    chrome_options = Options()
    chrome_options.add_argument("--headless=new")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(options=chrome_options)
    driver.set_window_size(1920, 1080)

    try:
        print("[SCREENSHOT] Navigating to dashboard...")
        driver.get(url)
        time.sleep(5)  # Wait for initial render

        pages = [
            ("📊 Executive Overview", "dashboard_01_overview.png"),
            ("📈 Accident Trends", "dashboard_02_trends.png"),
            ("📍 Location Analysis", "dashboard_03_locations.png"),
            ("🌧️ Accident Conditions", "dashboard_04_conditions.png"),
            ("🔍 Interactive Data Explorer", "dashboard_05_explorer.png"),
            ("⚡ PySpark Architecture", "dashboard_06_pyspark.png")
        ]

        for nav_label, out_name in pages:
            print(f"[SCREENSHOT] Capturing: '{nav_label}' -> '{out_name}'...")
            
            # Find and click radio button with matching label
            try:
                # Find all radio options in the sidebar
                radios = driver.find_elements(By.XPATH, f"//label[contains(., '{nav_label}')]")
                if radios:
                    radios[0].click()
                    time.sleep(4)  # Wait for page charts and pydeck to render
                else:
                    print(f"[WARN] Radio button for '{nav_label}' not found by label, using direct click...")
            except Exception as e:
                print(f"[WARN] Could not click '{nav_label}': {e}")

            out_path = os.path.join(screenshots_dir, out_name)
            # Set window height to capture full scroll if possible or standard HD
            driver.save_screenshot(out_path)
            print(f"[SAVED] Saved screenshot to {out_path}")

    finally:
        print("[SCREENSHOT] Cleaning up browser and server...")
        driver.quit()
        server_process.kill()
        print("[DONE] Screenshot capture workflow complete.")

if __name__ == "__main__":
    capture_all_screenshots()
