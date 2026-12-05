"""Corta un MP3 desde el segundo N sin recodificar (salta cuadros MP3 completos). Así la canción empieza
ahí sin necesitar 'buscar' (el servidor local no lo permite).  Uso: python herramientas/cortar_mp3.py entrada.mp3 salida.mp3 40"""
import sys

BR = {1: [0, 32, 40, 48, 56, 64, 80, 96, 112, 128, 160, 192, 224, 256, 320],   # MPEG-1 capa III (kbps)
      2: [0, 8, 16, 24, 32, 40, 48, 56, 64, 80, 96, 112, 128, 144, 160]}       # MPEG-2/2.5 capa III
SR = {3: [44100, 48000, 32000], 2: [22050, 24000, 16000], 0: [11025, 12000, 8000]}

src, dst, start = sys.argv[1], sys.argv[2], float(sys.argv[3])
d = open(src, 'rb').read()
i = 0
if d[:3] == b'ID3':   # etiqueta al inicio: se salta
    i = 10 + ((d[6] & 127) << 21 | (d[7] & 127) << 14 | (d[8] & 127) << 7 | (d[9] & 127))
t = 0.0
while i + 4 <= len(d):
    h = int.from_bytes(d[i:i + 4], 'big')
    if h >> 21 != 0x7FF:   # no es inicio de cuadro: avanzar
        i += 1; continue
    ver, br_i, sr_i, pad = (h >> 19) & 3, (h >> 12) & 15, (h >> 10) & 3, (h >> 9) & 1
    if ver == 1 or br_i in (0, 15) or sr_i == 3:
        i += 1; continue
    sr = SR[ver][sr_i]; br = BR[1 if ver == 3 else 2][br_i] * 1000
    spf = 1152 if ver == 3 else 576
    size = (144 if ver == 3 else 72) * br // sr + pad
    if t >= start:
        break
    t += spf / sr; i += size
assert t >= start, 'la canción es más corta que el inicio pedido'
open(dst, 'wb').write(d[i:])
print(f'cortada en {t:.2f} s -> {dst}')
