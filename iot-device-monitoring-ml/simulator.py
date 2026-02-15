import random
import time

while True:
    temperature = random.randint(20, 100)
    vibration = random.randint(0, 10)

    print("Temperature:", temperature, " Vibration:", vibration)

    time.sleep(2)
