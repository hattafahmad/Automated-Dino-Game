import pyautogui
import numpy as np
import time
import mss

print("Starting in 3 seconds... Move to Chrome Dino tab!")
time.sleep(3)

region = {"top": 265, "left": 479, "width": 70, "height": 19}


with mss.mss() as sct:
    while True:
        # Grab frame
        img = np.array(sct.grab(region))[:, :, :3]
        gray = np.mean(img, axis=2)

        # Dynamically find the local background brightness
        bg = np.median(gray)

        # Look for pixels much darker than the local background
        dark_pixels = np.sum(np.abs(gray - bg) > 45)

        # Only jump for small clusters of dark pixels
        if 50 < dark_pixels < 1500:
            pyautogui.press("space")
            time.sleep(0.015)
