import pyautogui
import json
import time

# Enable emergency stop
pyautogui.FAILSAFE = True

# Load recorded activities
with open("activities.json", "r") as file:
    activities = json.load(file)

print("Total recorded actions:", len(activities))

# Ask for user permission
permission = input("Execute workflow? (yes/no): ")

if permission.lower() != "yes":
    print("Automation cancelled.")
    exit()

print("Automation starts in 5 seconds...")
time.sleep(5)

# Execute recorded activities
try:
    for activity in activities:

        if activity["type"] == "mouse_click":

            x = activity["x"]
            y = activity["y"]

            if activity["button"] == "Button.left":
                pyautogui.click(x, y)

            elif activity["button"] == "Button.right":
                pyautogui.rightClick(x, y)

            print("Clicked at:", x, y)

        elif activity["type"] == "keyboard":

            key = activity["key"].replace("Key.", "")

            if key in ["enter", "tab", "up", "down"]:
                pyautogui.press(key)
                print("Pressed:", key)

        time.sleep(1)

    print("Workflow completed successfully!")

except pyautogui.FailSafeException:
    print("Emergency stop activated!")