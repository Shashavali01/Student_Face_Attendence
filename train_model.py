import os
import cv2
import numpy as np
import pickle

# Create LBPH Face Recognizer
recognizer = cv2.face.LBPHFaceRecognizer_create()

dataset_path = "dataset"

faces = []
labels = []

label_ids = {}
current_id = 0

# Read dataset
for person_name in os.listdir(dataset_path):

    person_path = os.path.join(dataset_path, person_name)

    if not os.path.isdir(person_path):
        continue

    label_ids[current_id] = person_name

    for image_name in os.listdir(person_path):

        image_path = os.path.join(person_path, image_name)

        image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)

        if image is None:
            continue

        faces.append(image)
        labels.append(current_id)

    current_id += 1

# Convert labels to numpy array
labels = np.array(labels)

# Train model
recognizer.train(faces, labels)

# Save trained model
os.makedirs("trainer", exist_ok=True)
recognizer.save("trainer/trainer.yml")

# Save label mapping
with open("trainer/labels.pickle", "wb") as f:
    pickle.dump(label_ids, f)

print("\nTraining Completed Successfully!")
print(f"Total Persons: {len(label_ids)}")
print(f"Total Images: {len(faces)}")