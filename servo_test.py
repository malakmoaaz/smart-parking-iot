import RPi.GPIO as GPIO
import time

GPIO.setmode(GPIO.BCM)
GPIO.setup(18, GPIO.OUT)

servo = GPIO.PWM(18,50)
servo.start(0)

servo.ChangeDutyCycle(7)  # open
time.sleep(2)
servo.ChangeDutyCycle(2)  # close
time.sleep(2)
servo.stop()
