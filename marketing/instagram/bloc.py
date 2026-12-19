#!/usr/bin/env python3
"""
Le bloc de base du profil Instagram : six posts, deux rangées de trois.

    python3 marketing/instagram/bloc.py

Les six cases ont exactement la même architecture — étiquette, phrase, puis la
capture du projet à fond perdu en bas. Même fond, même rouge, même découpe :
posées côte à côte sur le profil elles se lisent comme une seule affiche, et
chacune tient debout toute seule dans le fil.

En haut les sites, en bas les applications. Chaque promesse est adossée à un
projet réellement livré, capture à l'appui. Format 1080 × 1440 (3:4).
"""
import pathlib, subprocess, sys, tempfile, time

RACINE = pathlib.Path(__file__).resolve().parents[2]
ICI = pathlib.Path(__file__).resolve().parent
SORTIE = ICI / 'posts'
PROJETS = RACINE / 'public/images/projets'
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'

COL, LIG = 1080, 1440
LARGEUR, HAUTEUR = COL * 3, LIG * 2

ENCRE, PAPIER, ACCENT = '#0B0B0B', '#F2EFE9', '#E11D48'

# Ordre de lecture du profil : rangée du haut (les sites), puis du bas (les applications).
CASES = [
    dict(label='Press kit',
         phrase='Ton dossier<br>de presse,<br>en ligne<span class="pt">.</span>',
         sous='Bio, photos, dates, booking. Une page à envoyer, un PDF à joindre.',
         projet='LUCAT1', detail='Press kit + site d’artiste', url='lucat1.netlify.app',
         image='lucat1.webp', fichier='lucat1',
         legende="""Ton dossier de presse, en ligne.
Bio, photos, dates, contact booking : une page à envoyer aux programmateurs, un PDF à
joindre au mail. À jour en deux clics, lisible sur un téléphone.
lucat1.netlify.app
#presskit #dj #booking #musique #siteartiste"""),
    dict(label='Site vitrine',
         phrase='Un site qui<br>donne envie<br>de pousser<br>la porte<span class="pt">.</span>',
         sous='Photos, horaires, carte, itinéraire. Trouvé sur Google, lisible au téléphone.',
         projet='Chez Marcel', detail='Restaurant · Palavas', url='chezmarcel-palavas.fr',
         image='chez-marcel.webp', fichier='chez-marcel',
         legende="""Un site qui donne envie de pousser la porte.
Photos, horaires, carte, itinéraire : Chez Marcel se trouve sur Google et se lit au
téléphone, en français comme en anglais. L'équipe modifie tout elle-même.
chezmarcel-palavas.fr
#siteinternet #restaurant #palavas #commercelocal #webdesign"""),
    dict(label='Carte & horaires',
         phrase='La carte<br>à jour,<br>sans refaire<br>le site<span class="pt">.</span>',
         sous='Tu changes la carte depuis ton téléphone, le site suit.',
         projet='Bivouak Café', detail='Café · Marché du Lez', url='bivouakcafe.fr',
         image='bivouak.webp', fichier='bivouak-cafe',
         legende="""La carte à jour, sans refaire le site.
Au Bivouak, la carte change avec la saison : elle se modifie depuis un téléphone, en deux
minutes, et le site suit. Pas de devis à chaque plat qui bouge.
bivouakcafe.fr
#siteinternet #restaurant #montpellier #marchedulez #webdesign"""),
    dict(label='Application iOS',
         phrase='Ton app sur<br>l’App Store,<br>du code<br>à la fiche<span class="pt">.</span>',
         sous='Développement, captures, fiche, mises à jour. Tu valides, je publie.',
         projet='Prout Box', detail='Party game · sortie en 2026', url='proutbox.com',
         image='proutbox.webp', fichier='prout-box',
         legende="""Ton app sur l'App Store, du code à la fiche.
Prout Box est sortie en 2026 : développement, captures, fiche App Store, mises à jour.
Tu valides, je publie. Et je reste là pour les versions suivantes.
proutbox.com
#applicationios #appstore #developpementmobile #indiedev #montpellier"""),
    dict(label='Application web',
         phrase='Un outil que<br>ton équipe<br>ouvre tous<br>les jours<span class="pt">.</span>',
         sous='Comptes, droits, données partagées en direct. Rien à installer.',
         projet='Oplaa', detail='Planning d’équipe', url='oplaa.pro',
         image='oplaa.webp', fichier='oplaa',
         legende="""Un outil que ton équipe ouvre tous les jours.
Les responsables créent le planning, chaque employé consulte le sien. Comptes, droits,
données partagées en direct — rien à installer, ça s'ouvre dans le navigateur.
oplaa.pro
#applicationweb #planning #restauration #hotellerie #outilmetier"""),
    dict(label='Outil métier',
         phrase='Tes stocks<br>tenus<br>sans tableur<span class="pt">.</span>',
         sous='Entrées, sorties, alertes de seuil. Construit avec ceux qui s’en servent.',
         projet='RestoStock', detail='Gestion de stock · restauration', url='restostock.fr',
         image='restostock.webp', fichier='restostock',
         legende="""Tes stocks tenus sans tableur.
Entrées, sorties, alertes de seuil : RestoStock dit à un restaurant ce que chaque plat lui
coûte, et ce qu'il lui reste. Construit avec ceux qui s'en servent tous les jours.
restostock.fr
#outilmetier #restauration #applicationweb #gestiondestock #montpellier"""),
]

STYLE = """
 *{margin:0;padding:0;box-sizing:border-box}
 body{width:%(L)spx;height:%(H)spx;overflow:hidden;font-family:Lexend,sans-serif;background:%(E)s}
 .grille{display:grid;grid-template-columns:repeat(3,%(C)spx);grid-template-rows:repeat(2,%(R)spx)}
 .case{position:relative;background:%(E)s;color:%(P)s;overflow:hidden;
       display:flex;flex-direction:column}
 /* Le même filet rouge en haut de chaque case : d'une case à l'autre il se poursuit */
 .case::before{content:'';position:absolute;top:0;left:0;width:100%%;height:12px;background:%(A)s}
 .texte{padding:84px 84px 0}
 .entete{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:56px}
 .etiquette{font-family:"JetBrains Mono",monospace;font-size:30px;letter-spacing:.16em;
            text-transform:uppercase;color:%(A)s}
 .marque{font-size:38px;font-weight:900;letter-spacing:-.02em;color:rgba(242,239,233,.55)}
 .phrase{font-size:94px;font-weight:900;line-height:1.04;letter-spacing:-.035em}
 .pt{color:%(A)s}
 .sous{margin-top:32px;font-family:Inter,sans-serif;font-size:36px;line-height:1.42;
       color:rgba(242,239,233,.6)}
 /* La capture occupe tout le bas : plus de vide, et la preuve saute aux yeux */
 .preuve{margin-top:auto;position:relative;height:620px}
 .preuve img{width:100%%;height:100%%;object-fit:cover;object-position:top}
 .voile{position:absolute;inset:0;
        background:linear-gradient(%(E)s 0%%,rgba(11,11,11,.22) 26%%,rgba(11,11,11,.9) 80%%,%(E)s)}
 .legende{position:absolute;left:84px;right:84px;bottom:72px}
 .nom{font-size:62px;font-weight:900;letter-spacing:-.025em}
 .detail{font-family:Inter,sans-serif;font-size:30px;color:rgba(242,239,233,.66);margin-top:6px}
 .url{font-family:"JetBrains Mono",monospace;font-size:28px;letter-spacing:.06em;
      color:%(A)s;margin-top:16px}
 /* Le logotype géant passe par-dessus les six cases : c'est lui qui fait l'affiche.
    En contour plutôt qu'en aplat, chaque fragment reste une forme nette dans le fil. */
 .traverse{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;
           pointer-events:none;z-index:3}
 .traverse .mot{font-size:1240px;font-weight:900;letter-spacing:-.06em;line-height:.8;
                white-space:nowrap;color:transparent;
                -webkit-text-stroke:14px rgba(242,239,233,.45)}
 .traverse .points i{width:.145em;height:.145em;background:%(A)s;
                     box-shadow:0 0 0 14px rgba(11,11,11,.55)}
 .trema{position:relative;display:inline-block}
 .points{position:absolute;left:.161em;top:.04em;display:flex;gap:.06em;transform:translateX(-50%%)}
 .points i{display:block;width:.145em;height:.145em;border-radius:999px;background:%(A)s}
""" % {'L': LARGEUR, 'H': HAUTEUR, 'C': COL, 'R': LIG, 'E': ENCRE, 'P': PAPIER, 'A': ACCENT}

MARQUE = ('<span class="marque">amu<span class="trema">ı'
          '<span class="points"><i></i><i></i></span></span></span>')


def affiche() -> str:
    cases = []
    for c in CASES:
        cases.append(
            '<div class="case">'
            '<div class="texte">'
            f'<div class="entete"><span class="etiquette">{c["label"]}</span>{MARQUE}</div>'
            f'<div class="phrase">{c["phrase"]}</div>'
            f'<div class="sous">{c["sous"]}</div>'
            '</div>'
            '<div class="preuve">'
            f'<img src="file://{PROJETS}/{c["image"]}">'
            '<div class="voile"></div>'
            f'<div class="legende"><div class="nom">{c["projet"]}</div>'
            f'<div class="detail">{c["detail"]}</div>'
            f'<div class="url">{c["url"]}</div></div>'
            '</div></div>')
    return f"""<!DOCTYPE html><html lang="fr"><head><meta charset="UTF-8">
<link href="https://fonts.googleapis.com/css2?family=Lexend:wght@400;900&family=Inter:wght@400&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>{STYLE}</style></head><body>
 <div class="grille">{''.join(cases)}</div>
 <div class="traverse"><div class="mot">amu<span class="trema">ı<span class="points"><i></i><i></i></span></span></div></div>
</body></html>"""


def capture(html: pathlib.Path, sortie: pathlib.Path) -> None:
    sortie.unlink(missing_ok=True)
    proc = subprocess.Popen([
        CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars',
        '--allow-file-access-from-files', f'--user-data-dir={tempfile.mkdtemp(prefix="amui-bloc-")}',
        '--force-device-scale-factor=1', f'--window-size={LARGEUR},{HAUTEUR}',
        '--virtual-time-budget=12000', f'--screenshot={sortie}', f'file://{html}',
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(90):
        if proc.poll() is not None:
            break
        time.sleep(1)
    proc.kill()
    if not sortie.exists():
        sys.exit('Capture impossible.')


def decouper(source: pathlib.Path) -> None:
    """Découpe l'affiche en six vignettes, nommées dans l'ordre de publication.

    Instagram place le dernier post publié en haut à gauche : on publie donc
    la case en bas à droite en premier, et celle du haut à gauche en dernier.
    """
    SORTIE.mkdir(parents=True, exist_ok=True)
    for ancien in SORTIE.glob('*.png'):
        ancien.unlink()
    php = [f'$src = imagecreatefrompng("{source}");']
    for rang, case in enumerate(reversed(CASES), start=1):
        position = len(CASES) - rang
        x, y = (position % 3) * COL, (position // 3) * LIG
        nom = f'{rang}-{case["fichier"]}.png'
        php += [
            f'$out = imagecreatetruecolor({COL}, {LIG});',
            f'imagecopy($out, $src, 0, 0, {x}, {y}, {COL}, {LIG});',
            f'imagepng($out, "{SORTIE}/{nom}", 9);',
        ]
    subprocess.run(['php', '-r', ' '.join(php)], check=True)


def legendes() -> None:
    """Écrit les légendes à côté des images : le dossier se suffit à lui-même."""
    lignes = [
        '# Les six posts, dans l’ordre de publication',
        '',
        'Publier dans l’ordre des numéros, les six à la suite, sans rien intercaler :',
        'Instagram remonte le dernier post en haut à gauche, et le logotype ne se',
        'raccorderait plus. Garder le format d’origine (3:4) à l’écran de recadrage.',
        '',
        '## La bio du profil',
        '',
        '```',
        'Sites web & applications sur mesure.',
        'Press kit · vitrine · app iOS · outil métier',
        'Livrés en ligne, pas en maquette.',
        '📍 Montpellier ⬇️',
        '```',
        '',
    ]
    for rang, case in enumerate(reversed(CASES), start=1):
        lignes += [f'## {rang}. `{rang}-{case["fichier"]}.png` — {case["projet"]}', '',
                   '```', case['legende'], '```', '']
    (SORTIE / 'legendes.md').write_text('\n'.join(lignes))


if __name__ == '__main__':
    travail = pathlib.Path(tempfile.mkdtemp(prefix='amui-bloc-'))
    page = travail / 'bloc.html'
    page.write_text(affiche())
    rendu = travail / 'bloc.png'
    capture(page, rendu)
    decouper(rendu)
    legendes()
    # Aperçu : ce que donnera le haut du profil
    subprocess.run(['php', '-r',
        f'$s=imagecreatefrompng("{rendu}");$o=imagecreatetruecolor(810,720);'
        f'imagecopyresampled($o,$s,0,0,0,0,810,720,{LARGEUR},{HAUTEUR});'
        f'imagejpeg($o,"{SORTIE}/apercu-profil.jpg",90);'], check=True)
    print('Posts générés dans', SORTIE)
