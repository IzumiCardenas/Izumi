#!/usr/bin/env python3
"""Oto · maquetas (scratch) de 30 s y 15 s para guía de edición — corporacion-aji, video clientes v1.

Lee mapa_tiempos.json + sfx/*.wav (de generar_sfx.py) y escribe en maqueta/:
  maqueta_{30,15}s.wav   SFX en sus tiempos + click 100 BPM + tonos guía de diálogo,
                         normalizada a −14 LUFS / −1 dBTP (loudnorm de ffmpeg en dos pasadas).
  stem_sfx_{30,15}s.wav  Solo SFX con las ganancias del mapa (sin click ni tonos, sin normalizar),
                         listo para la mezcla final (mezcla_final.sh).
Tonos guía: P1 presentadora = tono continuo agudo (~600 Hz); P2 clienta = tono grave pulsante (~330 Hz, 6 Hz).
Click: pulso suave de 1,6 kHz; el tiempo 1 de cada compás (downbeat) sube a 2,2 kHz y +4 dB.

Uso:  python3 armar_maquetas.py [--guias DIR]   (--guias exporta también la pista de tonos sola, para pruebas)
"""
import json
import os
import subprocess
import sys
import tempfile
import wave

import numpy as np

BASE = os.path.dirname(os.path.abspath(__file__))
SR = 48000


def leer_wav(ruta):
    with wave.open(ruta, "rb") as w:
        assert w.getframerate() == SR and w.getsampwidth() == 3 and w.getnchannels() == 2
        raw = np.frombuffer(w.readframes(w.getnframes()), np.uint8).reshape(-1, 3)
    i32 = (raw[:, 0].astype(np.int32) | (raw[:, 1].astype(np.int32) << 8) | (raw[:, 2].astype(np.int32) << 16))
    i32 = np.where(i32 >= 1 << 23, i32 - (1 << 24), i32)
    return (i32 / 8388608.0).reshape(-1, 2)


def escribir_wav(ruta, x):
    pcm = np.clip(np.round(x * 8388607), -8388608, 8388607).astype("<i4")
    with wave.open(ruta, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(3)
        w.setframerate(SR)
        w.writeframes(pcm.reshape(-1).view(np.uint8).reshape(-1, 4)[:, :3].tobytes())


def colocar(pista, x, t, db=0.0):
    i = int(round(t * SR))
    x = x[: len(pista) - i] * 10 ** (db / 20)
    pista[i:i + len(x)] += x


def tick(acento):
    tt = np.arange(int(0.05 * SR)) / SR
    f = 2200 if acento else 1600
    x = np.sin(2 * np.pi * f * tt) * np.exp(-tt / 0.006) * (10 ** (4 / 20) if acento else 1)
    return np.stack([x, x], 1) * 10 ** (-24 / 20)


def tono_guia(pj, dur):
    tt = np.arange(int(dur * SR)) / SR
    if pj == "P1":
        x = 0.8 * np.sin(2 * np.pi * 600 * tt) + 0.2 * np.sin(2 * np.pi * 1200 * tt)
    else:
        x = (0.8 * np.sin(2 * np.pi * 330 * tt) + 0.2 * np.sin(2 * np.pi * 660 * tt)) * (0.55 + 0.45 * np.sin(2 * np.pi * 6 * tt))
    rampa = min(int(0.03 * SR), len(x) // 2)
    x[:rampa] *= np.linspace(0, 1, rampa)
    x[-rampa:] *= np.linspace(1, 0, rampa)
    return np.stack([x, x], 1) * 10 ** (-22 / 20)


def loudnorm(entrada, salida, I=-14.0, TP=-1.0, LRA=11.0):
    base = f"loudnorm=I={I}:TP={TP}:LRA={LRA}"
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", entrada, "-af", base + ":print_format=json",
                        "-f", "null", "-"], capture_output=True, text=True).stderr
    m = json.loads(r[r.rindex("{"):r.rindex("}") + 1])
    af = (f"{base}:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
          f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,aresample={SR}")
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", entrada, "-af", af,
                    "-ar", str(SR), "-c:a", "pcm_s24le", salida], check=True)


def main():
    guias_dir = sys.argv[sys.argv.index("--guias") + 1] if "--guias" in sys.argv else None
    mapa = json.load(open(os.path.join(BASE, "mapa_tiempos.json"), encoding="utf-8"))
    out = os.path.join(BASE, "maqueta")
    os.makedirs(out, exist_ok=True)
    cache = {}
    for ver, v in mapa["versiones"].items():
        n = int(round(v["duracion"] * SR))
        sfx, click, guias = np.zeros((n, 2)), np.zeros((n, 2)), np.zeros((n, 2))
        for e in v["sfx"]:
            if not e["sfx"]:
                continue
            if e["sfx"] not in cache:
                cache[e["sfx"]] = leer_wav(os.path.join(BASE, "sfx", e["sfx"] + ".wav"))
            colocar(sfx, cache[e["sfx"]], e["t"], e["db"])
        mu = v["musica"]
        paso = 60.0 / mu["bpm"]
        k0 = round((mu["primer_downbeat"] - mu["primer_pulso"]) / paso)
        k = 0
        while mu["primer_pulso"] + k * paso < v["duracion"] - 0.01:
            colocar(click, tick((k - k0) % 4 == 0), mu["primer_pulso"] + k * paso)
            k += 1
        for l in v["voz"]:
            colocar(guias, tono_guia(l["pj"], l["fin"] - l["ini"]), l["ini"])
        escribir_wav(os.path.join(out, f"stem_sfx_{ver}.wav"), sfx)
        with tempfile.TemporaryDirectory() as tmp:
            crudo = os.path.join(tmp, "crudo.wav")
            escribir_wav(crudo, sfx + click + guias)
            loudnorm(crudo, os.path.join(out, f"maqueta_{ver}.wav"))
        if guias_dir:
            os.makedirs(guias_dir, exist_ok=True)
            escribir_wav(os.path.join(guias_dir, f"guias_{ver}.wav"), guias)
        print(f"{ver}: {k} pulsos de click, {sum(1 for e in v['sfx'] if e['sfx'])} SFX, {len(v['voz'])} bloques de voz")


if __name__ == "__main__":
    main()
