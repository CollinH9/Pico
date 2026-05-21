import machine
import utime

adc_light = machine.ADC(26)
adc_knob = machine.ADC(27)
buzzer = machine.PWM(machine.Pin(15))

MIN_VAL = 14000
MAX_VAL = 46000
MIN_FREQ = 150
MAX_FREQ = 2000
SMOOTHING = 0.85

def map_value(value, in_min, in_max, out_min, out_max):
    value = max(in_min, min(in_max, value))
    return int((value - in_min) * (out_max - out_min) / (in_max - in_min) + out_min)

prev_freq = 0

try:
    while True:
        light = adc_light.read_u16()
        knob = adc_knob.read_u16()

        # Knob controls volume: turn it down to 0, up to 30000
        volume = map_value(knob, 0, 65535, 0, 30000)
        buzzer.duty_u16(volume)

        target = map_value(light, MIN_VAL, MAX_VAL, MIN_FREQ, MAX_FREQ)
        freq = int(prev_freq * SMOOTHING + target * (1 - SMOOTHING))
        freq = max(100, freq)
        buzzer.freq(freq)
        prev_freq = freq

        utime.sleep(0.01)

except KeyboardInterrupt:
    buzzer.deinit()