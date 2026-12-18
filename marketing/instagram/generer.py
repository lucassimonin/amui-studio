#!/usr/bin/env python3
"""
Génère le kit Instagram d'amuï studio : grille de lancement, photo de profil,
couvertures de stories.

    python3 marketing/instagram/generer.py

Une seule affiche de 3240 × 4320 est composée puis découpée en 9 vignettes
1080 × 1440 (le format 3:4 des vignettes de profil). Sur le profil, les neuf
posts se raccordent et forment le logotype ; pris isolément, chacun dit une
chose. Les captures des projets viennent de public/images/projets/.
"""
import pathlib, subprocess, sys, tempfile, time

RACINE = pathlib.Path(__file__).resolve().parents[2]
ICI = pathlib.Path(__file__).resolve().parent
GRILLE = ICI / 'grille'
PROJETS = RACINE / 'public/images/projets'
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'

COL, LIG = 1080, 1440          # une vignette
LARGEUR, HAUTEUR = COL * 3, LIG * 3

STYLE = """
 *{margin:0;padding:0;box-sizing:border-box}
 body{width:%(L)spx;height:%(H)spx;background:#000;color:#fff;overflow:hidden;
      font-family:Lexend,sans-serif;position:relative}
 .grille{position:absolute;inset:0;display:grid;
         grid-template-columns:repeat(3,%(C)spx);grid-template-rows:repeat(3,%(R)spx)}
 .case{position:relative;padding:96px;display:flex;flex-direction:column;justify-content:center;overflow:hidden}
 .phrase{font-size:104px;font-weight:900;line-height:1.02;letter-spacing:-.035em}
 .sous{font-family:Inter,sans-serif;font-size:40px;line-height:1.5;color:rgba(255,255,255,.66);margin-top:28px}
 .etiquette{font-family:"JetBrains Mono",monospace;font-size:30px;letter-spacing:.14em;
            text-transform:uppercase;color:rgba(255,255,255,.75)}
 .accent{color:#E11D48}
 /* Le logotype traverse la rangée du milieu, par-dessus les trois cases */
 .logo{position:absolute;top:%(R)spx;left:0;width:%(L)spx;height:%(R)spx;
       display:flex;align-items:center;justify-content:center;pointer-events:none}
 .mot{font-size:1060px;font-weight:900;letter-spacing:-.06em;line-height:.78;white-space:nowrap}
 .trema{position:relative;display:inline-block}
 .points{position:absolute;left:.161em;top:.02em;display:flex;gap:.06em;transform:translateX(-50%%)}
 .points i{display:block;width:.145em;height:.145em;border-radius:999px;background:#E11D48}
 /* Rangée du bas : les captures, preuves à l'appui */
 .vue{position:absolute;inset:0}
 .vue img{width:100%%;height:100%%;object-fit:cover;object-position:top;opacity:.9}
 .voile{position:absolute;inset:0;background:linear-gradient(transparent 42%%,rgba(0,0,0,.92))}
 .legende{position:absolute;left:96px;right:96px;bottom:96px}
 .nom{font-size:84px;font-weight:900;letter-spacing:-.03em}
 .tag{font-family:"JetBrains Mono",monospace;font-size:28px;letter-spacing:.1em;
      text-transform:uppercase;color:rgba(255,255,255,.72);margin-top:14px}
""" % {'L': LARGEUR, 'H': HAUTEUR, 'C': COL, 'R': LIG}

# Rangée 1 : trois affirmations qui tiennent seules
HAUT = [
    ('Sites web<br>&amp; applications<br>sur mesure<span class="accent">.</span>',
     'Du press kit à l\'outil métier.'),
    ('Un seul<br>interlocuteur<span class="accent">.</span>',
     'Du premier mot à la mise en ligne.'),
    ('20 projets<br>en ligne<span class="accent">.</span>',
     'amuï.com'),
]
# Rangée 2 : le logotype passe par-dessus, chaque case garde son étiquette
MILIEU = ['Press kit', 'Site vitrine', 'Application']
# Rangée 3 : la preuve, un vrai projet par case
BAS = [
    ('jats-carnet.webp', 'JATS', 'Press kit · presse · booking'),
    ('chez-marcel.webp', 'Chez Marcel', 'Site vitrine · réservation'),
    ('oplaa.webp', 'Oplaa', "Application · planning d'équipe"),
]


def affiche() -> str:
    cases = []
    for phrase, sous in HAUT:
        cases.append(f'<div class="case"><div class="phrase">{phrase}</div>'
                     f'<div class="sous">{sous}</div></div>')
    for etiquette in MILIEU:
        cases.append('<div class="case" style="justify-content:flex-end">'
                     f'<div class="etiquette">{etiquette}</div></div>')
    for image, nom, tag in BAS:
        cases.append(
            '<div class="case" style="padding:0">'
            f'<div class="vue"><img src="file://{PROJETS}/{image}"></div>'
            '<div class="voile"></div>'
            f'<div class="legende"><div class="nom">{nom}</div><div class="tag">{tag}</div></div>'
            '</div>')
    return f"""<!DOCTYPE html><html lang="fr"><head><meta charset="UTF-8">
<link href="https://fonts.googleapis.com/css2?family=Lexend:wght@400;900&family=Inter:wght@400&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>{STYLE}</style></head><body>
 <div class="grille">{''.join(cases)}</div>
 <div class="logo"><div class="mot">amu<span class="trema">ı<span class="points"><i></i><i></i></span></span></div></div>
</body></html>"""


def capture(html: pathlib.Path, sortie: pathlib.Path, largeur: int, hauteur: int) -> None:
    sortie.unlink(missing_ok=True)
    proc = subprocess.Popen([
        CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars',
        '--allow-file-access-from-files', f'--user-data-dir={tempfile.mkdtemp(prefix="amui-insta-")}',
        '--force-device-scale-factor=1', f'--window-size={largeur},{hauteur}',
        '--virtual-time-budget=10000', f'--screenshot={sortie}', f'file://{html}',
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(60):
        if proc.poll() is not None:
            break
        time.sleep(1)
    proc.kill()
    if not sortie.exists():
        sys.exit(f'Capture impossible : {sortie.name}')


def decouper(source: pathlib.Path) -> None:
    """Découpe l'affiche en 9 vignettes, nommées dans l'ordre de publication.

    Instagram place le dernier post publié en haut à gauche : on commence donc
    par la case en bas à droite (publier-1) et on termine en haut à gauche.
    """
    GRILLE.mkdir(parents=True, exist_ok=True)
    php = [
        f'$src = imagecreatefrompng("{source}");',
        'for ($i = 0; $i < 9; $i++) {',
        '  $case = 8 - $i;',
        f'  $x = ($case % 3) * {COL}; $y = intdiv($case, 3) * {LIG};',
        f'  $out = imagecreatetruecolor({COL}, {LIG});',
        f'  imagecopy($out, $src, 0, 0, $x, $y, {COL}, {LIG});',
        f'  imagepng($out, "{GRILLE}/publier-" . ($i + 1) . ".png", 9);',
        '}',
    ]
    subprocess.run(['php', '-r', ' '.join(php)], check=True)


if __name__ == '__main__':
    ICI.mkdir(parents=True, exist_ok=True)
    travail = pathlib.Path(tempfile.mkdtemp(prefix='amui-insta-'))
    page = travail / 'affiche.html'
    page.write_text(affiche())
    affiche_png = travail / 'affiche.png'
    capture(page, affiche_png, LARGEUR, HAUTEUR)
    decouper(affiche_png)
    # Aperçu du profil, pour se rendre compte avant de publier
    subprocess.run(['php', '-r',
        f'$s=imagecreatefrompng("{affiche_png}");$o=imagecreatetruecolor(810,1080);'
        f'imagecopyresampled($o,$s,0,0,0,0,810,1080,{LARGEUR},{HAUTEUR});'
        f'imagejpeg($o,"{GRILLE}/apercu-grille.jpg",88);'], check=True)
    print('Grille générée dans', GRILLE)
