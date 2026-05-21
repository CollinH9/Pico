import machine
import time

led = machine.Pin(15, machine.Pin.OUT)
button = machine.Pin(16, machine.Pin.IN)

while True:
    if button.value() == 0:
        led.value(1)
    else:
        led.value(0)
