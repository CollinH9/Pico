from machine import ADC
adc = ADC(26)
print(adc.read_u16())