import machine
import time
import math

adc = machine.ADC(26)
while True:
    value = adc.read_u16()
    voltage = value * 3.3 / 65535.0
    Rt = 10 * voltage / (3.3 - voltage)
    tempK = (1 / (1 / (273.15+25) + (math.log(Rt / 10)) / 3950))
    tempC = int(tempK - 273.15)
    tempF = int((tempC * 9/5) + 32)
    print("ADC value:", value, "Voltage: %0.2f"%voltage, "Rt:", Rt, "TempK:", tempK, "TempC:", tempC, "TempF:", tempF)
    time.sleep(1)

