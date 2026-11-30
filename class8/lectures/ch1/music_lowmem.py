"""Same Cognoo music bed as music.py (C - Am - F - G, 2.6 s per chord; sine pad + arpeggio plucks; 21 dB under the
speech; ducked 6 dB under speech with 150 ms attack / 400 ms release; 1 s fade in, 2 s fade out), written in float32 and
in place so a 20-minute lecture fits in memory (music.py is killed for out of memory past about 15 minutes)."""
import numpy as np, wave, sys
SR = 48000
def hz(n): return 440 * 2 ** ((n - 69) / 12)
CHORDS = [(48, 52, 55), (45, 48, 52), (41, 45, 48), (43, 47, 50)]
CH, NOTE = 2.6, 0.325
ARP = [1, 2, 1, 0, 2, 1, 0, 1]
f32 = np.float32

with wave.open(sys.argv[1]) as w:
    raw = np.frombuffer(w.readframes(w.getnframes()), np.int16); nc = w.getnchannels(); assert w.getframerate() == SR
voice = (raw.reshape(-1, nc).mean(1) / 32768.).astype(f32); del raw
n = len(voice); T = n / SR
L = np.zeros(n, f32); R = np.zeros(n, f32)
for k in range(int(np.ceil(T / CH)) + 1):                      # pad
    a = k * CH - 0.3; b = a + CH + 0.6
    i0, i1 = max(0, int(a * SR)), min(n, int(b * SR))
    if i0 >= i1: continue
    tt = (np.arange(i0, i1, dtype=np.float64) / SR - a)
    env = np.minimum(1, np.minimum(tt / 0.6, (b - a - tt) / 0.6))
    r, th, fi = CHORDS[k % 4]
    sig = 0.5 * np.sin(2 * np.pi * hz(r) * tt)
    for m in (r + 12, th + 12, fi + 12): sig += 0.33 * np.sin(2 * np.pi * hz(m) * tt + m)
    sig = (sig * env * 0.06).astype(f32); L[i0:i1] += sig; R[i0:i1] += sig
for j in range(int(T / NOTE) + 1):                             # arpeggio plucks
    st = j * NOTE + 0.025; k = int(st // CH); m = CHORDS[k % 4][ARP[j % 8]] + 24
    i0 = int(st * SR); i1 = min(n, i0 + int(0.9 * SR))
    if i0 >= n: break
    tt = np.arange(i0, i1, dtype=np.float64) / SR - st
    env = (1 - np.exp(-tt / 0.006)) * np.exp(-tt / 0.28)
    sig = ((np.sin(2 * np.pi * hz(m) * tt) + 0.15 * np.sin(4 * np.pi * hz(m) * tt)) * env * 0.05).astype(f32)
    pan = 0.62 if j % 2 == 0 else 0.38
    L[i0:i1] += sig * f32(pan * 1.6); R[i0:i1] += sig * f32((1 - pan) * 1.6)
hop = 480                                                      # ducking from the voice envelope
nb = n // hop
e = np.sqrt((voice[:nb * hop].astype(np.float64) ** 2).reshape(nb, hop).mean(1))
sp = (20 * np.log10(e + 1e-9) > -40).astype(float)
g = np.zeros_like(sp); cur = 0
for i, v in enumerate(sp):
    c = 0.067 if v > cur else 0.025; cur += (v - cur) * c; g[i] = cur
for i0 in range(0, n, SR * 30):                                # gain, fades, applied in 30 s blocks
    i1 = min(n, i0 + SR * 30); idx = np.arange(i0, i1)
    gain = (10 ** (-6 * np.interp(idx / hop, np.arange(len(g)), g) / 20)).astype(f32)
    tt = idx / SR; fade = np.minimum(1, tt / 1.0) * np.minimum(1, (T - tt) / 2.0)
    L[i0:i1] *= gain * fade.astype(f32); R[i0:i1] *= gain * fade.astype(f32)
loud = voice ** 2 > 1e-4
vr = float(np.sqrt(np.mean(voice[loud].astype(np.float64) ** 2))); del loud
mr = float(np.sqrt((np.mean(L.astype(np.float64) ** 2) + np.mean(R.astype(np.float64) ** 2)) / 2))
s = f32(vr * 10 ** (-21 / 20) / mr)
L *= s; R *= s; L += voice; R += voice
pk = max(float(np.abs(L).max()), float(np.abs(R).max())); sc = f32(1 / max(1, pk / 0.95))
out = np.empty(2 * n, np.int16); out[0::2] = (L * sc * 32767).astype(np.int16); out[1::2] = (R * sc * 32767).astype(np.int16)
with wave.open(sys.argv[2], 'w') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(out.tobytes())
print('ok', round(T, 1))
