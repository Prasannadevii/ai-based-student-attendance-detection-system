from ultralytics import YOLO
import cv2

# Load model
model = YOLO("yolo26m.pt")

# Open video
cap = cv2.VideoCapture("classroom.mp4")

fps = int(cap.get(cv2.CAP_PROP_FPS))
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter("output_students.mp4", fourcc, fps, (width, height))

while True:

    ret, frame = cap.read()
    if not ret:
        break

    results = model(frame, conf=0.5)

    boxes = results[0].boxes
    detected = []

    if boxes is not None:

        for box in boxes:

            cls = int(box.cls[0])
            label = model.names[cls]

            # keep only person
            if label != "person":
                continue

            x1,y1,x2,y2 = map(int, box.xyxy[0])

            area = (x2-x1)*(y2-y1)

            # ignore very small detections
            if area < 4000:
                continue

            # duplicate removal
            duplicate = False

            for (px1,py1,px2,py2) in detected:

                if abs(x1-px1) < 60 and abs(y1-py1) < 60:
                    duplicate = True
                    break

            if not duplicate:
                detected.append((x1,y1,x2,y2))

    # -------------------------
    # Remove teacher (largest person)
    # -------------------------
    if len(detected) > 1:

        largest_area = 0
        teacher_index = -1

        for i,(x1,y1,x2,y2) in enumerate(detected):

            area = (x2-x1)*(y2-y1)

            if area > largest_area:
                largest_area = area
                teacher_index = i

        detected.pop(teacher_index)

    # -------------------------
    # Draw student boxes
    # -------------------------
    for i,(x1,y1,x2,y2) in enumerate(detected, start=1):

        cv2.rectangle(frame,(x1,y1),(x2,y2),(0,255,0),2)

        cv2.putText(frame,
                    f"Student {i}",
                    (x1,y1-10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0,255,0),
                    2)

    count = len(detected)

    cv2.putText(frame,
                f"Total Students: {count}",
                (20,50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0,0,255),
                3)

    cv2.imshow("Student Attendance", frame)

    out.write(frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
out.release()
cv2.destroyAllWindows()