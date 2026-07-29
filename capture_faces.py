import cv2
import os
import sys
import time

# -----------------------------
# Get student details from GUI
# -----------------------------
if len(sys.argv) < 5:
    print("Usage: python capture_faces.py <name> <roll> <department> <year>")
    sys.exit()

name = sys.argv[1]
roll = sys.argv[2]
department = sys.argv[3]
year = sys.argv[4]

# -----------------------------
# Create dataset folder
# -----------------------------
dataset_path = "dataset"
person_path = os.path.join(dataset_path, name)

os.makedirs(person_path, exist_ok=True)

# -----------------------------
# Load Haar Cascade
# -----------------------------
face_detector = cv2.CascadeClassifier(
    "haarcascade/haarcascade_frontalface_default.xml"
)

# -----------------------------
# Open Webcam
# -----------------------------
camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("Could not open webcam.")
    sys.exit()

count = 0
capture_delay = 0.2          # 0.2 second between captures
last_capture = time.time()

print("Look at the camera...")
print("Capturing 30 face images...")

while True:

    ret, frame = camera.read()

    if not ret:
        print("Failed to capture image.")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_detector.detectMultiScale(
        gray,
        scaleFactor=1.3,
        minNeighbors=5
    )

    for (x, y, w, h) in faces:

        # Draw rectangle
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0,255,0), 2)

        # Capture only once every second
        if time.time() - last_capture >= capture_delay:

            count += 1

            face = gray[y:y+h, x:x+w]

            filename = os.path.join(person_path, f"{count}.jpg")

            cv2.imwrite(filename, face)

            last_capture = time.time()

            print(f"Captured Image {count}/30")

        cv2.putText(
            frame,
            f"Images : {count}/30",
            (10, 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0,255,0),
            2
        )

    cv2.imshow("Capture Faces", frame)

    key = cv2.waitKey(1)

    # Press ESC to stop
    if key == 27:
        break

    # Stop after 30 images
    if count >= 30:
        break

camera.release()
cv2.destroyAllWindows()

print("\n===================================")
print("Face Capture Completed Successfully")
print("Student :", name)
print("Roll No :", roll)
print("Department :", department)
print("Year :", year)
print("Images Captured :", count)
print("Saved To :", person_path)
print("===================================")