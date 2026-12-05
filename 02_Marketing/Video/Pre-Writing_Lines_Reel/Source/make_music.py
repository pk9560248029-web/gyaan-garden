"""Cheerful 22.5 s background tune (C major pentatonic, 104 bpm), all synthesised: no licensed music.
Usage: python3 make_music.py <work_dir>   -> <work_dir>/music.wav
"""
import sys, wave, pathlib
import numpy as np

out_dir = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else 'reel_build'); out_dir.mkdir(parents=True, exist_ok=True)
sr = 44100; dur = 22.5; beat = 60 / 104
total = int(sr * dur); out = np.zeros(total)

def note(f, start, length, vol, kind='pluck'):
    s = int(start * sr)
    if s >= total:
        return
    t = np.arange(int(length * sr)) / sr
    if kind == 'pluck':
        w = (np.sin(2*np.pi*f*t) + 0.35*np.sin(4*np.pi*f*t) + 0.12*np.sin(6*np.pi*f*t)) * np.exp(-t*5.5)
    elif kind == 'bass':
        w = np.sin(2*np.pi*f*t) * np.exp(-t*2.5)
    else:  # bell
        w = (np.sin(2*np.pi*f*t) + 0.5*np.sin(2*np.pi*2.76*f*t)) * np.exp(-t*3)
    w *= np.minimum(1, t / 0.005)
    e = min(total, s + len(w)); out[s:e] += vol * w[:e - s]

mel = [(523,0),(587,.5),(659,1),(784,1.5),(659,2),(587,2.5),(523,3),(659,3.5),
       (784,4),(880,4.5),(784,5),(659,5.5),(587,6),(659,6.5),(523,7)]
chords = [(130.8,196),(174.6,220),(196,246.9),(130.8,196)]  # C F G C
rng = np.random.default_rng(7)
for b in range(int(20 / (beat*4)) + 1):
    t0 = b * 4 * beat; root, fifth = chords[b % 4]
    note(root, t0, beat*2, 0.35, 'bass'); note(root, t0 + 2*beat, beat*2, 0.3, 'bass')
    for k in range(8):
        note(fifth*2, t0 + k*beat/2 + beat/4, 0.25, 0.07)
    if b >= 1:
        for f, off in (mel[:8] if b % 2 else mel[8:]):
            note(f, t0 + (off if b % 2 else off - 4)*beat, 0.4, 0.16)
    for k in range(8):  # soft shaker
        n = int(0.04*sr); s = int((t0 + k*beat/2)*sr)
        if s + n < total:
            out[s:s+n] += 0.025 * rng.standard_normal(n) * np.exp(-np.arange(n)/sr*90)
for i, f in enumerate([523, 659, 784, 1047]):  # end chime
    note(f, 20.2 + i*0.12, 1.8, 0.12, 'bell')

fade = np.ones(total); fi, fo = int(0.4*sr), int(1.2*sr)
fade[:fi] = np.linspace(0, 1, fi); fade[-fo:] = np.linspace(1, 0, fo)
out *= fade; out /= np.max(np.abs(out)) * 1.25
st = np.stack([out, np.roll(out, int(0.012*sr)) * 0.9], 1)
with wave.open(str(out_dir / 'music.wav'), 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes((st * 32767).astype(np.int16).tobytes())
print(out_dir / 'music.wav')
