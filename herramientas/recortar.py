"""Recorta sprites de las hojas de arte (arte/*.jpg) y quita el fondo falso -> arte/sprites/*.png"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as nd

ARTE = Path(__file__).resolve().parent.parent / 'arte'
OUT = ARTE / 'sprites'
OUT.mkdir(exist_ok=True)


def bg_mask(a, kind):
    mx, mn = a.max(2).astype(int), a.min(2).astype(int)
    if kind == 'light':  # cuadriculado gris/blanco pintado
        m = (mx - mn < 14) & (mn > 95)
    else:  # rejilla gris oscura / negro
        m = (mx - mn < 25) & (mx < 115)
    lab, _ = nd.label(m)
    edge = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
    return np.isin(lab, edge[edge > 0])  # solo el fondo conectado al borde


def pieces(img, kind, min_area, grow):
    a = np.asarray(img.convert('RGB'))
    fg = ~bg_mask(a, kind)
    fg = nd.binary_opening(fg, iterations=1)  # quita restos sueltos del cuadriculado
    lab, n = nd.label(nd.binary_dilation(fg, iterations=grow))
    rgba = np.dstack([a, (fg * 255).astype(np.uint8)])
    out = []
    for i, sl in enumerate(nd.find_objects(lab), 1):
        part = (lab[sl] == i) & fg[sl]
        if part.sum() < min_area:
            continue
        crop = rgba[sl].copy()
        crop[..., 3] = np.where(part, 255, 0)
        out.append(((sl[0].start + sl[0].stop) / 2, (sl[1].start + sl[1].stop) / 2, Image.fromarray(crop)))
    return out


def save(im, name, max_side=320):
    im.thumbnail((max_side, max_side), Image.LANCZOS)
    im.save(OUT / f'{name}.png')


def grid_sheet(file, names, rows, cols, kind, min_area=300, grow=10, crop_rows=None):
    img = Image.open(ARTE / file)
    W, H = img.size
    k = 0
    for r in range(rows):
        y0, y1 = crop_rows[r] if crop_rows else (r * H // rows, (r + 1) * H // rows)
        for c in range(cols):
            if k >= len(names):
                return
            cell = img.crop((c * W // cols, y0, (c + 1) * W // cols, y1))
            save(whole(cell, kind, min_area), names[k]); k += 1


def whole(img, kind, min_area):
    """Todo lo que no es fondo como un solo sprite (une lluvia, signos, humo...)."""
    a = np.asarray(img.convert('RGB'))
    fg = nd.binary_opening(~bg_mask(a, kind), iterations=1)
    lab, _ = nd.label(fg)
    sizes = np.bincount(lab.ravel())
    keep = np.isin(lab, np.nonzero(sizes >= min_area)[0][1:])
    ys, xs = np.nonzero(keep)
    sl = (slice(ys.min(), ys.max() + 1), slice(xs.min(), xs.max() + 1))
    return Image.fromarray(np.dstack([a, (keep * 255).astype(np.uint8)])[sl])


def row_sheet(file, names, kind, min_area, grow=8, max_side=320, by_x=False):
    ps = pieces(Image.open(ARTE / file), kind, min_area, grow)
    ps.sort(key=lambda p: p[1] if by_x else (round(p[0] / 220), p[1]))
    if len(ps) != len(names):
        print(f'{file}: {len(ps)} piezas para {len(names)} nombres')
    for (_, _, im), n in zip(ps, names):
        save(im, n, max_side)


RIV = [(0, 340), (362, 698)]
grid_sheet('14_rivales_1.jpg', ['la_noche', 'el_duelista', 'el_portero', 'el_montuno', 'el_campeon', 'el_olvido'], 2, 3, 'light', crop_rows=RIV)
grid_sheet('15_rivales_2.jpg', ['la_duda', 'la_marimonda', 'el_agujero_negro', 'el_enemigo', 'la_tormenta', 'el_caos'], 2, 3, 'light', crop_rows=RIV)
grid_sheet('16_rivales_3.jpg', ['la_ola', 'joselito', 'el_silencio', 'el_clasico', 'el_satelite', 'el_retador'], 2, 3, 'light', crop_rows=RIV)
grid_sheet('17_rivales_4.jpg', ['la_frase_perdida', 'el_capacitor', 'el_desamor', 'el_equipo_enemigo', 'la_final', 'la_lluvia'], 2, 3, 'light', crop_rows=RIV)

row_sheet('02_el_poses.jpg', ['el_quieto', 'el_celebra', 'el_apunta', 'el_guardia'], 'light', 5000, max_side=400)
row_sheet('03_ella_poses.jpg', ['ella_quieta', 'ella_saluda', 'ella_corazon', 'ella_junior'], 'light', 5000, max_side=400)
for f, n in [('01_nosotros.jpg', 'nosotros'), ('04_nosotros_de_espaldas.jpg', 'nosotros_espaldas')]:
    save(whole(Image.open(ARTE / f), 'light', 300), n, 480)

sp = pieces(Image.open(ARTE / '18_spike.jpg'), 'light', 20000, 6)
sp.sort(key=lambda p: p[1])
save(sp[0][2], 'spike_activa'); save(sp[1][2], 'spike_desactivada')

row_sheet('19_iconos.jpg', ['estrella', 'corazon', 'credito', 'candado', 'cinturon', 'cinturon2', 'balon', 'nota', 'rayo', 'x_mancha1',
                            'x_mancha2', 'palmera', 'rayo_rojo', 'gota', 'trofeo'], 'dark', 800, 9, 128)
row_sheet('24_objetos_juegos_1.jpg', ['estrella_fugaz', 'meteorito', 'smoke', 'asteroide', 'nave', 'nave2', 'satelite', 'diamante',
                                     'defensa', 'barrera', 'guante_boxeo', 'guante_portero', 'surf', 'castillo', 'ola'], 'dark', 800, 9, 160)
row_sheet('25_objetos_juegos_2.jpg', ['led', 'resistencia', 'capacitor', 'diodo', 'multimetro', 'soldador', 'maicena', 'serpentinas',
                                     'tambor', 'maracas', 'sombrero', 'arepa', 'raspao', 'vinilo'], 'dark', 800, 9, 160)
row_sheet('20_rangos.jpg', ['rango_hierro', 'rango_bronce', 'rango_plata', 'rango_oro', 'rango_platino', 'rango_diamante',
                            'rango_ascendente', 'rango_inmortal', 'rango_leyenda'], 'dark', 300, 3, 128)

# hoja de control para revisar a ojo
files = sorted(OUT.glob('*.png'))
th = 110
sheet = Image.new('RGB', (12 * th, ((len(files) + 11) // 12) * th), (40, 20, 60))
for i, f in enumerate(files):
    im = Image.open(f); im.thumbnail((th - 6, th - 6))
    sheet.paste(im, ((i % 12) * th + 3, (i // 12) * th + 3), im)
sheet.save(ARTE / '_control.png')
print(len(files), 'sprites')
