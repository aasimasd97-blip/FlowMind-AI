import pyautogui
import joblib
import numpy as np

# Load the Day 4 trained ML model
model = joblib.load("workflow_model.pkl")

# Get screen dimensions
width, height = pyautogui.size()

# Check whether a position is valid
def is_valid(x, y):
    return 0 <= x < width and 0 <= y < height

# Find an alternative position
def recover_position(x, y):

    centers = model.cluster_centers_

    valid_centers = [
        center for center in centers
        if is_valid(center[0], center[1])
    ]

    if not valid_centers:
        return None

    nearest = min(
        valid_centers,
        key=lambda c: np.linalg.norm(c - [x, y])
    )

    return int(nearest[0]), int(nearest[1])

# Get test coordinates
x = int(input("Enter X position: "))
y = int(input("Enter Y position: "))

if is_valid(x, y):
    print("Position is valid.")

else:
    print("Error detected: Invalid position!")

    recovered = recover_position(x, y)

    if recovered:
        print("Suggested position:", recovered)
        print("Recovery suggestion successful!")
    else:
        print("Recovery failed. Manual review needed.")