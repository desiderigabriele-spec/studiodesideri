# Estrae le linee a matita del disegno sul foglio (primo fotogramma del filmato) e le salva come PNG luminosi
# trasparenti, pronti per l'effetto «il progetto si accende e vola sul terreno». Due pezzi: facciata e pianta.
# I due fotogrammi si tirano fuori dal nostro filmato, per esempio:
#   ffmpeg -i ../film/presentazione-orizzontale-v4-h264.mp4 -frames:v 1 f0-orizzontale.png
#   ffmpeg -i ../film/presentazione-verticale-v4-h264.mp4 -frames:v 1 f0-verticale.png
# Le immagini finiscono in ../img/, le misure in linee.json.
import numpy as np, json
from PIL import Image, ImageFilter
PEZZI = {   # orientamento: {pezzo: (x0, y0, x1, y1)} in pixel del fotogramma
  'orizzontale': {'facciata': (722, 662, 1178, 850), 'pianta': (722, 852, 1182, 1052)},
  'verticale':   {'facciata': (362, 1166, 770, 1372), 'pianta': (362, 1376, 770, 1732)},
}
out = {}
for o, pezzi in PEZZI.items():
    im = Image.open(f'f0-{o}.png').convert('L')
    fondo = im.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(6))   # il bianco della carta, lì intorno
    a = np.asarray(im, float); f = np.asarray(fondo, float)
    scuro = np.clip((f - a - 14) / 60, 0, 1)        # quanto è più scuro della carta intorno: la matita
    carta = (f > 170)                                # solo sopra il foglio, non sulle mani o sul prato
    m = scuro * carta
    out[o] = {}
    for p, (x0, y0, x1, y1) in pezzi.items():
        al = (m[y0:y1, x0:x1] ** .7 * 255).astype('uint8')
        rgba = np.zeros((y1 - y0, x1 - x0, 4), 'uint8'); rgba[..., 0] = 255; rgba[..., 1] = 236; rgba[..., 2] = 205; rgba[..., 3] = al
        Image.fromarray(rgba).save(f'../img/linee-{o}-{p}.png', optimize=True)
        out[o][p] = [x0, y0, x1 - x0, y1 - y0]
json.dump(out, open('linee.json', 'w'))
print(out)
