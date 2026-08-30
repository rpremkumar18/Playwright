# Open cricbuzz website --> open the live score page --> take screenshot of the page and send me the screenshot to my whatsapp number (9486669660) (use whatapp desktop app). 
from playwright.sync_api import sync_playwright
import time
import subprocess
import pyautogui
import pyperclip
from PIL import Image
import win32clipboard
import io

PHONE_NUMBER = "9486669660"
SCREENSHOT = "cricbuzz_live_score.png"


with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page(viewport={"width": 1440, "height": 900})

    # Open Cricbuzz
    page.goto("https://www.cricbuzz.com/", wait_until="domcontentloaded")
    page.wait_for_timeout(3000)

    # Open Live Scores
    page.get_by_text("Live Scores", exact=True).click()
    page.wait_for_timeout(5000)

    # Take screenshot
    page.screenshot(path=SCREENSHOT, full_page=True)
    browser.close()

    image = Image.open(SCREENSHOT).convert("RGB")

    output = io.BytesIO()
    image.save(output, "BMP")
    data = output.getvalue()[14:]
    output.close()

    win32clipboard.OpenClipboard()
    win32clipboard.EmptyClipboard()
    win32clipboard.SetClipboardData(win32clipboard.CF_DIB, data)
    win32clipboard.CloseClipboard()

# Open WhatsApp Desktop application
    subprocess.Popen("start whatsapp:", shell=True)
    time.sleep(5)

# Search for the WhatsApp number
pyautogui.hotkey("ctrl", "f")
time.sleep(1)
pyautogui.hotkey("ctrl", "a")
pyautogui.hotkey("delete")
pyautogui.write(PHONE_NUMBER, interval=0.05)
pyautogui.press("enter")
time.sleep(3)
pyautogui.hotkey("ctrl", "v")
time.sleep(2)
pyautogui.hotkey("enter")
time.sleep(2)
pyautogui.hotkey("alt", "f4")

# send the screenshot to the WhatsApp
#pyautogui.hotkey("ctrl", "v")
#pyautogui.press("enter")
#time.sleep(2)


print(f"Screenshot sent to WhatsApp number: {PHONE_NUMBER}")