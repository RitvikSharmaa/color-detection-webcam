import cv2
from util import get_limits
from PIL import Image, ImageDraw
import numpy as np

# Yellow color in RGB
yellow = [0, 255, 255]

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("❌ Could not open webcam")
    exit()

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Convert BGR → HSV
    hsvImage = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Get HSV limits for yellow
    lowerLimit, upperLimit = get_limits(color=yellow)

    # Create mask
    mask = cv2.inRange(hsvImage, lowerLimit, upperLimit)
    mask = cv2.medianBlur(mask, 5)

    # Find contours
    contours, _ = cv2.findContours(
        mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
    )

    # Convert OpenCV frame → PIL Image
    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    pil_image = Image.fromarray(frame_rgb)
    draw = ImageDraw.Draw(pil_image)

    for cnt in contours:
        area = cv2.contourArea(cnt)
        if area > 500:
            x, y, w, h = cv2.boundingRect(cnt)

            # Draw rectangle using PIL
            draw.rectangle(
                [(x, y), (x + w, y + h)],
                outline="green",
                width=3
            )

    # Convert PIL Image → OpenCV format
    frame = cv2.cvtColor(np.array(pil_image), cv2.COLOR_RGB2BGR)

    cv2.imshow("Yellow Detection (PIL Box)", frame)
    

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
