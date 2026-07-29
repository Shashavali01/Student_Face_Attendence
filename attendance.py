import cv2
import os
import pickle
import pandas as pd
from datetime import datetime

# Load face detector
face_detector = cv2.CascadeClassifier(
    "haarcascade/haarcascade_frontalface_default.xml"
)

# Load trained model
recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read("trainer/trainer.yml")

# Load labels
with open("trainer/labels.pickle", "rb") as f:
    labels = pickle.load(f)

attendance_file = "attendance/attendance.csv"
os.makedirs("attendance", exist_ok=True)

camera = cv2.VideoCapture(0)

print("Press ESC to exit.")

while True:
    ret, frame = camera.read()

    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_detector.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:

        face = gray[y:y+h, x:x+w]

        label, confidence = recognizer.predict(face)

        if confidence < 70:
            name = labels[label]

            now = datetime.now()
            date = now.strftime("%d-%m-%Y")
            time = now.strftime("%H:%M:%S")

            # Create attendance record
            if os.path.exists(attendance_file) and os.path.getsize(attendance_file) > 0:
                df = pd.read_csv(attendance_file)
            else:
                df = pd.DataFrame(columns=["Name", "Date", "Time"])

            # Prevent duplicate attendance for the same day
            already_marked = (
                (df["Name"] == name) &
                (df["Date"] == date)
            ).any()

            if not already_marked:
                df.loc[len(df)] = [name, date, time]
                df.to_csv(attendance_file, index=False)
                print(f"Attendance Marked for {name}")

            text = f"{name}"

        else:
            text = "Unknown"

        cv2.rectangle(frame, (x, y), (x+w, y+h), (0,255,0), 2)
        cv2.putText(frame, text, (x, y-10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8, (0,255,0), 2)

    cv2.imshow("Face Attendance", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

camera.release()
cv2.destroyAllWindows()