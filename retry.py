from PIL import Image
import pyautogui
import numpy as np
import time
import random

# target_colour = (186, 238, 148)
# retry_region = (737,733,16,3)

# img = pyautogui.screenshot("retry.png",region=retry_region)
# pixels = np.array(img)

# # Compute average color across all pixels
# avg_color = tuple(map(int, pixels.mean(axis=(0, 1))))
# print(f"Average colour: {avg_color}")

# # Compare current color to the target
# if avg_color != target_colour:
#     print(f"Game in progress: {avg_color}")
# else:
#     print(f"Retry screen: {avg_color}")


target_colour = (186, 238, 148)
retry_region = (737,733,16,3)
defence_section_region = (815,984,113,34)
# x, y, w, h = defence_section_region

class Retry():
    def __init__(self, region_retry, target_colour):
        self.region_retry = region_retry
        self.target_colour = target_colour
    

    def check_game_state(self):
        # Take screenshot of the region
        time.sleep(5)
        img = pyautogui.screenshot(region=retry_region)
        pixels = np.array(img)

        # Compute average color across all pixels
        avg_color = tuple(map(int, pixels.mean(axis=(0, 1))))

        # Compare current color to the target
        if avg_color != target_colour:
            print(f"Game in progress: {avg_color}")
            return False
        else:
            print(f"Retry screen: {avg_color}")
            return True


    
    def retry_action(self):
        print("Waiting for retry...")
        self.select_retry()
        time.sleep(5)
        print("About to select defence...")
        self.select_defence_section()
        print("Selected defence...")
        time.sleep(5)

    def select_defence_section(self):
        x, y, w, h = defence_section_region
        pyautogui.click(x+(w/2), y+(h/2))

    def select_retry(self):
        # retry_region = (737,733,16,3)
        x,y,w,h= retry_region
        pyautogui.click(x+(w/2), y+(h/2))
