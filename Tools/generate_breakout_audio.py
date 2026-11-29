"""Generate original mono PCM audio used by the breakout lessons."""
import math
import struct
import wave
from pathlib import Path

RATE = 44100
TARGET = Path(__file__).resolve().parents[1] / 'SourceAssets' / 'Audio'

def write(name, samples):
    TARGET.mkdir(parents=True, exist_ok=True)
    with wave.open(str(TARGET / name), 'wb') as output:
        output.setparams((1, 2, RATE, 0, 'NONE', 'not compressed'))
        output.writeframes(b''.join(struct.pack('<h', int(max(-1, min(1, x)) * 32767)) for x in samples))

def generate():
    write('Breakout_SE_Knock.wav', (.45 * math.sin(2 * math.pi * (1050*t - 1700*t*t)) * math.exp(-45*t) * min(1, t/.001) for t in (i/RATE for i in range(5733))))
    notes = [60, 64, 67, 72, 57, 60, 64, 69, 53, 57, 60, 65, 55, 59, 62, 67]
    samples = []
    for i in range(RATE * 8):
        t = i / RATE
        phase = t % .25
        frequency = 440 * 2 ** ((notes[int(t/.25) % len(notes)] - 69) / 12)
        envelope = min(1, phase/.008) * max(0, 1-phase/.25) ** 2
        melody = (math.sin(2*math.pi*frequency*phase) + .2*math.sin(4*math.pi*frequency*phase)) * .16 * envelope
        bass_phase = t % 1
        bass_hz = 440 * 2 ** (([36, 33, 29, 31][int(t) % 4] - 69) / 12)
        bass = math.sin(2*math.pi*bass_hz*bass_phase) * .10 * min(1, bass_phase/.01) * (1-bass_phase) ** 2
        samples.append(melody + bass)
    write('Breakout_BGM.wav', samples)

if __name__ == '__main__':
    generate()
