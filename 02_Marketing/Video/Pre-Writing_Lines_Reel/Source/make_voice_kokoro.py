import sys, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro("/tmp/gg/kokoro/kokoro-v1.0.onnx", "/tmp/gg/kokoro/voices-v1.0.bin")
print([v for v in k.get_voices() if v.startswith('h')])
L = open("/tmp/gg/vid/lines.txt").read().strip().split("\n")
for v in sys.argv[1:]:
    for i, t in enumerate(L):
        a, sr = k.create(t, voice=v, speed=1.0, lang="hi")
        sf.write(f"{v}-{i}.wav", a, sr); print(v, i, round(len(a)/sr, 2))
