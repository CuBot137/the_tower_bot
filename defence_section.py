import pyautogui
import random
import time

defence_section_region = (857,983,167,36)
x, y, w, h = defence_section_region

pyautogui.click(x+(w/2), y+(h/2))
