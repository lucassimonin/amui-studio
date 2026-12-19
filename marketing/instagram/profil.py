#!/usr/bin/env python3
"""Couvertures des stories à la une.

    (La photo de profil est générée par avatar.py.)

    python3 marketing/instagram/profil.py
"""
import pathlib, tempfile
from generer import capture, ICI

PROFIL = ICI / 'profil'

COUVERTURE = """<!DOCTYPE html><html lang="fr"><head><meta charset="UTF-8">
<link href="https://fonts.googleapis.com/css2?family=Lexend:wght@900&family=JetBrains+Mono:wght@500&display=swap" rel="stylesheet">
<style>
 *{margin:0;padding:0;box-sizing:border-box}
 body{width:1080px;height:1920px;background:#000;color:#fff;display:flex;align-items:center;
      justify-content:center;font-family:Lexend,sans-serif}
 .bloc{text-align:center}
 .mot{font-size:150px;font-weight:900;letter-spacing:-.06em;line-height:.8}
 .trema{position:relative;display:inline-block}
 .points{position:absolute;left:.161em;top:.02em;display:flex;gap:.06em;transform:translateX(-50%%)}
 .points i{display:block;width:.145em;height:.145em;border-radius:999px;background:#E11D48}
 .titre{font-family:"JetBrains Mono",monospace;font-size:38px;letter-spacing:.18em;
        text-transform:uppercase;color:#E11D48;margin-top:46px}
</style></head><body>
 <div class="bloc">
   <div class="mot">amu<span class="trema">ı<span class="points"><i></i><i></i></span></span></div>
   <div class="titre">%(titre)s</div>
 </div>
</body></html>"""

COUVERTURES = [
    ('projets', 'Projets'),
    ('formules', 'Formules'),
    ('coulisses', 'Coulisses'),
    ('contact', 'Contact'),
]

if __name__ == '__main__':
    PROFIL.mkdir(parents=True, exist_ok=True)
    page = pathlib.Path(tempfile.mkdtemp(prefix='amui-insta-')) / 'page.html'

    for nom, titre in COUVERTURES:
        page.write_text(COUVERTURE % {'titre': titre})
        capture(page, PROFIL / f'couverture-{nom}.png', 1080, 1920)

    page.unlink(missing_ok=True)
    print('Couvertures dans', PROFIL)
