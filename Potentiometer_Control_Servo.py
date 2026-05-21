import machine
import utime

adc = machine.ADC(machine.Pin(28))
servoPin = machine.PWM(machine.Pin(16))
servoPin.freq(50)

def servo(angle):
    if angle > 180:
        angle = 180
    if angle < 0:
        angle = 0

    max_duty = 9000
    min_duty = 1000

    new_duty = min_duty + (angle / 180.0) * (max_duty - min_duty)

    servoPin.duty_u16(int(new_duty))

while True:
    value = adc.read_u16()
    print("ADC value:", value)
    degree = value * 180.0 / 65535.0
    servo(degree)
    utime.sleep_ms(3)