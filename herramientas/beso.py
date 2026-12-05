"""Recorta el beso de Gemini (arte/27_beso.jpg) sin el fondo blanco ni los corazoncitos sueltos -> arte/sprites/beso.png"""
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as nd

ARTE = Path(__file__).resolve().parent.parent / 'arte'
mx_mn = lambda a: (a.max(2).astype(int), a.min(2).astype(int))
a = np.asarray(Image.open(ARTE / '27_beso.jpg').convert('RGB'))
mx, mn = mx_mn(a)
blanco = (mx - mn < 18) & (mn > 200)                     # fondo blanco
lab, _ = nd.label(blanco)
edge = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
fg = nd.binary_opening(~np.isin(lab, edge[edge > 0]), iterations=1)
lab, _ = nd.label(fg)
fg = lab == np.bincount(lab.ravel())[1:].argmax() + 1   # solo la pareja (la pieza más grande)
fg = nd.binary_fill_holes(fg)
# huecos de fondo encerrados (entre brazos, caras y pelo): blanco puro, no la ropa ni los zapatos que son crema
hueco = (mx - mn < 10) & (mn > 240)
lab, _ = nd.label(hueco)
grandes = np.nonzero(np.bincount(lab.ravel()) >= 60)[0][1:]
fg &= ~nd.binary_dilation(np.isin(lab, grandes), iterations=1)
ys, xs = np.nonzero(fg)
sl = (slice(ys.min(), ys.max() + 1), slice(xs.min(), xs.max() + 1))
im = Image.fromarray(np.dstack([a, fg * 255]).astype(np.uint8)[sl])
im.thumbnail((480, 480), Image.LANCZOS)
im.save(ARTE / 'sprites' / 'beso.png')
print('beso', im.size)
