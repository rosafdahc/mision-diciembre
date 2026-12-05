"""Recorta los 6 iconos de la tienda (arte/26_tienda.jpg) -> arte/sprites/item_*.png"""
from pathlib import Path
from PIL import Image
A = Path(__file__).resolve().parent.parent / 'arte'
im = Image.open(A / '26_tienda.jpg')
names = ['vida', 'tiempo', 'pista', 'escudo', 'cafe', 'doble']
cx, cy, h = [282, 705, 1125], [205, 520], 62
for i, n in enumerate(names):
    x, y = cx[i % 3], cy[i // 3]
    im.crop((x - h, y - h, x + h, y + h)).resize((96, 96), Image.LANCZOS).save(A / 'sprites' / f'item_{n}.png')
