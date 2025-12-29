import RPi.GPIO as GPIO
import time

# -----------------------------
# Pin setup
# -----------------------------
TRIG = 23
ECHO = 24

GPIO.setmode(GPIO.BCM)
GPIO.setup(TRIG, GPIO.OUT)
GPIO.setup(ECHO, GPIO.IN)

GPIO.output(TRIG, False)
time.sleep(2)  # Let sensor settle

# -----------------------------
# Function to get distance
# -----------------------------
def get_distance():
    # Send a 10us pulse to TRIG
    GPIO.output(TRIG, True)
    time.sleep(0.00001)
    GPIO.output(TRIG, False)

    timeout = time.time() + 0.05  # 50ms max wait

    # Wait for ECHO to go HIGH
    while GPIO.input(ECHO) == 0:
        if time.time() > timeout:
            print("Timeout: waiting for ECHO HIGH")
            return None
    start = time.time()

    # Wait for ECHO to go LOW
    while GPIO.input(ECHO) == 1:
        if time.time() > timeout:
            print("Timeout: waiting for ECHO LOW")
            return None
    end = time.time()

    # Calculate distance (cm)
    distance = (end - start) * 34300 / 2
    return distance

# -----------------------------
# Main loop
# -----------------------------
try:
    while True:
        dist = get_distance()
        if dist is None:
            print("No echo received")
        else:
            print(f"Distance: {dist:.2f} cm")
        time.sleep(1)

except KeyboardInterrupt:
    print("Cleaning up GPIO...")
    GPIO.cleanup()
