import cv2
import numpy as np

cap = cv2.VideoCapture(0)

# Target zone coordinates (x1, y1, x2, y2) - adjust based on your frame size
target_zone = (220, 140, 420, 340)

score = 0
hit_registered = False  # prevents multiple counts for same continuous hit

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)  # mirror view, feels natural
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Red color range (red wraps around in HSV, so two ranges)
    lower_red1 = np.array([0, 150, 100])
    upper_red1 = np.array([8, 255, 255])
    lower_red2 = np.array([172, 150, 100])
    upper_red2 = np.array([180, 255, 255])
    mask = cv2.inRange(hsv, lower_red1, upper_red1) | cv2.inRange(hsv, lower_red2, upper_red2)

    mask = cv2.erode(mask, None, iterations=2)
    mask = cv2.dilate(mask, None, iterations=2)

    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    # Draw target zone
    cv2.rectangle(frame, target_zone[:2], target_zone[2:], (0, 255, 0), 2)
    cv2.putText(frame, "TARGET", (target_zone[0], target_zone[1] - 10),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

    hit_this_frame = False

    for c in contours:
        if cv2.contourArea(c) > 800:
            x, y, w, h = cv2.boundingRect(c)
            cx, cy = x + w // 2, y + h // 2
            cv2.circle(frame, (cx, cy), 8, (255, 0, 0), -1)
            cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)

            if target_zone[0] < cx < target_zone[2] and target_zone[1] < cy < target_zone[3]:
                hit_this_frame = True

    if hit_this_frame and not hit_registered:
        score += 1
        hit_registered = True
    elif not hit_this_frame:
        hit_registered = False

    if hit_this_frame:
        cv2.putText(frame, "HIT!", (250, 400), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 3)

    cv2.putText(frame, f"Score: {score}", (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

    cv2.imshow("Laser Hit Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()