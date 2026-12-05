"""Recorta las 4 poses de vuelo de cada hoja de Gemini (fondo blanco) -> arte/sprites/{el,ella}_vuelo1..4.png
Todas miran a la derecha; el juego las voltea cuando van a la izquierda."""
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as nd

ARTE = Path(__file__).resolve().parent.parent / 'arte'


def cutout(a):
    mx, mn = a.max(2).astype(int), a.min(2).astype(int)
    lab, _ = nd.label((mx - mn < 18) & (mn > 200))
    edge = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
    fg = nd.binary_fill_holes(nd.binary_opening(~np.isin(lab, edge[edge > 0]), iterations=1))
    lab, _ = nd.label((mx - mn < 10) & (mn > 240))   # huecos blancos encerrados (entre brazos y cuerpo)
    fg &= ~nd.binary_dilation(np.isin(lab, np.nonzero(np.bincount(lab.ravel()) >= 400)[0][1:]), iterations=1)   # >= 400: no borra dientes ni brillos
    return fg


for hoja, quien in [('28_ella_vuelo.jpg', 'ella'), ('29_el_vuelo.jpg', 'el')]:
    a = np.asarray(Image.open(ARTE / hoja).convert('RGB'))
    fg = cutout(a)
    lab, _ = nd.label(nd.binary_dilation(fg, iterations=4))   # une mechones sueltos con su pose (sin juntar dos poses)
    sizes = np.bincount(lab.ravel()); sizes[0] = 0
    poses = sorted(np.argsort(sizes)[-4:], key=lambda i: nd.find_objects(lab)[i - 1][1].start)
    assert len(poses) == 4 and sizes[poses].min() > 5000, f'{hoja}: no hay 4 poses claras'
    for k, i in enumerate(poses, 1):
        m = (lab == i) & fg
        ys, xs = np.nonzero(m)
        sl = (slice(ys.min(), ys.max() + 1), slice(xs.min(), xs.max() + 1))
        im = Image.fromarray(np.dstack([a, m * 255]).astype(np.uint8)[sl])
        im.save(ARTE / 'sprites' / f'{quien}_vuelo{k}.png')
        print(quien, k, im.size)
