#!/usr/bin/env python3
"""Photo de profil (le « ä ») et couvertures des stories à la une.

    python3 marketing/instagram/profil.py
"""
import pathlib, tempfile
from generer import capture, ICI

PROFIL = ICI / 'profil'

PHOTO = """<!DOCTYPE html><html lang="fr"><head><meta charset="UTF-8">
<link href="https://fonts.googleapis.com/css2?family=Lexend:wght@900&display=swap" rel="stylesheet">
<style>*{margin:0;padding:0}body{width:1080px;height:1080px}</style></head><body>
<svg width="1080" height="1080" viewBox="0 0 512 512" xmlns="http://www.w3.org/2000/svg">
  <rect width="512" height="512" fill="#000000"/>
  <circle cx="218" cy="145" r="27" fill="#E11D48"/>
  <circle cx="294" cy="145" r="27" fill="#E11D48"/>
  <text x="147.3" y="391" font-family="Lexend" font-weight="900" font-size="340" fill="#FFFFFF">a</text>
</svg></body></html>"""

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

    page.write_text(PHOTO)
    capture(page, PROFIL / 'photo-profil.png', 1080, 1080)

    for nom, titre in COUVERTURES:
        page.write_text(COUVERTURE % {'titre': titre})
        capture(page, PROFIL / f'couverture-{nom}.png', 1080, 1920)

    page.unlink(missing_ok=True)
    print('Profil et couvertures dans', PROFIL)
