from picamzero import Camera
from time import sleep
import os


HOME_DIR = os.environ['HOME']


# --- Initialization ---
# Create the save directory if it doesn't exist


cam = Camera()
cam.start_preview()

def get_next_filename(save_dir):
    i = 1
    while True:
        filename = os.path.join(save_dir, f"{i}.jpg")
        if not os.path.exists(filename):
            return filename
        i += 1

def capture_image(save_dir):
          # Wait for user to press Enter
    input("Press Enter to capture an image...")
    # Find the next available filename
    capture_path = get_next_filename(save_dir)
    # Take a picture and save it
    cam.take_photo(capture_path)
    print(f"Image saved to {capture_path}")




if __name__ == "__main__":
    while True:
        let = input("input what is this pc, press Q to quit: ")
        if let == "Q":
            print("Quitting...")
            break
        
        SAVE_DIR = ""
        if let == "1":
            SAVE_DIR = os.path.join(HOME_DIR, 'dataset', 'plastic')
        elif let == "2":
            SAVE_DIR = os.path.join(HOME_DIR, 'dataset', 'paper')
        elif let == '3':
            SAVE_DIR = os.path.join(HOME_DIR, 'dataset', 'metal')
        elif let == "4":
            SAVE_DIR = os.path.join(HOME_DIR, 'dataset', 'generic')
        
        if SAVE_DIR:
            os.makedirs(SAVE_DIR, exist_ok=True)
            capture_image(SAVE_DIR)