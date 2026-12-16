#!/usr/bin/env python3
"""Animal and nature sounds for the farm deck (WAV, 22.05 kHz mono), plus the
shared effects (applause, correct, tada, tryagain, pop, magic) copied from ../kids-food."""
import numpy as np, wave, pathlib, shutil
SR = 22050
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "snd"; OUT.mkdir(parents=True, exist_ok=True)
for n in ["applause", "correct", "tada", "tryagain", "pop", "magic"]:
    shutil.copy(ROOT.parent / "kids-food/assets/snd" / f"{n}.wav", OUT / f"{n}.wav")
rng = np.random.default_rng(7)

def t(d): return np.arange(int(SR * d)) / SR
def env(n, a=.01, r=.1):
    e = np.ones(n); na = max(1, int(a * SR)); nr = max(1, min(n - na, int(r * SR)))
    e[:na] = np.linspace(0, 1, na); e[-nr:] *= np.linspace(1, 0, nr); return e
def biquad_bp(x, f, q):
    w = 2 * np.pi * f / SR; al = np.sin(w) / (2 * q)
    b0, b2, a0, a1, a2 = al, -al, 1 + al, -2 * np.cos(w), 1 - al
    y = np.zeros_like(x); x1 = x2 = y1 = y2 = 0.0
    for i, v in enumerate(x):
        o = (b0 * v + b2 * x2 - a1 * y1 - a2 * y2) / a0
        x2, x1, y2, y1 = x1, v, y1, o; y[i] = o
    return y
def voice(f0, harm=30):
    ph = 2 * np.pi * np.cumsum(f0) / SR
    return sum(np.sin(k * ph) / k ** 1.1 for k in range(1, harm))
def formants(src, fs):
    return sum(g * biquad_bp(src, f, q) for f, q, g in fs)
def save(name, x):
    x = x / max(1e-9, np.max(np.abs(x))) * .85
    with wave.open(str(OUT / f"{name}.wav"), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())

# cow: long low "mooo" with a rising then falling pitch
x = t(1.7); f0 = 92 + 30 * np.sin(np.pi * np.clip(x / 1.5, 0, 1)) ** 1.5 - 10 * x + 1.5 * np.sin(2 * np.pi * 5 * x)
src = voice(f0, 25)
moo = formants(src, [(320, 4, 1.0), (750, 5, .45), (2400, 6, .08)])
open_ = np.clip(x / .25, 0, 1)
save("moo", (moo * (.35 + .65 * open_) + .02 * rng.standard_normal(len(x))) * env(len(x), .12, .45))

# sheep: bleating "baa-aa" with strong vibrato
x = t(1.1); f0 = 330 - 40 * x + 28 * np.sin(2 * np.pi * 7.5 * x)
src = voice(f0, 18) * (1 + .5 * np.sin(2 * np.pi * 7.5 * x))
baa = formants(src, [(850, 5, 1.0), (1350, 6, .6), (2700, 7, .2)])
save("baa", baa * env(len(x), .04, .35))

# hen: "bok bok bok ba-gawk"
def bok(d, f, g=1.0):
    x = t(d); f0 = f * (1 + .25 * np.exp(-x * 30))
    s = formants(voice(f0, 14), [(1000, 4, 1), (1900, 5, .5)]) + .25 * rng.standard_normal(len(x))
    return g * s * np.exp(-x * (9 / d)) * env(len(x), .004, .02)
parts = [(0, bok(.09, 430)), (.22, bok(.09, 450)), (.42, bok(.08, 420)), (.62, bok(.1, 460))]
x = t(.42); f0 = 420 + 520 * np.clip((x - .08) / .12, 0, 1) - 180 * np.clip((x - .25) / .17, 0, 1)
gawk = formants(voice(f0, 12), [(1100, 4, 1), (2100, 5, .5)]) * env(len(x), .01, .12)
parts.append((.78, gawk))
out = np.zeros(int(SR * 1.3))
for at, sig in parts:
    i = int(at * SR); out[i:i + len(sig)] += sig[:len(out) - i]
save("cluck", out)

# birds: a little garden of chirps and trills (nature ambience)
out = np.zeros(int(SR * 2.4))
for k in range(14):
    d = rng.uniform(.05, .11); x = t(d); f = rng.uniform(2600, 3600); sweep = rng.uniform(800, 1800) * (1 if k % 3 else -1)
    s = np.sin(2 * np.pi * np.cumsum(f + sweep * x / d) / SR) * np.sin(np.pi * x / d) ** 2
    at = rng.uniform(0, 2.2); i = int(at * SR); out[i:i + len(s)] += s[:len(out) - i] * rng.uniform(.4, 1)
x = t(.5); tr = np.sin(2 * np.pi * np.cumsum(3200 + 400 * np.sin(2 * np.pi * 22 * x)) / SR) * (np.sin(2 * np.pi * 11 * x) > 0) * env(len(x), .02, .1)
i = int(1.1 * SR); out[i:i + len(tr)] += .7 * tr
save("birds", out * env(len(out), .1, .4) + .003 * rng.standard_normal(len(out)))
print(sorted(p.name for p in OUT.iterdir()))
