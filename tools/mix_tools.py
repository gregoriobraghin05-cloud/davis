"""Mixer per gli effetti sonori di SIFT.
Uso:
    from mix_tools import mix, VOICE
    mix([(0.4,'a.wav',-6), (3.0,'b.wav',-3,{'fade_out':0.2,'reverb':0.15})], total=36, out='sfx3.wav')
Evento = (t_secondi, percorso_wav, gain_db[, opzioni]).
Opzioni: trim=(a,b) secondi del file, head=False per NON tagliare il silenzio iniziale,
fade_in, fade_out (s), reverb (0..1, mix umido), pan (-1..1), duck=False per ignorare il ducking voce.
Per default: silenzio iniziale e di coda tagliati (soglia -48 dB sotto il picco), quindi t e' l'attacco reale del suono.
"""
import numpy as np
from scipy.io import wavfile
from scipy.signal import resample_poly, fftconvolve

SR = 48000
VOICE = [(6.3, 11.5), (15.8, 22.6), (31.3, 33.0)]   # finestre voce di Davis

def _load(path):
    sr, x = wavfile.read(path)
    if x.dtype == np.int16: x = x / 32768.0
    elif x.dtype == np.int32: x = x / 2147483648.0
    elif x.dtype == np.uint8: x = (x - 128) / 128.0
    x = x.astype(np.float64)
    if x.ndim == 1: x = np.stack([x, x], 1)
    if sr != SR:
        from math import gcd
        g = gcd(sr, SR); x = resample_poly(x, SR // g, sr // g, axis=0)
    return x

def _trim_silence(x, thr_db=-48.0, head=True):
    m = np.abs(x).max(axis=1)
    w = int(SR * 0.005)
    e = np.convolve(m, np.ones(w) / w, 'same')
    thr = e.max() * 10 ** (thr_db / 20)
    idx = np.where(e > thr)[0]
    if len(idx) == 0: return x
    a = max(0, idx[0] - int(SR * 0.003)) if head else 0
    b = min(len(x), idx[-1] + int(SR * 0.02))
    return x[a:b]

def _reverb(x, wet, rt=0.45):
    n = int(SR * rt)
    rng = np.random.default_rng(7)
    ir = rng.standard_normal((n, 2)) * np.exp(-np.linspace(0, 7, n))[:, None]
    ir[:int(SR * 0.012)] *= np.linspace(0, 1, int(SR * 0.012))[:, None]
    ir /= np.abs(ir).sum() ** 0.5 * 4
    y = np.stack([fftconvolve(x[:, c], ir[:, c]) for c in range(2)], 1)
    out = np.zeros_like(y); out[:len(x)] += x * (1 - wet * 0.5)
    return out + y * wet

def _limiter(y, ceiling_db=-1.0, release=0.08):
    ceil = 10 ** (ceiling_db / 20)
    pk = np.abs(y).max(axis=1)
    la = int(SR * 0.004)
    if la > 1:
        from scipy.ndimage import maximum_filter1d
        pk = maximum_filter1d(pk, size=la, origin=-(la//2))
    gain = np.minimum(1.0, ceil / (pk + 1e-12))
    out = np.empty_like(gain); g = 1.0; rel = np.exp(-1 / (SR * release))
    for i in range(len(gain)):          # attacco immediato, rilascio morbido
        g = gain[i] if gain[i] < g else gain[i] + (g - gain[i]) * rel
        out[i] = g
    return y * out[:, None]

def mix(events, total=36.0, out='sfx3.wav', voice=VOICE, duck_db=-12.0, ramp=0.12, reverb_default=0.0, master_db=0.0):
    N = int(total * SR)
    bus = np.zeros((N, 2))
    duck = np.ones(N)
    for a, b in voice:                  # inviluppo di ducking con rampe morbide
        ia, ib, r = int(a * SR), min(int(b * SR), N), int(ramp * SR)
        if ia >= N: continue
        env = np.ones(N)
        lo = 10 ** (duck_db / 20)
        env[max(0, ia - r):ia] = np.linspace(1, lo, ia - max(0, ia - r))
        env[ia:ib] = lo
        tail = env[ib:ib + r]
        if len(tail): env[ib:ib + r] = np.linspace(lo, 1, len(tail))
        duck = np.minimum(duck, env)
    for ev in events:
        t, path, gdb = ev[0], ev[1], ev[2]
        o = ev[3] if len(ev) > 3 else {}
        x = _load(path)
        if 'trim' in o:
            x = x[int(o['trim'][0] * SR):int(o['trim'][1] * SR)]
        x = _trim_silence(x, head=o.get('head', True))
        fi, fo = o.get('fade_in', 0.002), o.get('fade_out', 0.01)
        nfi, nfo = min(len(x), int(fi * SR)), min(len(x), int(fo * SR))
        if nfi: x[:nfi] *= np.linspace(0, 1, nfi)[:, None]
        if nfo: x[-nfo:] *= np.linspace(1, 0, nfo)[:, None]
        wet = o.get('reverb', reverb_default)
        if wet > 0: x = _reverb(x, wet)
        pan = o.get('pan', 0.0)
        if pan: x = x * np.array([np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)]) * np.sqrt(2)
        x = x * 10 ** (gdb / 20)
        i0 = int(t * SR)
        if i0 >= N: continue
        seg = x[:N - i0]
        if o.get('duck', True): seg = seg * duck[i0:i0 + len(seg)][:, None]
        bus[i0:i0 + len(seg)] += seg
    bus *= 10 ** (master_db / 20)
    bus = _limiter(bus)
    wavfile.write(out, SR, (np.clip(bus, -1, 1) * 32767).astype(np.int16))
    return out
