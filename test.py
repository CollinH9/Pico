import machine
import time
adc = machine.ADC(26)
while True:
    print(adc.read_u16())
    time.sleep(0.1)