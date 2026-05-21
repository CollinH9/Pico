import machine
import utime

potentiometer = machine.ADC(machine.Pin(28))

while True:
    value = potentiometer.read_u16()
    voltage = value / 65535.0  * 3.3
    print("ADC value:", value, "Voltage:", voltage, "V")
    utime.sleep_ms(100)