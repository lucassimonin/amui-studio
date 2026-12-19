#!/usr/bin/env python3
"""
Photos de profil : le « ä » d'amuï, en trois fonds, plus une planche de choix.

    python3 marketing/instagram/avatar.py

Instagram affiche l'avatar **en rond** et le plus souvent minuscule (32 px à côté
d'un commentaire). Le signe est donc dessiné grand, centré dans le cercle, sans
rien dans les angles : seul compte ce qui survit au recadrage rond.

Produit dans `profil/` : avatar-noir.png, avatar-rouge.png, avatar-papier.png
(1080 × 1080) et `avatar-choix.png`, qui montre les trois en rond, en grand et
en tout petit, pour trancher dans les conditions réelles.
"""
import pathlib, subprocess, sys, tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from generer import capture  # noqa: E402  (prend une taille de fenêtre)

ICI = pathlib.Path(__file__).resolve().parent
PROFIL = ICI / 'profil'

ENCRE, PAPIER, ACCENT = '#0B0B0B', '#F2EFE9', '#E11D48'

# (nom, fond, lettre, points)
VARIANTES = [
    ('noir', ENCRE, PAPIER, ACCENT),
    ('rouge', ACCENT, '#FFFFFF', ENCRE),
    ('papier', PAPIER, ENCRE, ACCENT),
]

AVATAR = """<!DOCTYPE html><html lang="fr"><head><meta charset="UTF-8">
<link href="https://fonts.googleapis.com/css2?family=Lexend:wght@900&display=swap" rel="stylesheet">
<style>*{margin:0;padding:0}body{width:1080px;height:1080px}</style></head><body>
<svg width="1080" height="1080" viewBox="0 0 512 512" xmlns="http://www.w3.org/2000/svg">
  <rect width="512" height="512" fill="%(fond)s"/>
  <circle cx="212" cy="132" r="33" fill="%(points)s"/>
  <circle cx="300" cy="132" r="33" fill="%(points)s"/>
  <text x="256" y="404" text-anchor="middle" font-family="Lexend" font-weight="900"
        font-size="400" fill="%(lettre)s">a</text>
</svg></body></html>"""

# Planche de choix : les trois avatars en rond, en grand puis en tout petit
CHOIX = """<!DOCTYPE html><html lang="fr"><head><meta charset="UTF-8">
<style>
 *{margin:0;padding:0;box-sizing:border-box}
 body{width:1200px;height:620px;background:#FFFFFF;color:#111;
      font-family:-apple-system,system-ui,sans-serif;display:flex;
      align-items:center;justify-content:center;gap:90px}
 .col{text-align:center}
 .rond{width:260px;height:260px;border-radius:999px;overflow:hidden;
       box-shadow:0 0 0 2px rgba(0,0,0,.12)}
 .rond img{width:100%%;height:100%%}
 .mini{display:flex;align-items:center;gap:16px;justify-content:center;margin-top:34px}
 .mini span{width:56px;height:56px;border-radius:999px;overflow:hidden;display:block;
            box-shadow:0 0 0 1px rgba(0,0,0,.12)}
 .mini b{width:32px;height:32px;border-radius:999px;overflow:hidden;display:block;
         box-shadow:0 0 0 1px rgba(0,0,0,.12)}
 .mini img{width:100%%;height:100%%}
 .nom{margin-top:26px;font-size:21px;letter-spacing:.02em;color:#444}
</style></head><body>%(colonnes)s</body></html>"""


def colonne(nom: str, fichier: pathlib.Path) -> str:
    src = f'file://{fichier}'
    return (f'<div class="col"><div class="rond"><img src="{src}"></div>'
            f'<div class="mini"><span><img src="{src}"></span><b><img src="{src}"></b></div>'
            f'<div class="nom">{nom}</div></div>')


if __name__ == '__main__':
    PROFIL.mkdir(parents=True, exist_ok=True)
    travail = pathlib.Path(tempfile.mkdtemp(prefix='amui-avatar-'))
    page = travail / 'avatar.html'

    fichiers = []
    for nom, fond, lettre, points in VARIANTES:
        page.write_text(AVATAR % {'fond': fond, 'lettre': lettre, 'points': points})
        sortie = PROFIL / f'avatar-{nom}.png'
        capture(page, sortie, 1080, 1080)
        fichiers.append((nom, sortie))
        print('·', sortie.name)

    planche = travail / 'choix.html'
    planche.write_text(CHOIX % {'colonnes': ''.join(colonne(n, f) for n, f in fichiers)})
    capture(planche, PROFIL / 'avatar-choix.png', 1200, 620)
    print('Planche de choix :', PROFIL / 'avatar-choix.png')
