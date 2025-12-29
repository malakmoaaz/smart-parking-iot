# ir_sensor.py
import RPi.GPIO as GPIO
import time

IR_PIN = 17

GPIO.setmode(GPIO.BCM)
GPIO.setup(IR_PIN, GPIO.IN)

try:
    while True:
        if GPIO.input(IR_PIN) == 0:
            print("Parking Slot OCCUPIED")
        else:
            print("Parking Slot EMPTY")
        time.sleep(1)

except KeyboardInterrupt:
    GPIO.cleanup()
