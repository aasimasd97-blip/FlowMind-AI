import cv2
import easyocr
import json

# Load the screenshot
image = cv2.imread("screenshots/screen.png")

# Load the pretrained deep learning model
reader = easyocr.Reader(['en'], gpu=False)

# Recognise text from the image
results = reader.readtext(image)

detected_text = []

# Process detected text
for bbox, text, confidence in results:

    print(text)

    detected_text.append({
        "text": text,
        "confidence": float(confidence)
    })

    # Draw a rectangle around the text
    top_left = tuple(map(int, bbox[0]))
    bottom_right = tuple(map(int, bbox[2]))

    cv2.rectangle(image, top_left,
                  bottom_right, (0, 255, 0), 2)

# Save processed image
cv2.imwrite("screenshots/recognised.png", image)

# Save recognised text
with open("detected_text.json", "w") as file:
    json.dump(detected_text, file, indent=4)

print("Screen recognition completed!")