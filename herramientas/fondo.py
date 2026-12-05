"""Separa el fondo del Malecón en capas para animarlo:
   arte/fondo_base.jpg      cielo despejado sin rueda, sin corazón y sin reflejo de la rueda (la lluvia la pone el juego)
   arte/sprites/nubes.png   las nubes del dibujo con lluvia, solas, para que se muevan
   arte/sprites/rueda_patas.png  las patas de la rueda (van encima de la rueda que gira)
Usa 05 (con lluvia y nubes) y 06 (despejado), que son el mismo dibujo."""
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as nd

ARTE = Path(__file__).resolve().parent.parent / 'arte'
lluvia = np.asarray(Image.open(ARTE / '05_malecon_lluvia.jpg').convert('RGB')).astype(float)
claro = np.asarray(Image.open(ARTE / '06_malecon_despejado.jpg').convert('RGB')).astype(float)
H, W = claro.shape[:2]
yy, xx = np.mgrid[:H, :W]
CX, CY, RD = 345.0, 431.0, 248          # rueda (centro y radio con cabinas)
AGUA_Y = 722                             # línea del agua
RCX, RCY, RRX, RRY = 343.0, 893.0, 220, 180  # reflejo de la rueda en el agua


def channels(a):
    return a[..., 0], a[..., 1], a[..., 2]


def row_fill(img, sel):
    """Color por fila (mediana de los píxeles 'sel'), interpolado y suavizado."""
    out = np.full((H, 3), np.nan)
    for y in range(H):
        v = img[y][sel[y]]
        if len(v) > 8:
            out[y] = np.median(v, 0)
    ok = ~np.isnan(out[:, 0])
    for c in range(3):
        out[:, c] = np.interp(np.arange(H), np.arange(H)[ok], out[ok, c])
    return np.broadcast_to(nd.gaussian_filter1d(out, 5, axis=0)[:, None, :], img.shape)


def inpaint(img, mask):
    """Rellena 'mask' desde los bordes (convolución normalizada, de grueso a fino)."""
    known = (~mask).astype(float)
    out = img.copy()
    for sg in (40, 20, 10, 5, 2):
        k = nd.gaussian_filter(known, sg)[..., None]
        fill = np.stack([nd.gaussian_filter(img[..., c] * known, sg) for c in range(3)], -1) / np.maximum(k, 1e-6)
        out = np.where((mask[..., None]) & (k > 1e-3), fill, out)
    return out


def blend(img, mask, fill):
    a = nd.gaussian_filter(mask.astype(float), 2)[..., None]
    return img * (1 - a) + fill * a


R, G, B = channels(claro)
d = np.hypot(xx - CX, yy - CY)
green = (G > R + 12) & (G > B - 10)

# 1) quitar la rueda del cielo
med = np.stack([nd.median_filter(claro[..., c], size=41) for c in range(3)], -1)
diff = np.abs(claro - med).sum(-1)
rueda = (d <= RD) & ((diff > 30) | (R > B + 5) | (d <= 210)) & ~green & (yy < AGUA_Y - 30)
rueda = nd.binary_dilation(rueda, iterations=2) & (d <= RD) & (yy < AGUA_Y - 30)
cielo_ok = (d > RD + 5) & (d < RD + 90) & ~green & (claro.sum(-1) < 170)
HORIZ = 520
base = blend(claro, rueda & (yy < HORIZ), row_fill(claro, cielo_ok))
base = blend(base, rueda & (yy >= HORIZ - 6), inpaint(base, rueda & (yy >= HORIZ - 6)))

# 2) quitar el corazón de estrellas pintado (lo pone el juego)
oro = (xx > 400) & (xx < 890) & (yy > 5) & (yy < 425)   # caja del corazón con su brillo
cielo_der = (yy < 380) & ~oro & (d > RD + 5) & ~green & (claro.sum(-1) < 170)
a = (nd.gaussian_filter(oro.astype(float), 10) * (xx < 900))[..., None]   # sin tocar el poste de luz
base = base * (1 - a) + row_fill(claro, cielo_der) * a

# 3) quitar el reflejo de la rueda en el agua (el juego dibuja uno que gira)
e = ((xx - RCX) / RRX) ** 2 + ((yy - RCY) / RRY) ** 2
agua = (yy >= AGUA_Y) & (xx < 600 + (yy - AGUA_Y) * 0.9)
refl = agua & (e <= 1) & ((R > B + 5) | ((B > 150) & (B - G > 30)) | (np.abs(claro - med).sum(-1) > 45))
refl = nd.binary_dilation(refl, iterations=2) & agua & (e <= 1.1)
agua_ok = agua & (e > 1.1) & (claro.sum(-1) < 220)
base = blend(base, refl, row_fill(claro, agua_ok))
Image.fromarray(base.clip(0, 255).astype(np.uint8)).save(ARTE / 'fondo_base.png')
# Real-ESRGAN x2: quita la borrosidad y las manchas de Gemini; se guarda en JPG alta calidad (pesa 5 veces menos)
import subprocess
subprocess.run([r'C:\Users\rosaf\tools\realesrgan\realesrgan-ncnn-vulkan.exe', '-i', str(ARTE / 'fondo_base.png'),
                '-o', str(ARTE / 'fondo_base.png'), '-n', 'realesr-animevideov3', '-s', '2'], check=True, capture_output=True)
Image.open(ARTE / 'fondo_base.png').convert('RGB').save(ARTE / 'fondo_base.jpg', quality=93, subsampling=0)
(ARTE / 'fondo_base.png').unlink()

# 4) nubes: lo que es más claro con lluvia que despejado, en el cielo
lum = lambda a: a @ [.3, .59, .11]
nube = np.clip((lum(lluvia) - lum(base) - 6) / 22, 0, 1)
nube[(yy > AGUA_Y - 160) | (d <= RD + 4)] = 0
nube = nd.median_filter(nube, size=7)            # borra las gotas de lluvia pintadas
lab, _ = nd.label(nube > .3)                     # quita estrellas sueltas: solo manchas grandes
big = np.isin(lab, np.nonzero(np.bincount(lab.ravel()) >= 600)[0][1:])
nube *= nd.binary_dilation(big, iterations=4)
nube = nd.gaussian_filter(nube, 1)
nube *= np.clip(np.minimum(xx, W - 1 - xx) / 90, 0, 1)   # bordes suaves para que al dar la vuelta no se vea el corte
y1 = AGUA_Y - 160
Image.fromarray(np.dstack([lluvia, nube * 255])[:y1].clip(0, 255).astype(np.uint8)).save(ARTE / 'sprites' / 'nubes.png')

# 5) patas de la rueda (del dibujo original), encima de la rueda que gira
def seg(px, py, qx, qy):
    vx, vy = qx - px, qy - py
    t = np.clip(((xx - px) * vx + (yy - py) * vy) / (vx * vx + vy * vy), 0, 1)
    return np.hypot(xx - (px + t * vx), yy - (py + t * vy))
patas = ((seg(CX, CY, 229, 690) < 10) | (seg(CX, CY, 460, 690) < 10)) & (d > 12) & (yy > CY)
x0, x1 = int(CX - 125), int(CX + 125)
Image.fromarray(np.dstack([claro, patas * 255])[int(CY):700, x0:x1].astype(np.uint8)).save(ARTE / 'sprites' / 'rueda_patas.png')
print('listo: base, nubes', nube.max(), 'patas en', x0, int(CY))
