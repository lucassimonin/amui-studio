# Kit Instagram — amuï studio

Tout est prêt à copier-coller. Les images sont dans ce dossier, et se régénèrent :

```bash
python3 marketing/instagram/bloc.py      # le bloc de base du profil (6 posts)
python3 marketing/instagram/profil.py    # photo de profil + couvertures de stories
python3 marketing/instagram/generer.py   # variante : l'affiche-grille de 9 posts
```

Les scripts composent des pages HTML aux couleurs du site (Lexend, JetBrains Mono,
noir / blanc / rouge `#E11D48`) et les photographient avec Chrome. Pour changer un texte,
on modifie le script, pas l'image.

## 1. Le compte

- **Nom d'utilisateur** : `amui.studio`
- **Nom affiché** (il compte dans la recherche Instagram) : `amuï studio · sites & applications`
- **Catégorie** (compte professionnel, gratuit) : « Agence de design web »
- **E-mail du compte** : hello@amui.fr, double authentification activée
- **Photo de profil** : `profil/photo-profil.png` (le « ä » : lisible même en tout petit)
- **Lien** : `https://amuï.com` — si Instagram refuse le tréma, coller `https://xn--amu-1ma.com`,
  c'est la même adresse encodée
- **Bouton de contact** : activer « E-mail ». Pas de numéro tant que le site n'en affiche pas.

## 2. La bio (133 caractères sur 150)

```
Sites web & applications sur mesure.
Press kit · vitrine · app iOS · outil métier
Livrés en ligne, pas en maquette.
📍 Montpellier ⬇️
```

Pourquoi celle-là : la première ligne dit le métier, la deuxième donne les quatre portes
d'entrée (chacune correspond à un post du bloc), la troisième est ce qui te distingue —
tu livres un site en ligne, pas une maquette à faire développer ailleurs.

## 3. Le bloc de base : six posts (`bloc/`)

Aperçu de ce que donnera le haut du profil : `bloc/apercu-bloc.jpg`.

Deux rangées de trois. **En haut les sites, en bas les applications.** Les six cases ont
la même architecture — étiquette rouge, phrase, puis la capture du projet à fond perdu —
et **le logotype amuï les traverse en grand**, dessiné en contour : posées côte à côte
elles forment une seule affiche. Prise seule, chaque case garde un fragment de lettre qui
se lit comme un trait graphique, et dit sa prestation sans rien devoir aux autres.

C'est pour cette traversée que l'ordre de publication compte : une case publiée hors
séquence casserait le raccord.

Chaque promesse est adossée à un projet réellement livré, capture à l'appui. Pas de
numérotation : l'ordre n'a plus de sens dès que le profil se remplit.

| Case | Prestation | La preuve |
|---|---|---|
| 1 | Press kit | LUCAT1 — press kit + site d'artiste |
| 2 | Site vitrine | Chez Marcel — restaurant, Palavas |
| 3 | Carte & horaires | Bivouak Café — Marché du Lez |
| 4 | Application iOS | Prout Box — sortie sur l'App Store |
| 5 | Application web | Oplaa — planning d'équipe |
| 6 | Outil métier | RestoStock — gestion de stock |

**Ordre de publication : `publier-1.png`, puis `publier-2.png`… jusqu'à `publier-6.png`.**
Instagram place le dernier post publié en haut à gauche : on commence donc par la case en
bas à droite. Publier les six à la suite, sans rien intercaler.

À vérifier au premier envoi : dans l'écran de recadrage, garder le format d'origine
(bouton de format en bas à gauche, 3:4). En 4:5, Instagram rognerait le bas des captures.

## 4. Les légendes, dans l'ordre de publication

### `publier-1.png` — RestoStock
```
Tes stocks tenus sans tableur.
Entrées, sorties, alertes de seuil : RestoStock dit à un restaurant ce que chaque plat lui
coûte, et ce qu'il lui reste. Construit avec ceux qui s'en servent tous les jours.
restostock.fr
#outilmetier #restauration #applicationweb #gestiondestock #montpellier
```

### `publier-2.png` — Oplaa
```
Un outil que ton équipe ouvre tous les jours.
Les responsables créent le planning, chaque employé consulte le sien. Comptes, droits,
données partagées en direct — rien à installer, ça s'ouvre dans le navigateur.
oplaa.pro
#applicationweb #planning #restauration #hotellerie #outilmetier
```

### `publier-3.png` — Prout Box
```
Ton app sur l'App Store, du code à la fiche.
Prout Box est sortie en 2026 : développement, captures, fiche App Store, mises à jour.
Tu valides, je publie. Et je reste là pour les versions suivantes.
proutbox.com
#applicationios #appstore #developpementmobile #indiedev #montpellier
```

### `publier-4.png` — Bivouak Café
```
La carte à jour, sans refaire le site.
Au Bivouak, la carte change avec la saison : elle se modifie depuis un téléphone, en deux
minutes, et le site suit. Pas de devis à chaque plat qui bouge.
bivouakcafe.fr
#siteinternet #restaurant #montpellier #marchedulez #webdesign
```

### `publier-5.png` — Chez Marcel
```
Un site qui donne envie de pousser la porte.
Photos, horaires, carte, itinéraire : Chez Marcel se trouve sur Google et se lit au
téléphone, en français comme en anglais. L'équipe modifie tout elle-même.
chezmarcel-palavas.fr
#siteinternet #restaurant #palavas #commercelocal #webdesign
```

### `publier-6.png` — LUCAT1
```
Ton dossier de presse, en ligne.
Bio, photos, dates, contact booking : une page à envoyer aux programmateurs, un PDF à
joindre au mail. À jour en deux clics, lisible sur un téléphone.
lucat1.netlify.app
#presskit #dj #booking #musique #siteartiste
```

## 5. Stories à la une (couvertures)

Créer une story par thème, puis « Ajouter à la une » avec sa couverture :

| Couverture | Contenu |
|---|---|
| `profil/couverture-projets.png` | une story par site livré : la capture, le nom, le lien |
| `profil/couverture-formules.png` | press kit, vitrine, application : les cartes de `prestations/` |
| `profil/couverture-coulisses.png` | avant/après, extraits de code, écran de travail |
| `profil/couverture-contact.png` | comment démarrer un projet, délais, lien vers le site |

## 6. La suite, une fois le bloc publié

- **Les six posts d'abord**, à la suite, avant toute communication : un profil plein
  inspire confiance, trois posts font fuir.
- Ensuite **deux publications par semaine** : une carte de prestation (`prestations/`),
  puis un projet livré.
- Chaque nouveau site mis en ligne = un post + une story dans « Projets ».
- Répondre aux commentaires dans la journée, du même ton que le site : direct, sans jargon.

Les cartes de `prestations/` sont des carrousels de deux images — la promesse, puis le
projet qui la prouve — prêts pour ce rythme :

| Carrousel | Image 1 | Image 2 (la preuve) |
|---|---|---|
| Press kit | `01-press-kit.png` | `01b-press-kit.png` — JATS |
| One page | `02-one-page.png` | `02b-one-page.png` — Noma |
| Site complet | `03-site-complet.png` | `03b-site-complet.png` — Chez Marcel |
| Application web | `04-application-web.png` | `04b-application-web.png` — Oplaa |
| Application mobile | `05-application-mobile.png` | `05b-application-mobile.png` — Prout Box |
| Référencement | `07-referencement.png` | `07b-referencement.png` — RestoStock |

Sans preuve pour l'instant : `06-boutique.png` (aucun site marchand livré) et
`08-maintenance.png`. À publier seules, ou à écarter.

## 7. Quand un projet s'ajoute

1. La capture existe déjà dans `public/images/projets/` (elle sert au site) — au besoin,
   la rafraîchir avec `python3 marketing/captures.py`.
2. Remplacer une case dans `CASES`, en tête de `bloc.py`, ou en faire une carte de preuve.
3. Relancer `python3 marketing/instagram/bloc.py`.

## Archives

- `grille/` — l'affiche-grille de neuf posts (le logotype traverse la rangée du milieu).
  Plus spectaculaire, mais neuf posts à publier d'un coup et trois cases sans projet réel.
  Le bloc de six l'a remplacée ; `generer.py` la régénère si tu veux y revenir.
- `archive-v1/` — la toute première série, écartée : trop chargée, trop technique.
