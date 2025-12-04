import os

DATASET_PATH = "/home/anushka/sign-language-translator/dataset/Dataset_C"

def remove_zone_files():
    deleted = 0
    for root, dirs, files in os.walk(DATASET_PATH):
        for file in files:
            if "Zone.Identifier" in file or file.endswith(".Identifier"):
                file_path = os.path.join(root, file)
                os.remove(file_path)
                deleted += 1
                print("Deleted:", file_path)
    print(f"\n Cleanup done! Removed {deleted} Zone.Identifier files")

if __name__ == "__main__":
    remove_zone_files()
