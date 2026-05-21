import machine
import utime

red = machine.PWM(machine.Pin(13))
red.freq(1000)
blue = machine.PWM(machine.Pin(15))
blue.freq(1000)
green = machine.PWM(machine.Pin(14))
green.freq(1000)

def color_to_duty(rgb_value):
    rgb_value = int(interval_mapping(rgb_value, 0, 255, 0, 65535))
    return rgb_value

def interval_mapping(x, in_min, in_max, out_min, out_max):
    return (x - in_min) * (out_max - out_min) / (in_max - in_min) + out_min

def color_set(red_value, blue_value, green_value):
    red.duty_u16(color_to_duty(red_value))
    blue.duty_u16(color_to_duty(blue_value))
    green.duty_u16(color_to_duty(green_value))

color_set(255, 0, 0)  # Red
utime.sleep(1)
color_set(0, 255, 0)  # Green
utime.sleep(1)
color_set(0, 0, 255)  # Blue
utime.sleep(1)
color_set(255, 255, 255)  # White
utime.sleep(1)
color_set(255, 0, 255)  # Magenta
utime.sleep(1)
color_set(255, 255, 0)  # Yellow
utime.sleep(1)
color_set(0, 255, 255)  # Cyan
utime.sleep(1)
color_set(255, 128, 0)  # Orange
utime.sleep(1)
color_set(128, 0, 128)  # Purple
utime.sleep(1)
color_set(0, 0, 0)  # Off

