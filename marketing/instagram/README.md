# Kit Instagram — amuï studio

Tout est prêt à copier-coller. Les images sont dans ce dossier, et se régénèrent :

```bash
python3 marketing/instagram/bloc.py      # le bloc de base du profil (6 posts)
python3 marketing/instagram/avatar.py    # photos de profil (3 fonds) + planche de choix
python3 marketing/instagram/profil.py    # couvertures des stories à la une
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
- **Photo de profil** : **`profil/avatar-rouge.png`** — le carré rouge, retenu le
  19 décembre 2026. C'est le plus repérable dans un fil ; `profil/avatar-noir.png` et
  `avatar-papier.png` restent disponibles, et `profil/avatar-choix.png` montre les trois
  en rond à 32 px, la taille où Instagram les affiche le plus souvent.
  **Le même rouge sert de logo à la Page LinkedIn** (`marketing/linkedin/page/logo-rouge.png`,
  recadré pour un carré arrondi) : on reconnaît le compte d'un réseau à l'autre.
- **Lien** : `https://amui.fr` — le portfolio du studio depuis la bascule du 19 décembre 2026.
  Ne plus utiliser amuï.com : ce domaine sert désormais amuï event.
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

## 3. Le bloc de base : six posts (`posts/`)

Aperçu de ce que donnera le haut du profil : `posts/apercu-profil.jpg`.
Les légendes sont aussi dans `posts/legendes.md`, à côté des images.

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

**Ordre de publication : le numéro en tête du nom de fichier**, de `1-restostock.png`
à `6-lucat1.png`.
Instagram place le dernier post publié en haut à gauche : on commence donc par la case en
bas à droite. Publier les six à la suite, sans rien intercaler.

À vérifier au premier envoi : dans l'écran de recadrage, garder le format d'origine
(bouton de format en bas à gauche, 3:4). En 4:5, Instagram rognerait le bas des captures.

## 4. Les légendes, dans l'ordre de publication

### `1-restostock.png` — RestoStock
```
Tes stocks tenus sans tableur.
Entrées, sorties, alertes de seuil : RestoStock dit à un restaurant ce que chaque plat lui
coûte, et ce qu'il lui reste. Construit avec ceux qui s'en servent tous les jours.
restostock.fr
#outilmetier #restauration #applicationweb #gestiondestock #montpellier
```

### `2-oplaa.png` — Oplaa
```
Un outil que ton équipe ouvre tous les jours.
Les responsables créent le planning, chaque employé consulte le sien. Comptes, droits,
données partagées en direct — rien à installer, ça s'ouvre dans le navigateur.
oplaa.pro
#applicationweb #planning #restauration #hotellerie #outilmetier
```

### `3-prout-box.png` — Prout Box
```
Ton app sur l'App Store, du code à la fiche.
Prout Box est sortie en 2026 : développement, captures, fiche App Store, mises à jour.
Tu valides, je publie. Et je reste là pour les versions suivantes.
proutbox.com
#applicationios #appstore #developpementmobile #indiedev #montpellier
```

### `4-bivouak-cafe.png` — Bivouak Café
```
La carte à jour, sans refaire le site.
Au Bivouak, la carte change avec la saison : elle se modifie depuis un téléphone, en deux
minutes, et le site suit. Pas de devis à chaque plat qui bouge.
bivouakcafe.fr
#siteinternet #restaurant #montpellier #marchedulez #webdesign
```

### `5-chez-marcel.png` — Chez Marcel
```
Un site qui donne envie de pousser la porte.
Photos, horaires, carte, itinéraire : Chez Marcel se trouve sur Google et se lit au
téléphone, en français comme en anglais. L'équipe modifie tout elle-même.
chezmarcel-palavas.fr
#siteinternet #restaurant #palavas #commercelocal #webdesign
```

### `6-lucat1.png` — LUCAT1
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
| `profil/couverture-formules.png` | press kit, vitrine, application : reprendre les six posts |
| `profil/couverture-coulisses.png` | avant/après, extraits de code, écran de travail |
| `profil/couverture-contact.png` | comment démarrer un projet, délais, lien vers le site |

## 6. La suite, une fois le bloc publié

- **Les six posts d'abord**, à la suite, avant toute communication : un profil plein
  inspire confiance, trois posts font fuir.
- Ensuite **une à deux publications par semaine** : un projet livré, une coulisse,
  une nouveauté mise en ligne.
- Chaque nouveau site mis en ligne = un post + une story dans « Projets ».
- Répondre aux commentaires dans la journée, du même ton que le site : direct, sans jargon.

## 7. Quand un projet s'ajoute

1. La capture existe déjà dans `public/images/projets/` (elle sert au site) — au besoin,
   la rafraîchir avec `python3 marketing/captures.py`.
2. Remplacer une case dans `CASES`, en tête de `bloc.py`, ou en faire une carte de preuve.
3. Relancer `python3 marketing/instagram/bloc.py`.

## Archives

- `grille/` — l'affiche-grille de neuf posts, première version du profil : plus
  spectaculaire, mais neuf posts d'un coup et trois cases sans projet réel. `generer.py`
  la régénère si tu veux y revenir.
- `propositions.py` — les trois pistes comparées avant de choisir la traversée.

Les anciens rendus `prestations/` et `archive-v1/` ont été supprimés le 19 décembre 2026 :
aucun script ne les régénérait et ils montraient encore l'ancienne capture de Prout Box.
