import cv2
import os
import shutil

# Path to your dataset
DATASET_PATH = "/home/anushka/sign-language-translator/frames_dataset"
OUTPUT_PATH = "/home/anushka/sign-language-translator/dataset/dataset_A"

# Create destination directory
os.makedirs(OUTPUT_PATH, exist_ok=True)

# Blurriness threshold (higher value = more strict filtering)
THRESHOLD = 100.0


def is_blurry(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    variance = cv2.Laplacian(gray, cv2.CV_64F).var()
    return variance < THRESHOLD, variance


def clean_dataset():
    for folder in os.listdir(DATASET_PATH):
        class_path = os.path.join(DATASET_PATH, folder)
        if not os.path.isdir(class_path):
            continue

        save_dir = os.path.join(OUTPUT_PATH, folder)
        os.makedirs(save_dir, exist_ok=True)

        for filename in os.listdir(class_path):
            file_path = os.path.join(class_path, filename)
            img = cv2.imread(file_path)

            if img is None:
                print("Could not read:", file_path)
                continue

            blurry, variance = is_blurry(img)

            if not blurry:
                # keep good images
                shutil.copy(file_path, os.path.join(save_dir, filename))
            else:
                print(f"Removed blurry: {filename} (variance: {variance:.2f})")

    print("\n📌 Cleaning complete! Saved clean dataset to:", OUTPUT_PATH)


if __name__ == "__main__":
    clean_dataset()
