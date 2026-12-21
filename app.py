import cv2
from collections import deque, Counter
from ultralytics import YOLO

model = YOLO(r"models\v1.pt")
cap = cv2.VideoCapture(0)
history = deque(maxlen=8)

while True:
    ret, frame = cap.read()
    if not ret:
        break
    r = model(frame, verbose=False)[0]
    name = r.names[r.probs.top1]
    conf = float(r.probs.top1conf)

    history.append(name if conf > 0.7 else "Unknown")
    label = Counter(history).most_common(1)[0][0]

    cv2.putText(frame, f"{label} ({conf*100:.0f}%)", (20, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    cv2.imshow("AI Product Recognition", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()