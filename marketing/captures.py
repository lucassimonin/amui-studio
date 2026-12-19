#!/usr/bin/env python3
"""
Refait les captures des projets du portfolio.

    python3 marketing/captures.py              # tous les projets qui ont une URL
    python3 marketing/captures.py oplaa jats   # seulement ceux dont le fichier correspond

Les captures ne se mettent pas à jour toutes seules : ce sont des images figées
dans public/images/projets/. Quand un client refait son site, relancer ce script.

La liste vient des fixtures (src/DataFixtures/AppFixtures.php, version française) :
pour chaque projet ayant une `url`, on photographie la page d'accueil en 1440 × 1080,
puis on l'enregistre en WebP 1200 × 900 sous le nom déjà utilisé par la fiche.

Les projets sans URL (sites pas encore publiés) sont ignorés : leur capture a été
faite à la main depuis les fichiers locaux, le script l'écraserait.
"""
import pathlib, re, subprocess, sys, tempfile, time

RACINE = pathlib.Path(__file__).resolve().parents[1]
FIXTURES = RACINE / 'src/DataFixtures/AppFixtures.php'
IMAGES = RACINE / 'public/images/projets'
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
LARGEUR, HAUTEUR = 1440, 1080

# Cas particuliers : adresse à photographier (quand celle de la fiche s'y prête mal)
# et zone à garder dans la capture (x, y, largeur, hauteur).
URL_CAPTURE = {}
RECADRAGE = {}


def projets():
    """(nom du fichier sans extension, titre, url) pour chaque projet lié."""
    texte = FIXTURES.read_text()
    debut = texte.index("'title' => 'Projets',")
    fin = texte.index("            ]],", debut)
    trouves = []
    for bloc in re.findall(r"                    \[\n(?:.*?\n)*?                    \],\n", texte[debut:fin]):
        image = re.search(r"'image' => '/images/projets/([^.']+)\.webp'", bloc)
        titre = re.search(r"'title' => ['\"]([^'\"]+)", bloc)
        url = re.search(r"'url' => '(https?://[^']+)'", bloc)
        if image and url:
            trouves.append((image.group(1), titre.group(1) if titre else image.group(1), url.group(1)))
    return trouves


def capturer(url: str, sortie: pathlib.Path, zone=None) -> bool:
    dossier = pathlib.Path(tempfile.mkdtemp(prefix='amui-capture-'))
    brut = dossier / 'page.png'
    proc = subprocess.Popen([
        CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars',
        f'--user-data-dir={dossier}/chrome', '--force-device-scale-factor=1',
        f'--window-size={LARGEUR},{HAUTEUR}', '--virtual-time-budget=12000',
        f'--screenshot={brut}', url,
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(60):
        if proc.poll() is not None:
            break
        time.sleep(1)
    proc.kill()
    if not brut.exists():
        return False
    x, y, largeur, hauteur = zone or (0, 0, LARGEUR, HAUTEUR)
    subprocess.run(['php', '-r',
        f'$s = imagecreatefrompng("{brut}");'
        f'$o = imagecreatetruecolor(1200, 900);'
        f'imagecopyresampled($o, $s, 0, 0, {x}, {y}, 1200, 900, {largeur}, {hauteur});'
        f'imagewebp($o, "{sortie}", 82);'], check=True)
    return True


if __name__ == '__main__':
    filtres = [a.lower() for a in sys.argv[1:]]
    liste = [p for p in projets() if not filtres or any(f in p[0].lower() for f in filtres)]
    if not liste:
        sys.exit('Aucun projet ne correspond.')

    echecs = []
    for nom, titre, url in liste:
        sortie = IMAGES / f'{nom}.webp'
        ok = capturer(URL_CAPTURE.get(nom, url), sortie, RECADRAGE.get(nom))
        taille = sortie.stat().st_size if sortie.exists() else 0
        print(f"{'✓' if ok else '✗'} {titre:22} {url:42} {taille // 1024} Ko")
        if not ok:
            echecs.append(titre)

    if echecs:
        print('\nÉchecs (site lent, protection anti-robot ou hors ligne) :', ', '.join(echecs))
        print('Refaire la capture à la main pour ceux-là.')
