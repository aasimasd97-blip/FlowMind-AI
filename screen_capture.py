import os

import pyautogui
os.makedirs("screenshots",exist_ok=True)
screenshot=pyautogui.screenshot()
screenshot.save("screenshots/screen.png")

print("screen shot captured successfully!")
