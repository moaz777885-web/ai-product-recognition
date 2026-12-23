import cv2, os, time

# Load class names from classes.txt
with open("classes.txt") as f:
    classes = [line.strip() for line in f if line.strip()]

TARGET = 150        # images per class for today
INTERVAL = 0.6     # seconds between automatic saves

# Make a folder for each class and count what already exists
counts = {}
for c in classes:
    os.makedirs(f"raw/{c}", exist_ok=True)
    counts[c] = len(os.listdir(f"raw/{c}"))

idx = 0



capturing = False
last_save = 0

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    label = classes[idx]
    now = time.time()

    # Auto-save while capturing is ON
    if capturing and now - last_save >= INTERVAL:
        cv2.imwrite(f"raw/{label}/{int(now * 1000)}.jpg", frame)
        counts[label] += 1
        last_save = now
        if counts[label] >= TARGET:
            capturing = False      # stop automatically at the target

    # Draw info on a copy, so the saved images stay clean
    show = frame.copy()
    done = counts[label] >= TARGET
    color = (0, 200, 0) if done else (0, 165, 255)
    status = "CAPTURING" if capturing else "PAUSED"
    cv2.putText(show, f"{label}: {counts[label]}/{TARGET}  [{status}]",
                (15, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.9, color, 2)
    cv2.putText(show, "SPACE=start/stop  N=next  P=previous  Q=quit",
                (15, show.shape[0] - 15), cv2.FONT_HERSHEY_SIMPLEX,
                0.6, (255, 255, 255), 1)
    cv2.imshow("Collect images", show)

    key = cv2.waitKey(1) & 0xFF
    if key == ord(' '):
        capturing = not capturing
    elif key == ord('n'):
        idx = (idx + 1) % len(classes)
        capturing = False
    elif key == ord('p'):
        idx = (idx - 1) % len(classes)
        capturing = False
    elif key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
