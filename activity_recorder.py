
from pynput import mouse, keyboard
import json
from datetime import datetime

activities = []

# Record mouse clicks
def on_click(x, y, button, pressed):
    if pressed:
        activity = {
            "type": "mouse_click",
            "x": x,
            "y": y,
            "button": str(button),
            "time": datetime.now().isoformat()
        }

        activities.append(activity)
        print(activity)

# Stop recording when ESC is pressed
def on_press(key):
    if key == keyboard.Key.esc:
        return False

    # Record only selected navigation keys
    if key in [keyboard.Key.enter,
               keyboard.Key.tab,
               keyboard.Key.up,
               keyboard.Key.down]:
        activity = {
            "type": "keyboard",
            "key": str(key),
            "time": datetime.now().isoformat()
        }

        activities.append(activity)
        print(activity)

print("Recording started. Press ESC to stop.")

mouse_listener = mouse.Listener(on_click=on_click)
mouse_listener.start()

with keyboard.Listener(on_press=on_press) as listener:
    listener.join()

mouse_listener.stop()
mouse_listener.join()

# Save recorded activities
with open("activities.json", "w") as file:
    json.dump(activities, file, indent=4)

print("Activities saved successfully!")
