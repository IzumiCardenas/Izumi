#!/usr/bin/env bash
# Oto · mezcla y máster para redes — corporacion-aji, video clientes v1
#
# Uso:   ./mezcla_final.sh <30|15> <voz.wav> <musica.wav> [video.mp4]
#   voz.wav    = pista de diálogo YA colocada en la línea de tiempo del video (empieza en 0,00)
#   musica.wav = música ya editada a la duración y alineada a la grilla (ver plan-audio.md §3)
#   SFX        = maqueta/stem_sfx_<V>s.wav (sale de armar_maquetas.py)
#   video.mp4  = opcional; si se pasa, se remuxa el video con el audio final (el MP4 NO va a git)
#
# Cadena:
#   1) Normaliza stems: voz a −16 LUFS; música a −22 LUFS (sin voz queda 6 dB bajo la voz).
#   2) Ducking por sidechain con la voz como llave: ~12–15 dB de reducción => música ≈ −18 dB bajo la voz.
#   3) Suma voz + música atenuada + SFX (SFX ya vienen 6–14 dB bajo la voz desde el mapa).
#   4) loudnorm en dos pasadas: −14 LUFS integrados, true peak −1,5 dBTP (margen para el códec AAC).
#   5) AAC-LC 48 kHz estéreo 256 kbps y medición final con ebur128 del archivo codificado.
# Ducking calibrado el 09/12 con stems de prueba: ratio 2 => 14,6 dB medidos, música −18,0 dB bajo la voz. RECALIBRAR con la voz real.
# Variables opcionales: OUT_DIR, VOZ_LUFS, MUS_LUFS, DUCK_THR, DUCK_RATIO, DEBUG_MUSICA=1 (exporta la música atenuada sola).
set -euo pipefail

V=${1:?versión 30 o 15}; VOZ=${2:?voz.wav}; MUS=${3:?musica.wav}; VID=${4:-}
DIR=$(cd "$(dirname "$0")" && pwd)
SFX="$DIR/maqueta/stem_sfx_${V}s.wav"
OUT=${OUT_DIR:-$DIR/mezcla}; mkdir -p "$OUT"
VOZ_LUFS=${VOZ_LUFS:--16}; MUS_LUFS=${MUS_LUFS:--22}
DUCK_THR=${DUCK_THR:-0.012}; DUCK_RATIO=${DUCK_RATIO:-2}
FS="aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo"

lufs() { ffmpeg -hide_banner -nostats -i "$1" -af ebur128 -f null - 2>&1 | awk '/Integrated loudness:/{f=1} f&&/ I:/{print $2; exit}'; }
gv=$(awk -v t="$VOZ_LUFS" -v m="$(lufs "$VOZ")" 'BEGIN{print t-m}')
gm=$(awk -v t="$MUS_LUFS" -v m="$(lufs "$MUS")" 'BEGIN{print t-m}')
echo "Ganancia voz: ${gv} dB · ganancia música: ${gm} dB"

PRE="$OUT/premezcla_${V}s.wav"
ffmpeg -hide_banner -loglevel error -y -i "$VOZ" -i "$MUS" -i "$SFX" -filter_complex "
[0:a]$FS,volume=${gv}dB,highpass=f=80,apad,atrim=0:$V,asplit=2[voz][llave];
[1:a]$FS,volume=${gm}dB,apad,atrim=0:$V[mus];
[mus][llave]sidechaincompress=threshold=$DUCK_THR:ratio=$DUCK_RATIO:attack=40:release=400:knee=4:detection=rms,asplit=2[musd][musdbg];
[2:a]$FS,apad,atrim=0:$V[sfx];
[voz][musd][sfx]amix=inputs=3:normalize=0:duration=first[mix]" \
  -map "[mix]" -c:a pcm_s24le "$PRE" -map "[musdbg]" -c:a pcm_s24le "$OUT/_musica_atenuada_${V}s.wav"
[ "${DEBUG_MUSICA:-0}" = 1 ] || rm -f "$OUT/_musica_atenuada_${V}s.wav"

LN="loudnorm=I=-14:TP=-1.5:LRA=11"
J=$(ffmpeg -hide_banner -nostats -i "$PRE" -af "$LN:print_format=json" -f null - 2>&1 | sed -n '/^{/,/^}/p')
g() { echo "$J" | awk -F'"' -v k="$1" '$2==k{print $4}'; }
MASTER="$OUT/master_${V}s.wav"
ffmpeg -hide_banner -loglevel error -y -i "$PRE" -af "$LN:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true,aresample=48000" \
  -ar 48000 -c:a pcm_s24le "$MASTER"
AAC="$OUT/master_${V}s.m4a"
ffmpeg -hide_banner -loglevel error -y -i "$MASTER" -c:a aac -b:a 256k -ar 48000 -ac 2 "$AAC"

echo "== Medición del AAC final ($AAC)"
ffmpeg -hide_banner -nostats -i "$AAC" -af ebur128=peak=true -f null - 2>&1 | awk '/Summary/{f=1} f&&(/ I:/||/LRA:/||/Peak:/)'

if [ -n "$VID" ]; then
  ffmpeg -hide_banner -loglevel error -y -i "$VID" -i "$AAC" -map 0:v:0 -map 1:a:0 -c:v copy -c:a copy -shortest \
    -movflags +faststart "$OUT/video_${V}s_con-audio.mp4"
  echo "Video remuxado: $OUT/video_${V}s_con-audio.mp4 (no subir a git)"
fi
