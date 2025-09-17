from picamzero import Camera
from time import sleep
import os


HOME_DIR = os.environ['HOME']
SAVE_DIR = os.path(f'{HOME_DIR}/dataset/')

# --- Initialization ---
# Create the save directory if it doesn't exist
os.makedirs(SAVE_DIR, exist_ok=True)

cam = Camera()
cam.start_preview()

def get_next_filename(save_dir=SAVE_DIR):
    """
    Checks for the next available integer filename (e.g., 1.jpg, 2.jpg).
    Returns the full path for the new file.
    """
    i = 1
    while True:
        filename = os.path.join(SAVE_DIR, f"{i}.jpg")
        if not os.path.exists(filename):
            return filename
        i += 1

def capture_image(save_dir=SAVE_DIR):
          # Wait for user to press Enter
    input("Press Enter to capture an image...")
        # Find the next available filename
    capture_path = get_next_filename()
        # Take a picture and save it
    cam.capture(capture_path)
    print(f"Image saved to {capture_path}")




if __name__ == "__main__":
    while True:
        let = input("input what is this pc, press Q to quit: ")
        if let == "Q":
            print("Quitting...")
            break
        elif let == "1":
            SAVE_DIR = os.path(f'{HOME_DIR}/dataset/plastic/')
        elif let == "2": 
            SAVE_DIR = os.path(f'{HOME_DIR}/dataset/papes/')
        elif let == "3":
            SAVE_DIR = os.path(f'{HOME_DIR}/dataset/generic/')
    capture_image(SAVE_DIR)