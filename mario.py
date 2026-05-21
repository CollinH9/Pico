import machine
import utime

buzzer = machine.PWM(machine.Pin(15))

# Note frequencies (Hz)
E7  = 2637
E6  = 1319
C7  = 2093
G7  = 3136
G6  = 1568
A6  = 1760
B6  = 1976
Bb6 = 1865
A7  = 3520
F7  = 2794
F6  = 1397
D7  = 2349
D6  = 1175
C6  = 1047
REST = 0

# (note, duration) — duration in seconds
mario = [
    (E7, 0.1), (E7, 0.1), (REST, 0.1), (E7, 0.1),
    (REST, 0.1), (C7, 0.1), (E7, 0.1), (REST, 0.1),
    (G7, 0.1), (REST, 0.3), (G6, 0.1), (REST, 0.3),

    (C7, 0.15), (REST, 0.15), (G6, 0.15), (REST, 0.15),
    (E6, 0.15), (REST, 0.15), (A6, 0.1), (REST, 0.1),
    (B6, 0.1), (REST, 0.1), (Bb6, 0.1), (A6, 0.15),

    (G6, 0.1), (E7, 0.1), (G7, 0.1), (A7, 0.1),
    (REST, 0.05), (F7, 0.1), (G7, 0.1), (REST, 0.1),
    (E7, 0.1), (REST, 0.1), (C7, 0.1), (D7, 0.1),
    (B6, 0.1), (REST, 0.2),

    (C7, 0.15), (REST, 0.15), (G6, 0.15), (REST, 0.15),
    (E6, 0.15), (REST, 0.15), (A6, 0.1), (REST, 0.1),
    (B6, 0.1), (REST, 0.1), (Bb6, 0.1), (A6, 0.15),

    (G6, 0.1), (E7, 0.1), (G7, 0.1), (A7, 0.1),
    (REST, 0.05), (F7, 0.1), (G7, 0.1), (REST, 0.1),
    (E7, 0.1), (REST, 0.1), (C7, 0.1), (D7, 0.1),
    (B6, 0.1), (REST, 0.2),
]

def play_song(notes):
    for note, duration in notes:
        if note == REST:
            buzzer.duty_u16(0)
        else:
            buzzer.freq(note)
            buzzer.duty_u16(30000)
        utime.sleep(duration)
    buzzer.duty_u16(0)

try:
    play_song(mario)
except KeyboardInterrupt:
    buzzer.deinit()