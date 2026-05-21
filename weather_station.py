from machine import I2C, Pin, ADC
from machine_i2c_lcd import I2cLcd
import neopixel
import utime
import math

# Setup
i2c = I2C(0, sda=Pin(0), scl=Pin(1))
lcd = I2cLcd(i2c, 39, 2, 16)
np = neopixel.NeoPixel(Pin(2), 8)
adc_temp = ADC(28)
adc_light = ADC(26)

def read_temp():
    reading = adc_temp.read_u16()
    voltage = reading * 3.3 / 65535
    resistance = (3.3 - voltage) / voltage * 10000
    temp_k = 1 / (math.log(resistance / 10000) / 3950 + 1 / 298.15)
    return temp_k - 273.15

def map_value(value, in_min, in_max, out_min, out_max):
    value = max(in_min, min(in_max, value))
    return int((value - in_min) * (out_max - out_min) / (in_max - in_min) + out_min)

def temp_to_color(temp):
    cold, warm = 15, 30
    if temp <= cold:
        return (0, 0, 255)
    elif temp >= warm:
        return (255, 0, 0)
    else:
        ratio = (temp - cold) / (warm - cold)
        r = int(255 * ratio)
        b = int(255 * (1 - ratio))
        g = int(80 * (1 - abs(ratio - 0.5) * 2))
        return (r, g, b)

def get_brightness(color, light):
    brightness = map_value(light, 10000, 50000, 20, 255)
    r, g, b = color
    scale = brightness / 255
    return (int(r * scale), int(g * scale), int(b * scale))

try:
    while True:
        temp = read_temp()
        light = adc_light.read_u16()
        color = temp_to_color(temp)
        color = get_brightness(color, light)

        for i in range(8):
            np[i] = color
        np.write()

        try:
            lcd.clear()
            utime.sleep(0.05)  # give LCD time to clear
            lcd.putstr("Temp: {:.1f}C".format(temp))
            lcd.move_to(0, 1)
            light_pct = map_value(light, 10000, 50000, 0, 100)
            lcd.putstr("Light: {}%".format(light_pct))
        except OSError:
            pass  # skip LCD update if it glitches, try again next loop

        utime.sleep(0.5)

except KeyboardInterrupt:
    lcd.clear()
    lcd.putstr("Goodbye!")
    for i in range(8):
        np[i] = (0, 0, 0)
    np.write()