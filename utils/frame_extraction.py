import cv2
import os

# Path to video dataset
VIDEO_DATASET_PATH = "/home/anushka/sign-language-translator/Raw Dataset/ISL_CSLRT_Corpus/ISL_CSLRT_Corpus/Videos_Sentence_Level"
OUTPUT_PATH = "/home/anushka/sign-language-translator/frames_dataset"

os.makedirs(OUTPUT_PATH, exist_ok=True)

# Loop through class folders
for class_name in os.listdir(VIDEO_DATASET_PATH):
    class_path = os.path.join(VIDEO_DATASET_PATH, class_name)

    if os.path.isdir(class_path):
        output_class_dir = os.path.join(OUTPUT_PATH, class_name)
        os.makedirs(output_class_dir, exist_ok=True)

        # Loop through videos
        for file in os.listdir(class_path):
            if file.endswith((".mp4", ".avi", ".mov")):
                video_path = os.path.join(class_path, file)
                cap = cv2.VideoCapture(video_path)

                frame_idx = 0
                while cap.isOpened():
                    success, frame = cap.read()
                    if not success:
                        break

                    # Save every 5th frame (adjust to reduce dataset size)
                    if frame_idx % 5 == 0:
                        frame_filename = f"{os.path.splitext(file)[0]}_frame_{frame_idx}.jpg"
                        frame_path = os.path.join(output_class_dir, frame_filename)
                        cv2.imwrite(frame_path, frame)

                    frame_idx += 1

                cap.release()
print("Frame extraction complete!")
