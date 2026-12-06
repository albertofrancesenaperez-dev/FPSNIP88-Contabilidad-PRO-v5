"""Genera el icono de la app y la pantalla de inicio y los copia en android/app/src/main/res.
Usa logo.jpg si existe en el repositorio; si no, usa icon-foreground.png."""
import os, sys
import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
RES = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'android', 'app', 'src', 'main', 'res')

def load_emblem():
    for name in ('logo.jpg', 'logo.png'):
        p = os.path.join(HERE, name)
        if os.path.exists(p):
            im = Image.open(p).convert('RGB'); a = np.array(im)
            m = a.min(axis=2) < 200
            ys, xs = np.where(m[:int(a.shape[0] * 0.6)])   # solo el escudo, sin el texto
            break
    else:
        im = Image.open(os.path.join(HERE, 'icon-foreground.png')).convert('RGBA')
        a = np.array(im)
        m = a[:, :, 3] > 20
        ys, xs = np.where(m)
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    r = max(x1 - x0, y1 - y0) / 2 + 4
    em = im.crop((int(cx - r), int(cy - r), int(cx + r), int(cy + r))).convert('RGBA')
    # fondo blanco bajo el escudo y recorte circular
    white = Image.new('RGBA', em.size, (255, 255, 255, 255))
    em = Image.alpha_composite(white, em)
    mask = Image.new('L', em.size, 0)
    ImageDraw.Draw(mask).ellipse((0, 0, em.size[0] - 1, em.size[1] - 1), fill=255)
    em.putalpha(mask)
    return em

emblem = load_emblem()
fit = lambda img, s: img.resize((s, s), Image.LANCZOS)

for d, px in {'mdpi': 48, 'hdpi': 72, 'xhdpi': 96, 'xxhdpi': 144, 'xxxhdpi': 192}.items():
    folder = os.path.join(RES, f'mipmap-{d}'); os.makedirs(folder, exist_ok=True)
    # icono cuadrado (Android antiguo)
    sq = Image.new('RGBA', (px, px), (255, 255, 255, 255)); s = int(px * 0.90)
    sq.alpha_composite(fit(emblem, s), ((px - s) // 2, (px - s) // 2))
    sq.convert('RGB').save(os.path.join(folder, 'ic_launcher.png'))
    # icono redondo
    rd = Image.new('RGBA', (px, px), (0, 0, 0, 0)); s = int(px * 0.96)
    rd.alpha_composite(fit(emblem, s), ((px - s) // 2, (px - s) // 2))
    rd.save(os.path.join(folder, 'ic_launcher_round.png'))
    # primer plano adaptativo (lienzo de 108dp; el escudo ocupa el 60 %)
    f = int(px * 108 / 48); fg = Image.new('RGBA', (f, f), (0, 0, 0, 0)); s = int(f * 0.60)
    fg.alpha_composite(fit(emblem, s), ((f - s) // 2, (f - s) // 2))
    fg.save(os.path.join(folder, 'ic_launcher_foreground.png'))

# Pantalla de inicio del sistema: fondo blanco liso (el logo animado se muestra dentro de la app, bien redondo)
n = 0
for root, _, files in os.walk(RES):
    for fn in files:
        if fn == 'splash.png':
            p = os.path.join(root, fn); w, h = Image.open(p).size
            Image.new('RGB', (w, h), 'white').save(p); n += 1
print('Iconos listos. Pantallas de inicio reemplazadas:', n)
