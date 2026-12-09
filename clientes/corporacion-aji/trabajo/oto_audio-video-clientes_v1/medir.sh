#!/usr/bin/env bash
# Oto · mide WAV con ffmpeg: duración, formato, pico de muestra (astats), true peak y loudness (ebur128).
# Uso: ./medir.sh archivo1.wav [archivo2.wav ...]
printf "%-28s %7s %6s %4s %9s %9s %8s %9s %8s\n" archivo dur_s Hz ch pico_dBFS TP_dBTP RMS_dB I_LUFS M_max
for f in "$@"; do
  dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f")
  sr=$(ffprobe -v error -select_streams a:0 -show_entries stream=sample_rate -of csv=p=0 "$f")
  ch=$(ffprobe -v error -select_streams a:0 -show_entries stream=channels -of csv=p=0 "$f")
  st=$(ffmpeg -hide_banner -nostats -i "$f" -af astats=measure_perchannel=none -f null - 2>&1)
  pk=$(echo "$st" | awk '/Peak level dB/{v=$NF} END{printf "%.2f", v}')
  rms=$(echo "$st" | awk '/RMS level dB/{v=$NF} END{printf "%.1f", v}')
  eb=$(ffmpeg -hide_banner -nostats -v verbose -i "$f" -af ebur128=peak=true:framelog=verbose -f null - 2>&1)
  I=$(echo "$eb" | awk '/Integrated loudness:/{f=1} f&&/ I:/{print $2; exit}')
  TP=$(echo "$eb" | awk '/True peak:/{f=1} f&&/Peak:/{print $2; exit}')
  M=$(echo "$eb" | grep -o ' M: *[-0-9.]*' | awk '{print $2}' | sort -g | tail -1)
  [ -z "$M" ] && M="n/a"
  printf "%-28s %7.3f %6s %4s %9s %9s %8s %9s %8s\n" "$(basename "$f")" "$dur" "$sr" "$ch" "$pk" "$TP" "$rms" "$I" "$M"
done
