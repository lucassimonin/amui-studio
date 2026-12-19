#!/usr/bin/env python3
"""
Kit visuel LinkedIn d'amuï studio : bannières et logos, Page et profil.

    python3 marketing/linkedin/banniere.py

LinkedIn recadre et surcharge les bannières : le logo de la Page et la photo du
profil viennent se poser **par-dessus le bas-gauche** de l'image. Les deux
bannières sont donc composées avec ce coin laissé vide, et le texte à droite.
Les deux planches `apercu-*.jpg` montrent le résultat tel qu'il s'affichera,
logo compris : c'est là-dessus qu'il faut juger, pas sur l'image nue.

Produit dans `page/` et `profil/` :
  page/banniere-page.png        2256 × 382  (2 × le 1128 × 191 demandé)
  page/logo-{noir,rouge,papier}.png  1080 × 1080, cadré pour un carré arrondi
  profil/banniere-profil.png    3168 × 792  (2 × le 1584 × 396 demandé)
  apercu-page.jpg, apercu-profil.jpg
"""
import pathlib, subprocess, sys, tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'instagram'))
from generer import capture  # noqa: E402  (Chrome headless, prend une taille de fenêtre)

ICI = pathlib.Path(__file__).resolve().parent
PAGE = ICI / 'page'
PROFIL = ICI / 'profil'
EVENT = ICI / 'event'

ENCRE, PAPIER, ACCENT = '#0B0B0B', '#F2EFE9', '#E11D48'
# La charte d'amuï event, relevée sur ses propres fichiers : crème et noir.
CREME, NOIR = '#FCF9F2', '#111111'   # crème relevé au pixel sur leurs affiches

POLICES = ('<link href="https://fonts.googleapis.com/css2?'
           'family=Lexend:wght@400;900&family=Inter:wght@400&'
           'family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">')

# Le tréma dessiné comme sur le site : un « ı » surmonté de deux points
TREMA = ('<span class="trema">ı<span class="points"><i></i><i></i></span></span>')

COMMUN = """
 *{margin:0;padding:0;box-sizing:border-box}
 body{background:%(E)s;color:%(P)s;font-family:Lexend,sans-serif;overflow:hidden;position:relative}
 /* Le filet rouge, comme en tête de chaque post Instagram */
 .filet{position:absolute;top:0;left:0;right:0;height:%(filet)spx;background:%(A)s;z-index:2}
 .texte{position:absolute;z-index:2}
 .phrase{font-weight:900;letter-spacing:-.035em;line-height:1.05}
 .pt{color:%(A)s}
 .ligne{font-family:"JetBrains Mono",monospace;text-transform:uppercase;
        color:rgba(242,239,233,.62)}
 /* Le logotype en contour, débordant par la droite : la marque sans concurrencer
    le logo que LinkedIn pose à gauche */
 .marque{position:absolute;color:transparent;font-weight:900;letter-spacing:-.06em;
         line-height:.8;white-space:nowrap;z-index:1}
 .trema{position:relative;display:inline-block}
 .points{position:absolute;left:.161em;top:.04em;display:flex;gap:.06em;transform:translateX(-50%%)}
 .points i{display:block;width:.145em;height:.145em;border-radius:999px;background:%(A)s}
"""


def page_html() -> str:
    """Couverture de la Page entreprise — 2256 × 382 (ratio 1128 × 191)."""
    style = COMMUN % {'E': ENCRE, 'P': PAPIER, 'A': ACCENT, 'filet': 18} + """
 body{width:2256px;height:382px}
 .texte{left:620px;top:50%;transform:translateY(-50%)}
 .phrase{font-size:82px}
 .ligne{font-size:30px;letter-spacing:.16em;margin-top:26px}
 .marque{right:-200px;top:50%;transform:translateY(-50%);font-size:620px;
         -webkit-text-stroke:11px rgba(242,239,233,.22)}
 /* Le logotype est volontairement rogné : ses points sortiraient du cadre en
    laissant une tache rouge isolée, on les retire de ce filigrane-là. */
 .marque .points{display:none}
"""
    return f"""<!DOCTYPE html><html lang="fr"><head><meta charset="UTF-8">{POLICES}
<style>{style}</style></head><body>
 <div class="filet"></div>
 <div class="marque">amu{TREMA}</div>
 <div class="texte">
   <div class="phrase">Sites web &amp; applications<br>sur mesure<span class="pt">.</span></div>
   <div class="ligne">Livrés en ligne, pas en maquette · amui.fr</div>
 </div>
</body></html>"""


def profil_html() -> str:
    """Fond du profil personnel — 3168 × 792 (ratio 1584 × 396)."""
    style = COMMUN % {'E': ENCRE, 'P': PAPIER, 'A': ACCENT, 'filet': 22} + """
 body{width:3168px;height:792px}
 .texte{left:880px;top:50%;transform:translateY(-50%)}
 .phrase{font-size:140px}
 .ligne{font-size:40px;letter-spacing:.18em;margin-top:40px}
 .marque{right:-280px;top:50%;transform:translateY(-50%);font-size:1120px;
         -webkit-text-stroke:16px rgba(242,239,233,.18)}
 .marque .points{display:none}
"""
    return f"""<!DOCTYPE html><html lang="fr"><head><meta charset="UTF-8">{POLICES}
<style>{style}</style></head><body>
 <div class="filet"></div>
 <div class="marque">amu{TREMA}</div>
 <div class="texte">
   <div class="phrase">Je dessine, je développe,<br>et je mets en ligne<span class="pt">.</span></div>
   <div class="ligne">Fondateur · amuï studio · Montpellier</div>
 </div>
</body></html>"""


def event_html() -> str:
    """Couverture de la Page amuï event — 2256 × 382.

    amuï event a sa propre charte, antérieure à celle du studio : fond crème,
    noir, un logotype gras et un sous-titre en capitales très étroites, avec
    des dessins au trait (feu d'artifice, verre à cocktail). On ne lui applique
    donc pas la typographie du studio : la bannière est composée **avec ses
    propres éléments**, repris du dossier « AMUI event logo ».

    Oswald tient lieu du condensé de la charte — on n'a pas le fichier de la
    fonte d'origine, mais la couleur de gris est la même.
    """
    feu = EVENT / 'affiches' / 'feu-artifice.png'
    return f"""<!DOCTYPE html><html lang="fr"><head><meta charset="UTF-8">
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@300;500&display=swap" rel="stylesheet">
<style>
 *{{margin:0;padding:0;box-sizing:border-box}}
 body{{width:2256px;height:382px;background:{CREME};color:{NOIR};overflow:hidden;
      position:relative;font-family:Oswald,sans-serif}}
 .filet{{position:absolute;top:0;left:0;right:0;height:14px;background:{NOIR}}}
 /* Les 560 px de gauche restent vides : LinkedIn y pose le logo de la Page. */
 .texte{{position:absolute;left:620px;top:50%;transform:translateY(-50%);z-index:2}}
 .phrase{{font-weight:500;font-size:92px;line-height:1.02;letter-spacing:.012em;
         text-transform:uppercase}}
 .ligne{{font-weight:300;font-size:30px;letter-spacing:.3em;margin-top:26px;
        text-transform:uppercase;color:rgba(17,17,17,.62)}}
 .feu{{position:absolute;right:90px;top:50%;transform:translateY(-54%);height:300px}}
</style></head><body>
 <div class="filet"></div>
 <img class="feu" src="file://{feu}">
 <div class="texte">
   <div class="phrase">Dénicheur de lieux,<br>créateur d'instants.</div>
   <div class="ligne">Montpellier · Sud de la France</div>
 </div>
</body></html>"""


# Logo de la Page : LinkedIn l'affiche en carré arrondi (pas en rond comme Instagram),
# le signe peut donc occuper plus de place sans risquer d'être rogné dans les angles.
LOGO = """<!DOCTYPE html><html lang="fr"><head><meta charset="UTF-8">
<link href="https://fonts.googleapis.com/css2?family=Lexend:wght@900&display=swap" rel="stylesheet">
<style>*{margin:0;padding:0}body{width:1080px;height:1080px}</style></head><body>
<svg width="1080" height="1080" viewBox="0 0 512 512" xmlns="http://www.w3.org/2000/svg">
  <rect width="512" height="512" fill="%(fond)s"/>
  <circle cx="206" cy="118" r="36" fill="%(points)s"/>
  <circle cx="306" cy="118" r="36" fill="%(points)s"/>
  <text x="256" y="420" text-anchor="middle" font-family="Lexend" font-weight="900"
        font-size="440" fill="%(lettre)s">a</text>
</svg></body></html>"""

VARIANTES = [
    ('noir', ENCRE, PAPIER, ACCENT),
    ('rouge', ACCENT, '#FFFFFF', ENCRE),
    ('papier', PAPIER, ENCRE, ACCENT),
]

# Aperçus : la bannière telle que LinkedIn l'affiche, avec le logo par-dessus.
APERCU = """<!DOCTYPE html><html lang="fr"><head><meta charset="UTF-8">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
<style>
 *{margin:0;padding:0;box-sizing:border-box}
 body{width:1200px;height:%(h)spx;background:#F4F2EE;font-family:Inter,sans-serif;
      display:flex;align-items:center;justify-content:center;color:#1a1a1a}
 .carte{width:1128px;background:#fff;border-radius:10px;overflow:hidden;
        box-shadow:0 1px 3px rgba(0,0,0,.18)}
 .banniere{width:100%%;display:block}
 .corps{padding:0 24px 24px;position:relative}
 .vignette{position:absolute;left:24px;top:%(top)spx;overflow:hidden;background:#fff;
           width:%(taille)spx;height:%(taille)spx;border-radius:%(rayon)s;
           border:4px solid #fff;box-shadow:0 1px 4px rgba(0,0,0,.2)}
 .vignette img{width:100%%;height:100%%;display:block}
 .infos{padding-top:%(creux)spx}
 h1{font-size:28px;font-weight:700;letter-spacing:-.01em}
 .slogan{font-size:17px;margin-top:6px;line-height:1.4}
 .meta{font-size:14px;color:#666;margin-top:10px}
 .boutons{display:flex;gap:8px;margin-top:16px}
 .b1{background:#0a66c2;color:#fff;border-radius:999px;padding:7px 18px;font-size:15px;font-weight:600}
 .b2{border:1px solid #0a66c2;color:#0a66c2;border-radius:999px;padding:6px 18px;font-size:15px;font-weight:600}
 .note{position:absolute;left:0;right:0;bottom:14px;text-align:center;font-size:13px;color:#8a8a8a}
</style></head><body>
 <div class="carte">
   <img class="banniere" src="file://%(banniere)s">
   <div class="corps">
     <div class="vignette"><img src="file://%(vignette)s"></div>
     <div class="infos">
       <h1>%(nom)s</h1>
       <div class="slogan">%(slogan)s</div>
       <div class="meta">%(meta)s</div>
       <div class="boutons"><span class="b1">%(bouton)s</span><span class="b2">Partager</span></div>
     </div>
   </div>
 </div>
 <div class="note">%(note)s</div>
</body></html>"""


def apercu(sortie: pathlib.Path, banniere: pathlib.Path, vignette: pathlib.Path, **champs) -> None:
    travail = pathlib.Path(tempfile.mkdtemp(prefix='amui-li-'))
    page = travail / 'apercu.html'
    page.write_text(APERCU % dict(banniere=banniere, vignette=vignette, **champs))
    png = travail / 'apercu.png'
    capture(page, png, 1200, champs['h'])
    subprocess.run(['php', '-r',
        f'$s=imagecreatefrompng("{png}");imagejpeg($s,"{sortie}",90);'], check=True)


if __name__ == '__main__':
    PAGE.mkdir(parents=True, exist_ok=True)
    PROFIL.mkdir(parents=True, exist_ok=True)
    travail = pathlib.Path(tempfile.mkdtemp(prefix='amui-li-'))
    doc = travail / 'page.html'

    for nom, fond, lettre, points in VARIANTES:
        doc.write_text(LOGO % {'fond': fond, 'lettre': lettre, 'points': points})
        capture(doc, PAGE / f'logo-{nom}.png', 1080, 1080)
        print('·', f'logo-{nom}.png')

    doc.write_text(page_html())
    capture(doc, PAGE / 'banniere-page.png', 2256, 382)
    print('·', 'banniere-page.png')

    doc.write_text(profil_html())
    capture(doc, PROFIL / 'banniere-profil.png', 3168, 792)
    print('·', 'banniere-profil.png')

    # Seconde Page : amuï event, l'activité événementielle (amui.fr)
    EVENT.mkdir(parents=True, exist_ok=True)
    doc.write_text(event_html())
    capture(doc, EVENT / 'banniere-event.png', 2256, 382)
    print('·', 'banniere-event.png')

    apercu(ICI / 'apercu-page.jpg', PAGE / 'banniere-page.png', PAGE / 'logo-rouge.png',
           h=480, top=-60, taille=140, rayon='12px', creux=96,
           nom='amuï studio', bouton='Nous contacter',
           slogan='Sites web &amp; applications sur mesure. Press kit, vitrine, app iOS, outil métier.',
           meta='Services et conseil en informatique · La Grande-Motte, Occitanie · 14 abonnés',
           note='Page entreprise — le logo recouvre le bas-gauche de la bannière, laissé vide pour lui.')

    apercu(ICI / 'apercu-profil.jpg', PROFIL / 'banniere-profil.png', PAGE / 'logo-noir.png',
           h=560, top=-80, taille=160, rayon='999px', creux=96,
           nom='Noa Madar', bouton='Suivre',
           slogan='Je conçois et développe des sites et des applications sur mesure — '
                  'du press kit à l’outil métier. Fondateur d’amuï studio.',
           meta='La Grande-Motte, Occitanie, France · amui.fr',
           note='Profil personnel — la photo est ronde et mord sur la bannière : '
                'ici le logo en attendant une vraie photo.')

    # Le logo de la Page event est son propre monogramme, découpé de a.png.
    apercu(ICI / 'apercu-event.jpg', EVENT / 'banniere-event.png', EVENT / 'logo-event.png',
           h=480, top=-60, taille=140, rayon='12px', creux=96,
           nom='amuï event', bouton='Nous contacter',
           slogan='Dénicheur de lieux, créateur d’instants. Recherche de lieux exclusifs, '
                  'direction artistique et coordination technique.',
           meta='Services événementiels · Montpellier, Occitanie',
           note='Page amuï event — sa charte à elle : crème, noir, ses propres dessins.')
    print('Aperçus :', ICI / 'apercu-page.jpg', ICI / 'apercu-profil.jpg',
          ICI / 'apercu-event.jpg')
