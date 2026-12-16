#!/usr/bin/env python3
"""Synthesise the deck's sound effects (WAV, 22.05 kHz mono)."""
import numpy as np, wave, pathlib
SR = 22050
OUT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "snd"; OUT.mkdir(parents=True, exist_ok=True)
rng = np.random.default_rng(3)
def t(d): return np.arange(int(SR * d)) / SR
def env(n, a=.005, r=None):
    e = np.ones(n); na = max(1, int(a * SR)); e[:na] = np.linspace(0, 1, na)
    if r: nr = min(n, int(r * SR)); e[-nr:] *= np.linspace(1, 0, nr)
    return e
def bell(f, d=1.0, v=.5):
    x = t(d); s = sum(a * np.sin(2*np.pi*f*m*x) * np.exp(-x*k) for m, a, k in [(1, 1, 3), (2, .4, 5), (3, .2, 7), (4.2, .1, 9)])
    return v * s * env(len(x))
def mix(n, parts):
    out = np.zeros(int(SR*n))
    for at, sig in parts:
        i = int(at*SR); j = min(len(out), i+len(sig)); out[i:j] += sig[:j-i]
    return out
def save(name, x):
    x = x / max(1e-9, np.max(np.abs(x))) * .85
    with wave.open(str(OUT / f"{name}.wav"), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype(np.int16).tobytes())
# correct: bright arpeggio
save("correct", mix(1.3, [(0, bell(523.25, .9)), (.09, bell(659.25, .9)), (.18, bell(783.99, .9)), (.27, bell(1046.5, 1.0, .6))]))
# tada fanfare
def brass(f, d):
    x = t(d); s = sum(np.sin(2*np.pi*f*k*x)/k for k in range(1, 8)) * (1 + .1*np.sin(2*np.pi*5*x))
    return s * env(len(x), .02, .25) * .4
save("tada", mix(1.6, [(0, brass(392, .18)), (.2, brass(392, .12)), (.36, brass(523.25, 1.1) + brass(659.25, 1.1) + brass(783.99, 1.1))]))
# applause
n = int(SR*2.2); x = np.zeros(n)
for _ in range(900):
    i = rng.integers(0, n-400); L = rng.integers(120, 380)
    burst = rng.standard_normal(L) * np.exp(-np.arange(L)/(L/5)) * rng.uniform(.3, 1)
    x[i:i+L] += burst
x = np.convolve(x, np.ones(3)/3, 'same') * env(n, .15, .8)
save("applause", x)
# try again: soft descending boing
x = t(.7); f = 420*np.exp(-x*1.4) + 30*np.sin(2*np.pi*9*x)*np.exp(-x*3)
ph = 2*np.pi*np.cumsum(f)/SR; save("tryagain", np.sin(ph) * np.exp(-x*3.5) * env(len(x)))
# pop
x = t(.16); f = 300 + 900*x/.16; save("pop", np.sin(2*np.pi*np.cumsum(f)/SR) * np.exp(-x*30))
# magic sparkle
save("magic", mix(1.4, [(i*.06, bell(1200 + i*140, .6, .35)) for i in range(12)] + [(0, rng.standard_normal(int(SR*1.2)) * np.exp(-t(1.2)*3) * .05)]))
print(sorted(p.name for p in OUT.iterdir()))
