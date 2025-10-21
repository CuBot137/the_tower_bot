import random
import time
from retry import Retry
from health import Health

target_colour = (36, 120, 57)
retry_region = (887, 641, 108, 8)
defence_region = (857, 983, 167, 36)
health_region = (814, 701, 107, 68)

retry = Retry(retry_region, target_colour)
health = Health(health_region)

while True:
    val = retry.check_game_state()
    print(f"Retry = {val}")
    if val is True:
        retry.retry_action()
    # time.sleep(random.randint(5,15))
    health.select_health()
