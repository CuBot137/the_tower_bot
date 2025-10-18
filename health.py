import pyautogui
import random
import time


health_region = (814, 701, 107, 68)

class Health():

    def __init__(self, health_region):
        self.health_region = health_region

    # --- Define a human-like movement function ---
    def human_move(self, x1, y1, x2, y2, duration=1.0):
        """Moves the mouse from (x1, y1) to (x2, y2) in a natural, drifting way."""
        steps = 5
        for i in range(steps):
            t = i / steps
            # small random drift per step
            drift_x = random.uniform(-2, 2)
            drift_y = random.uniform(-2, 2)
            # smooth acceleration & deceleration
            ease = 3 * t**2 - 2 * t**3
            x = x1 + (x2 - x1) * ease + drift_x
            y = y1 + (y2 - y1) * ease + drift_y
            pyautogui.moveTo(x, y)
            time.sleep(duration / steps)

    # --- Main loop ---
    def select_health(self):
        x, y, w, h = health_region
        target_x = random.randint(x, x + w)
        target_y = random.randint(y, y + h)

        # Get current mouse position
        start_x, start_y = pyautogui.position()

        # Move like a human to the target
        self.human_move(start_x, start_y, target_x, target_y, duration=random.uniform(0.6, 1.2))

        # Click at the target
        pyautogui.click(target_x, target_y)

        print(f"Clicked at ({target_x}, {target_y})")
        time.sleep(random.uniform(0.8, 1.5))

