import machine
import utime

NOTE_C6 = 1047
NOTE_D6 = 1177
NOTE_E6 = 1319
NOTE_F6 = 1397
NOTE_G6 = 1568
NOTE_A6 = 1760
NOTE_B6 = 1976
NOTE_C7 = 2093

note_list = [NOTE_C6, NOTE_D6, NOTE_E6, NOTE_F6, NOTE_G6, NOTE_A6, NOTE_B6, NOTE_C7]
buzzer = machine.PWM(machine.Pin(15))

def tone(pin, frequency, duration):
    pin.freq(frequency)
    pin.duty_u16(30000)
    utime.sleep(duration)
    pin.duty_u16(0)
    utime.sleep(0.05)  # short gap so notes sound distinct

for note in note_list:
    tone(buzzer, note, 0.5)

