#!/usr/bin/env python3
"""
Trois pistes pour le bloc de six posts, à comparer avant de trancher.

    python3 marketing/instagram/propositions.py

Chaque piste produit un aperçu du haut du profil dans `propositions/` :

  A — clair : fond papier, et la signature géante occupe la colonne du milieu
  B — traversée : le logotype passe en grand par-dessus les six cases
  C — captures : les projets en pleine couleur, une affiche rouge au centre

Une fois la piste choisie, on la reporte dans bloc.py et on jette ce fichier.
"""
import pathlib, subprocess, sys, tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from bloc import CASES, COL, LIG, LARGEUR, HAUTEUR, PROJETS, capture  # noqa: E402

SORTIE = pathlib.Path(__file__).resolve().parent / 'propositions'
ENCRE, PAPIER, ACCENT = '#0B0B0B', '#F2EFE9', '#E11D48'

BASE = """
 *{margin:0;padding:0;box-sizing:border-box}
 body{width:%(L)spx;height:%(H)spx;overflow:hidden;font-family:Lexend,sans-serif}
 .grille{display:grid;grid-template-columns:repeat(3,%(C)spx);grid-template-rows:repeat(2,%(R)spx)}
 .case{position:relative;overflow:hidden;display:flex;flex-direction:column}
 .texte{padding:84px 84px 0;position:relative;z-index:2}
 .etiquette{font-family:"JetBrains Mono",monospace;font-size:30px;letter-spacing:.16em;
            text-transform:uppercase;color:%(A)s}
 .phrase{margin-top:52px;font-size:92px;font-weight:900;line-height:1.04;letter-spacing:-.035em}
 .pt{color:%(A)s}
 .sous{margin-top:30px;font-family:Inter,sans-serif;font-size:34px;line-height:1.42;opacity:.62}
 .preuve{margin-top:auto;position:relative;height:600px}
 .preuve img{width:100%%;height:100%%;object-fit:cover;object-position:top}
 .legende{position:absolute;left:84px;right:84px;bottom:68px;z-index:2}
 .nom{font-size:58px;font-weight:900;letter-spacing:-.025em}
 .url{font-family:"JetBrains Mono",monospace;font-size:28px;letter-spacing:.06em;
      color:%(A)s;margin-top:12px}
 .trema{position:relative;display:inline-block}
 .points{position:absolute;left:.161em;top:.04em;display:flex;gap:.06em;transform:translateX(-50%%)}
 .points i{display:block;width:.145em;height:.145em;border-radius:999px;background:%(A)s}
 /* L'affiche typographique qui casse la grille */
 .poster{align-items:center;justify-content:center;text-align:center;padding:72px}
 .geant{font-size:210px;font-weight:900;line-height:.92;letter-spacing:-.05em}
 .mot{font-size:440px;font-weight:900;letter-spacing:-.06em;line-height:.8}
""" % {'L': LARGEUR, 'H': HAUTEUR, 'C': COL, 'R': LIG, 'A': ACCENT}

MARQUE = 'amu<span class="trema">ı<span class="points"><i></i><i></i></span></span>'


def page(style: str, corps: str) -> str:
    return f"""<!DOCTYPE html><html lang="fr"><head><meta charset="UTF-8">
<link href="https://fonts.googleapis.com/css2?family=Lexend:wght@400;900&family=Inter:wght@400&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>{BASE}{style}</style></head><body>{corps}</body></html>"""


def case_proposition(c: dict, voile: str) -> str:
    return (
        '<div class="case fiche">'
        '<div class="texte">'
        f'<div class="etiquette">{c["label"]}</div>'
        f'<div class="phrase">{c["phrase"]}</div>'
        f'<div class="sous">{c["sous"]}</div>'
        '</div>'
        '<div class="preuve">'
        f'<img src="file://{PROJETS}/{c["image"]}">'
        f'<div class="voile" style="{voile}"></div>'
        f'<div class="legende"><div class="nom">{c["projet"]}</div>'
        f'<div class="url">{c["url"]}</div></div>'
        '</div></div>')


def piste_a() -> str:
    """Fond papier, et la colonne du milieu devient une affiche en deux temps."""
    style = f"""
 .fiche{{background:{PAPIER};color:{ENCRE}}}
 .voile{{position:absolute;inset:0;
         background:linear-gradient({PAPIER} 0%,rgba(242,239,233,0) 30%,rgba(242,239,233,.95) 86%,{PAPIER})}}
 .p1{{background:{ENCRE};color:{PAPIER}}}
 .p2{{background:{ACCENT};color:#fff}}
 .p2 .points i{{background:#fff}}
"""
    cases = [case_proposition(CASES[0], ''),
             f'<div class="case poster p1"><div class="mot">{MARQUE}</div></div>',
             case_proposition(CASES[2], ''),
             case_proposition(CASES[3], ''),
             '<div class="case poster p2"><div class="geant">Sur mesure,<br>livré<br>en ligne.</div></div>',
             case_proposition(CASES[5], '')]
    return page(style, f'<div class="grille">{"".join(cases)}</div>')


def piste_b() -> str:
    """Le logotype traverse les six cases, par-dessus tout, comme une affiche."""
    style = f"""
 body{{background:{ENCRE}}}
 .fiche{{background:{ENCRE};color:{PAPIER}}}
 .voile{{position:absolute;inset:0;
         background:linear-gradient({ENCRE} 0%,rgba(11,11,11,.2) 28%,rgba(11,11,11,.92) 82%,{ENCRE})}}
 .traverse{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;
            pointer-events:none;z-index:3;mix-blend-mode:screen;opacity:.22}}
 .traverse .mot{{font-size:1500px;white-space:nowrap;color:#fff}}
 .traverse .points i{{background:{ACCENT}}}
"""
    cases = ''.join(case_proposition(c, '') for c in CASES)
    traverse = f'<div class="traverse"><div class="mot">{MARQUE}</div></div>'
    return page(style, f'<div class="grille">{cases}</div>{traverse}')


def piste_c() -> str:
    """Les captures en pleine couleur, et une affiche rouge plantée au milieu."""
    style = f"""
 .fiche{{background:{ENCRE};color:#fff;padding:0}}
 .fiche .preuve{{height:100%;margin:0}}
 .voile{{position:absolute;inset:0;
         background:linear-gradient(rgba(11,11,11,.55) 0%,rgba(11,11,11,.05) 34%,rgba(11,11,11,.88) 84%)}}
 .haut{{position:absolute;top:72px;left:84px;right:84px;z-index:2}}
 .p2{{background:{ACCENT};color:#fff}}
 .p2 .points i{{background:#fff}}
"""
    def vignette(c: dict) -> str:
        return (
            '<div class="case fiche">'
            '<div class="preuve">'
            f'<img src="file://{PROJETS}/{c["image"]}">'
            '<div class="voile"></div></div>'
            f'<div class="haut"><div class="etiquette" style="color:#fff">{c["label"]}</div></div>'
            f'<div class="legende"><div class="nom">{c["projet"]}</div>'
            f'<div class="sous" style="opacity:.8;margin-top:10px">{c["detail"]}</div>'
            f'<div class="url" style="color:#fff">{c["url"]}</div></div>'
            '</div>')

    cases = [vignette(CASES[0]), vignette(CASES[1]), vignette(CASES[2]),
             vignette(CASES[3]),
             '<div class="case poster p2"><div class="geant">On livre<br>en ligne,<br>'
             'pas en<br>maquette.</div></div>',
             vignette(CASES[5])]
    return page(style, f'<div class="grille">{"".join(cases)}</div>')


if __name__ == '__main__':
    SORTIE.mkdir(parents=True, exist_ok=True)
    travail = pathlib.Path(tempfile.mkdtemp(prefix='amui-pistes-'))
    for nom, rendu in [('a-clair', piste_a()), ('b-traversee', piste_b()), ('c-captures', piste_c())]:
        html = travail / f'{nom}.html'
        html.write_text(rendu)
        png = travail / f'{nom}.png'
        capture(html, png)
        subprocess.run(['php', '-r',
            f'$s=imagecreatefrompng("{png}");$o=imagecreatetruecolor(900,800);'
            f'imagecopyresampled($o,$s,0,0,0,0,900,800,{LARGEUR},{HAUTEUR});'
            f'imagejpeg($o,"{SORTIE}/{nom}.jpg",92);'], check=True)
        print('·', nom)
    print('Aperçus dans', SORTIE)
