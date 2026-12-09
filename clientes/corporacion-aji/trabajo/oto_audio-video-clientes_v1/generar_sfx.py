#!/usr/bin/env python3
"""Oto · generador de SFX propios (sin licencias de terceros) — corporacion-aji, video clientes v1.

Todo se sintetiza desde cero con numpy (no hay muestras externas). Semilla fija => reproducible.
Salida: sfx/*.wav  · 48 kHz · estéreo · PCM 24 bits · pico de muestra normalizado a −3 dBFS.

Uso:  python3 generar_sfx.py
"""
import os
import wave

import numpy as np

SR = 48000
RNG = np.random.default_rng(20261209)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sfx")
PICO_DBFS = -3.0

# Tonalidad sugerida para la música: La mayor. Los «ding» son E5 (5.ª) y A5 (tónica).
E5, A5 = 659.26, 880.00


# ---------------------------------------------------------------- utilidades
def t_axis(dur):
    return np.arange(int(round(dur * SR))) / SR


def ruido(n):
    return RNG.standard_normal(n)


def fft_band(x, lo=None, hi=None, slope=1.0):
    """Filtro pasa-banda suave en frecuencia (máscara con transición de ~1/3 de octava)."""
    n = len(x)
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(n, 1 / SR)
    m = np.ones_like(f)
    if lo:
        m *= 1 / (1 + (lo / np.maximum(f, 1e-3)) ** (4 * slope))
    if hi:
        m *= 1 / (1 + (f / hi) ** (4 * slope))
    return np.fft.irfft(X * m, n)


def svf_bp(x, fc, q=1.0):
    """Filtro de estado variable (Chamberlin) pasa-banda con frecuencia variable en el tiempo."""
    fc = np.broadcast_to(np.asarray(fc, float), x.shape)
    f = 2 * np.sin(np.pi * np.minimum(fc, SR / 6.5) / SR)
    damp = 1.0 / q
    lp = bp = 0.0
    y = np.empty_like(x)
    for i in range(len(x)):
        hp = x[i] - lp - damp * bp
        bp = bp + f[i] * hp
        lp = lp + f[i] * bp
        y[i] = bp
    return y


def fades(x, fin=0.003, fout=0.02):
    n_in, n_out = int(fin * SR), int(fout * SR)
    if n_in:
        x[:n_in] *= np.linspace(0, 1, n_in)[:, None] if x.ndim == 2 else np.linspace(0, 1, n_in)
    if n_out:
        r = np.linspace(1, 0, n_out) ** 2
        x[-n_out:] *= r[:, None] if x.ndim == 2 else r
    return x


def reverb(x, t60=0.4, mezcla=0.2, brillo=6000):
    """Reverb simple: convolución con cola de ruido decreciente (distinta en L y R)."""
    n_ir = int(t60 * SR)
    t = np.arange(n_ir) / SR
    env = np.exp(-6.91 * t / t60)
    out = np.zeros((len(x) + n_ir - 1, 2))
    mono = x if x.ndim == 1 else x.mean(axis=1)
    for c in range(2):
        ir = fft_band(ruido(n_ir), 200, brillo) * env
        ir /= np.sqrt(np.sum(ir ** 2)) + 1e-12
        L = len(mono) + n_ir - 1
        nfft = 1 << (L - 1).bit_length()
        wet = np.fft.irfft(np.fft.rfft(mono, nfft) * np.fft.rfft(ir, nfft), nfft)[:L]
        dry = np.zeros(L)
        dry[: len(x)] = x[:, c] if x.ndim == 2 else x
        out[:, c] = dry * (1 - mezcla) + wet * mezcla
    return out


def estereo(x, pan=0.0):
    """pan escalar o vector en [-1 (izq), +1 (der)], ley de potencia constante."""
    p = (np.asarray(pan, float) + 1) * np.pi / 4
    return np.stack([x * np.cos(p), x * np.sin(p)], axis=1)


def recortar(x, dur):
    n = int(round(dur * SR))
    if len(x) >= n:
        return x[:n]
    pad = np.zeros((n - len(x),) + x.shape[1:])
    return np.concatenate([x, pad])


def guardar(nombre, x, dur=None):
    if x.ndim == 1:
        x = estereo(x)
    if dur:
        x = recortar(x, dur)
    x = fades(x.copy(), 0.002, 0.03)
    x = x / (np.max(np.abs(x)) + 1e-12) * 10 ** (PICO_DBFS / 20)
    os.makedirs(OUT, exist_ok=True)
    ruta = os.path.join(OUT, nombre + ".wav")
    pcm = np.clip(np.round(x * 8388607), -8388608, 8388607).astype("<i4")
    datos = pcm.reshape(-1).view(np.uint8).reshape(-1, 4)[:, :3].tobytes()
    with wave.open(ruta, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(3)
        w.setframerate(SR)
        w.writeframes(datos)
    print(f"  {nombre:24s} {len(x) / SR:5.2f} s")
    return ruta


# ---------------------------------------------------------------- sonidos
def ding(f0, dur=0.5):
    """Campanilla de ascensor: parciales casi armónicos tipo barra de vibráfono + golpe suave."""
    t = t_axis(dur)
    parciales = [(1.0, 1.00, 0.22), (2.0, 0.30, 0.14), (3.0, 0.10, 0.09), (4.07, 0.05, 0.05), (5.4, 0.025, 0.035)]
    x = sum(a * np.sin(2 * np.pi * f0 * r * t) * np.exp(-t / tau) for r, a, tau in parciales)
    x *= 1 - np.exp(-t / 0.002)                       # ataque de 2 ms
    x *= 1 + 0.04 * np.sin(2 * np.pi * 5.5 * t)       # trémolo leve (motor de vibráfono)
    golpe = fft_band(ruido(len(t)), 2500, 7000) * np.exp(-t / 0.004) * 0.08
    return reverb(x + golpe, t60=0.45, mezcla=0.18)[: len(t)]


def ding_ding(dur=0.6, gap=0.18):
    a, b = ding(E5, dur), ding(A5, dur - gap)
    x = a.copy()
    i = int(gap * SR)
    x[i:i + len(b)] += b * 1.05
    return x


def whoosh(dur=0.3, f_ini=400, f_pico=2500, f_fin=900, pico=0.55, q=1.2, pan=(-0.7, 0.7)):
    t = t_axis(dur)
    u = t / dur
    fc = np.where(u < pico,
                  f_ini * (f_pico / f_ini) ** (u / pico),
                  f_pico * (f_fin / f_pico) ** ((u - pico) / (1 - pico)))
    env = np.where(u < pico, np.sin(np.pi / 2 * u / pico) ** 2,
                   np.clip(np.cos(np.pi / 2 * (u - pico) / (1 - pico)), 0, 1) ** 1.5)
    n = ruido(len(t))
    x = svf_bp(n, fc, q) * env + 0.25 * fft_band(n, 80, 600) * env
    x = fft_band(x, 40, 9000)                              # quita el siseo por encima de 9 kHz
    return estereo(x, np.linspace(pan[0], pan[1], len(t)))


def swish_zoom(dur=0.3):
    t = t_axis(dur)
    u = t / dur
    fc = 900 * (6500 / 900) ** u
    env = (u ** 1.6) * np.exp(-((u - 0.85) / 0.25) ** 2 * 0.5)
    x = fft_band(svf_bp(ruido(len(t)), fc, 2.0), 300, 11000) * env
    tono = np.sin(2 * np.pi * np.cumsum(300 * (4 ** u)) / SR) * env * 0.08   # leve «zuum» ascendente
    return estereo(x + tono, 0.0)


def barrido_franjas(dur=0.3):
    t = t_axis(dur)
    u = t / dur
    fc = 700 * (3200 / 700) ** u
    rate = 25 + 35 * u                                     # franjas que pasan cada vez más rápido
    am = 0.5 + 0.5 * np.sign(np.sin(2 * np.pi * np.cumsum(rate) / SR))
    am = np.convolve(am, np.ones(48) / 48, mode="same")    # suaviza el cuadrado (1 ms)
    env = np.sin(np.pi * u) ** 1.2
    x = svf_bp(ruido(len(t)), fc, 0.9) * (0.35 + 0.65 * am) * env
    x = fft_band(x, 150, 9000)
    return estereo(x, np.linspace(-0.8, 0.8, len(t)))     # diagonal izquierda → derecha


def pop_chip(dur=0.15):
    t = t_axis(dur)
    f = 330 + 900 * np.exp(-t / 0.010)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.028)
    x += 0.25 * np.sin(2 * np.pi * np.cumsum(2 * f) / SR) * np.exp(-t / 0.015)
    x += 0.15 * fft_band(ruido(len(t)), 2000, 8000) * np.exp(-t / 0.0015)
    return estereo(x, 0.0)


def campanitas(dur=0.8):
    """Cascabeles (sleigh bells): granos de parciales inarmónicos agudos, 3 sacudidas en corcheas a 100 BPM."""
    n = int(dur * SR)
    x = np.zeros(n)
    for k, t0 in enumerate([0.0, 0.3, 0.6]):
        fuerza = [1.0, 0.75, 0.9][k]
        for _ in range(28):
            ini = int((t0 + abs(RNG.normal(0, 0.018))) * SR)
            lg = int(0.18 * SR)
            if ini >= n:
                continue
            tt = np.arange(min(lg, n - ini)) / SR
            base = RNG.uniform(2600, 4200)
            g = sum(RNG.uniform(0.3, 1) * np.sin(2 * np.pi * base * r * tt + RNG.uniform(0, 6.28))
                    for r in (1.0, 1.47, 2.09, 2.63))
            g *= np.exp(-tt / RNG.uniform(0.025, 0.06)) * fuerza * RNG.uniform(0.4, 1)
            x[ini:ini + len(g)] += g
    x += 0.2 * fft_band(ruido(n), 5000, 12000) * np.exp(-((np.arange(n) / SR) % 0.3) / 0.03)
    return reverb(x, t60=0.5, mezcla=0.22, brillo=10000)[:n]


def sparkle(dur=0.5):
    n = int(dur * SR)
    x = np.zeros((n, 2))
    notas = [1760.0, 1975.5, 2217.5, 2637.0, 2960.0, 3520.0, 3951.1]  # pentatónica de La, ascendente
    for k, f in enumerate(notas):
        ini = int(k * 0.035 * SR)
        tt = np.arange(n - ini) / SR
        g = (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * f * 2.76 * tt)) * np.exp(-tt / 0.07)
        g *= 1 - np.exp(-tt / 0.001)
        x[ini:] += estereo(g * (0.6 + 0.4 * k / len(notas)), 0.5 if k % 2 else -0.5)
    tt = np.arange(n) / SR
    shimmer = fft_band(ruido(n), 6000, 14000) * np.exp(-((tt - 0.15) / 0.12) ** 2) * 0.12
    x += estereo(shimmer, 0.0)
    return reverb(x, t60=0.6, mezcla=0.3, brillo=12000)[:n]


def paso(fuerza=1.0, tono=1.0):
    lg = int(0.25 * SR)
    tt = np.arange(lg) / SR
    golpe = np.sin(2 * np.pi * np.cumsum(95 * tono * (1 + 0.6 * np.exp(-tt / 0.01))) / SR) * np.exp(-tt / 0.035)
    suela = fft_band(ruido(lg), 300, 2200) * np.exp(-tt / 0.022) * 0.7
    clic = fft_band(ruido(lg), 3000, 7000) * np.exp(-tt / 0.002) * 0.35
    # «taco–punta»: segunda capa 45 ms después, más suave
    punta = np.zeros(lg)
    d = int(0.045 * SR)
    punta[d:] = (fft_band(ruido(lg - d), 400, 3000) * np.exp(-tt[: lg - d] / 0.015)) * 0.45
    return (golpe + suela + clic + punta) * fuerza


def pasos_escalera(dur=1.4, n_pasos=5, intervalo=0.3):
    n = int(dur * SR)
    x = np.zeros((n, 2))
    for k in range(n_pasos):
        ini = max(0, int((0.02 + k * intervalo + RNG.normal(0, 0.008)) * SR))
        p = paso(fuerza=RNG.uniform(0.8, 1.0), tono=1.0 if k % 2 else 1.08)
        p = p[: n - ini]
        x[ini:ini + len(p)] += estereo(p, -0.15 if k % 2 else 0.15)
    return reverb(x, t60=0.7, mezcla=0.22, brillo=5000)[:n]   # escalera = espacio con eco


def rueditas_carrito(dur=1.2):
    n = int(dur * SR)
    tt = np.arange(n) / SR
    ruedo = fft_band(ruido(n), 60, 350) * (1 + 0.3 * np.sin(2 * np.pi * 11 * tt))
    traqueteo = fft_band(ruido(n), 1800, 4500) * 0.18 * (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 7.3 * tt)))
    juntas = np.zeros(n)
    for t0 in np.arange(0.08, dur - 0.1, 0.17):              # juntas de la cerámica
        for d in (0.0, 0.028):                                 # dos ruedas por eje
            i = int((t0 + d) * SR)
            lg = min(int(0.05 * SR), n - i)
            k = np.arange(lg) / SR
            juntas[i:i + lg] += (np.sin(2 * np.pi * 170 * k) * np.exp(-k / 0.012) +
                                 0.5 * fft_band(ruido(lg), 900, 3500) * np.exp(-k / 0.004))
    env = np.minimum(1, tt / 0.12) * np.minimum(1, (dur - tt) / 0.3)
    x = (ruedo * 0.9 + traqueteo + juntas * 0.8) * env
    return reverb(estereo(x, np.linspace(-0.8, 0.1, n)), t60=0.4, mezcla=0.12)[:n]  # entra por la izquierda


# ---------------------------------------------------------------- main
if __name__ == "__main__":
    print("Generando SFX en", OUT)
    guardar("ding_1", ding(E5), 0.5)
    guardar("ding_2", ding(A5), 0.5)
    guardar("ding_ding", ding_ding(), 0.6)
    guardar("whoosh", whoosh(0.3), 0.3)
    guardar("whoosh_suave", whoosh(0.3, 300, 1200, 600, pico=0.5, q=0.9, pan=(-0.3, 0.3)), 0.3)
    guardar("whoosh_logo", whoosh(0.4, 250, 3200, 1400, pico=0.7, q=1.4, pan=(0.4, -0.2)), 0.4)
    guardar("swish_zoom", swish_zoom(), 0.3)
    guardar("barrido_franjas", barrido_franjas(), 0.3)
    guardar("pop_chip", pop_chip(), 0.15)
    guardar("campanitas", campanitas(), 0.8)
    guardar("sparkle", sparkle(), 0.5)
    guardar("rueditas_carrito", rueditas_carrito(), 1.2)
    guardar("pasos_escalera", pasos_escalera(1.4, 5), 1.4)
    guardar("pasos_escalera_corto", pasos_escalera(1.2, 4), 1.2)
    print("Listo.")
