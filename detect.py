import cv2
import threading
from ultralytics import YOLO

CAMERA_INDEX = 0
current_search = ""
lock = threading.Lock()

# Load YOLO model once (not inside the loop)
model = YOLO("yolov8n.pt")


def set_search(term):
    global current_search
    with lock:
        current_search = term.strip().lower()


def get_search():
    with lock:
        return current_search


def generate_frames():
    cap = cv2.VideoCapture(CAMERA_INDEX, cv2.CAP_DSHOW)

    if not cap.isOpened():
        print("Camera not opened")
        return

    while True:
        success, frame = cap.read()

        if not success:
            print("Failed to read frame")
            continue

        search = get_search()

        # Run YOLO detection on the frame
        results = model(frame, verbose=False)[0]

        for box in results.boxes:
            cls_id = int(box.cls[0])
            label = model.names[cls_id]
            conf = float(box.conf[0])

            # If search term is set, only show matching objects
            if search and search not in label.lower():
                continue

            x1, y1, x2, y2 = map(int, box.xyxy[0])

            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.putText(
                frame,
                f"{label} {conf:.2f}",
                (x1, y1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 255, 0),
                2
            )

        ret, buffer = cv2.imencode(".jpg", frame)

        if not ret:
            continue

        yield (
            b'--frame\r\n'
            b'Content-Type: image/jpeg\r\n\r\n' +
            buffer.tobytes() +
            b'\r\n'
        )

    cap.release()