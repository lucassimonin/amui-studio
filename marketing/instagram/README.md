# Kit Instagram — amuï studio

Tout est prêt à copier-coller. Les images sont dans ce dossier, et se régénèrent :

```bash
python3 marketing/instagram/generer.py   # la grille de lancement (9 vignettes)
python3 marketing/instagram/profil.py    # photo de profil + couvertures de stories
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

## 2. La bio (138 caractères sur 150)

```
Sites web & applications sur mesure.
Press kit, vitrine, outil métier — livrés en ligne, pas en maquette.
📍 Montpellier ⬇️
```

## 3. Stories à la une (couvertures)

Créer une story par thème, puis « Ajouter à la une » avec sa couverture :

| Couverture | Contenu |
|---|---|
| `profil/couverture-projets.png` | une story par site livré : la capture, le nom, le lien |
| `profil/couverture-formules.png` | press kit, vitrine, application : les cartes de `prestations/` |
| `profil/couverture-coulisses.png` | avant/après, extraits de code, écran de travail |
| `profil/couverture-contact.png` | comment démarrer un projet, délais, lien vers le site |

## 4. La grille de lancement : 9 posts qui forment une seule image

Images dans `grille/`, au format 3:4 (1080 × 1440), celui des vignettes de profil.
Aperçu de ce que ça donnera : `grille/apercu-grille.jpg`.

Le principe : le logotype **amuï** traverse la rangée du milieu et déborde sur les trois
posts voisins ; la rangée du haut porte trois affirmations, celle du bas trois projets
réels. Chaque post dit une chose tout seul, et les neuf ensemble forment l'affiche.

**Ordre de publication : `publier-1.png`, puis `publier-2.png`… jusqu'à `publier-9.png`.**
Instagram place le dernier post publié en haut à gauche : on commence donc par la case en
bas à droite. Publier les neuf à la suite, sans rien publier d'autre entre deux.

À vérifier au premier envoi : dans l'écran de recadrage, garder le format d'origine
(bouton de format en bas à gauche, 3:4). Si Instagram coupe en 4:5, le logotype ne se
raccordera plus d'un post à l'autre.

### `publier-1.png` (case 9 : Oplaa)
```
Oplaa — le planning d'équipe, simplifié.
Les responsables créent les horaires, chaque employé consulte le sien. Rien d'autre.
Restauration, commerce, hôtellerie : une application web, pas un tableur de plus.
#applicationweb #planning #restauration #outilmetier #montpellier
```

### `publier-2.png` (case 8 : Chez Marcel)
```
Chez Marcel — restaurant et glacier à Palavas.
Carte, réservation, deux langues. Et l'équipe modifie tout elle-même, sans nous appeler.
#siteinternet #restaurant #palavas #webdesign #montpellier
```

### `publier-3.png` (case 7 : JATS)
```
JATS — press kit d'un producteur de musique électronique.
Sa page de référence : musique, revue de presse, dates, contacts booking.
Plus une version carte, à envoyer en message aux programmateurs.
#presskit #dj #booking #musique #siteartiste
```

### `publier-4.png` (case 6 : « Application »)
```
L'outil qui remplace vos tableurs.
Plannings, stocks, devis, suivi : accessible depuis un navigateur, sur tous les écrans.
#applicationweb #outilmetier #saas #digitalisation
```

### `publier-5.png` (case 5 : « Site vitrine »)
```
Tout ce qu'un client doit savoir sur vous, sur une page qui charge vite.
Design sur mesure, mobile soigné autant que l'ordinateur, administration simple.
#siteinternet #vitrine #artisan #commercelocal #webdesign
```

### `publier-6.png` (case 4 : « Press kit »)
```
Une page pour envoyer votre musique, vos dates et vos contacts aux programmateurs.
Prête à partager, lisible sur un téléphone, à jour en deux clics.
#presskit #dj #musique #booking
```

### `publier-7.png` (case 3 : 20 projets)
```
20 projets en ligne.
Des restaurants, des artistes, des artisans, des applications métier.
Tout est sur amuï.com — lien en bio.
#portfolio #webdesign #montpellier #studiodigital
```

### `publier-8.png` (case 2 : un seul interlocuteur)
```
Un seul interlocuteur, du premier mot à la mise en ligne.
Pas de chef de projet qui transmet, pas de prestataire qui disparaît après la livraison.
#freelance #studiodigital #montpellier #creationsiteweb
```

### `publier-9.png` (case 1 : la promesse)
```
amuï studio — sites web et applications sur mesure.
Du press kit d'artiste à l'outil métier : design minimal, chargement rapide, contenu
que vous modifiez vous-même.
#webdesign #montpellier #siteinternet #applicationweb #designminimal
```

## 5. Les cartes de prestations (`prestations/`)

Huit prestations, même gabarit, fonds alternés rouge / noir / blanc. Six sont livrées en
**carrousel de deux images** : la promesse, puis un projet réel qui la prouve.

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

## 6. Le rythme

- **Les neuf posts de la grille d'abord**, à la suite, avant toute communication :
  une grille pleine inspire confiance, trois posts font fuir.
- Ensuite **deux publications par semaine** : un carrousel de prestation, puis un projet livré.
- Chaque nouveau site mis en ligne = un post + une story dans « Projets ».
- Répondre aux commentaires dans la journée, du même ton que le site : direct, sans jargon.

## 7. Quand un projet s'ajoute

1. La capture existe déjà dans `public/images/projets/` (elle sert au site).
2. L'ajouter dans `BAS` (rangée du bas de la grille) ou en faire une image de preuve.
3. Relancer `python3 marketing/instagram/generer.py`.

## Archive

`archive-v1/` contient la toute première série, écartée : trop chargée, trop technique.
Gardée le temps de valider la nouvelle, à supprimer ensuite.
