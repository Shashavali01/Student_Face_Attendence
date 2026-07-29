import cv2

# Open webcam
camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("Error: Could not open webcam.")
    exit()

while True:
    ret, frame = camera.read()

    if not ret:
        print("Error: Could not read frame.")
        break

    cv2.imshow("Face Attendance System", frame)

    # Press ESC to exit
    if cv2.waitKey(1) & 0xFF == 27:
        break

camera.release()
cv2.destroyAllWindows()