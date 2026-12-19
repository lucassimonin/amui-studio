# Kit LinkedIn — amuï, amuï event + Noa Madar

Trois comptes, trois rôles :

- **la Page `amuï`** — le studio web. C'est elle qui parle du travail, c'est son lien
  qui ira dans le pied de page du site. Créée, remplie, en ligne :
  [linkedin.com/company/amuï](https://www.linkedin.com/company/amu%C3%AF/)
- **la Page `amuï event`** — l'activité événementielle (le site amui.fr : recherche de
  lieux, direction artistique, coordination technique, showroom du Marché du Lez).
  Voir le §5.
- **ton profil personnel** `Noa Madar` — c'est lui qui fait exister les deux Pages. Sur
  LinkedIn, une publication de page touche beaucoup moins de monde qu'une publication de
  personne. **La règle : tu publies depuis ton profil, et la Page relaie.**

Les deux Pages portent le même signe, fonds inversés : le studio sur fond encre avec le
carré rouge, l'event sur fond papier — comme leurs deux sites. On voit que c'est la même
maison sans les confondre.

Les images se régénèrent :

```bash
python3 marketing/linkedin/banniere.py
```

Les trois planches `apercu-page.jpg`, `apercu-profil.jpg` et `apercu-event.jpg` montrent le
rendu **avec le logo et la photo par-dessus** : c'est comme ça que LinkedIn affiche les
bannières, le bas-gauche est donc laissé vide exprès.

---

# 1. La Page entreprise

## 1.1 Les champs à remplir

| Champ | À coller |
|---|---|
| Nom | `amuï studio` |
| URL publique | `linkedin.com/company/amui-studio` |
| Site web | `https://amui.fr` — le portfolio du studio depuis la bascule du 19 décembre 2026 |
| Secteur | Services de conception de sites web |
| Taille | 1-10 employés |
| Type | Société à capitaux privés |
| Lieu principal | 55 avenue de Melgueil, 34280 La Grande-Motte (le siège des mentions légales) |
| Second lieu | Montpellier — une Page accepte plusieurs adresses, et c'est le mot que les gens cherchent |
| Année de création | **à vérifier sur ton extrait Kbis** (SAS NOMAD, SIREN 982 466 708) |
| Slogan | voir ci-dessous |

**Slogan** (120 caractères maximum, celui-ci en fait 113) :

```
Sites web & applications sur mesure. Press kit, vitrine, app iOS, outil métier. Livrés en ligne, pas en maquette.
```

**Bouton d'action** : « Nous contacter » → `https://amui.fr/#contact`

**Hashtags de la Page** (trois maximum) : `#webdesign` `#developpementweb` `#montpellier`

## 1.2 Les images

| Quoi | Fichier | Format demandé |
|---|---|---|
| Logo | **`page/logo-rouge.png`** (retenu) — `logo-noir.png` et `logo-papier.png` en réserve | carré, 300 × 300 minimum — les fichiers font 1080 |
| Bannière | `page/banniere-page.png` | 1128 × 191 — le fichier fait le double, c'est volontaire (écrans retina) |

Le logo est le même signe que sur Instagram, mais recadré pour LinkedIn, qui l'affiche en
**carré arrondi** et non en rond : la lettre y est donc plus grande. C'est la même couleur
que sur Instagram — le rouge, retenu le 19 décembre 2026 — pour qu'on reconnaisse le compte
d'un réseau à l'autre.

## 1.3 « À propos » de la Page

À coller tel quel (1 607 caractères sur les 2 000 autorisés) :

```
amuï studio conçoit et développe des sites web et des applications sur mesure, du premier mot à la mise en ligne.

Pas de gabarit, pas de maquette à faire développer ailleurs : on livre un site qui tourne, sur votre nom de domaine, avec une administration qui vous laisse tout modifier vous-même.

CE QU'ON FAIT

• Press kit — une page qui se suffit à elle-même, à envoyer aux programmateurs, à la presse, aux marques. Livré en une semaine.
• Site vitrine — qui vous êtes, ce que vous faites, comment vous joindre. Design sur mesure, mobile aussi soigné que l'ordinateur, formulaire anti-spam, référencement de base. Deux à trois semaines.
• Site complet — plusieurs pages, actualités, français/anglais, bibliothèque d'images : quand le contenu grandit et doit rester tenable.
• Applications — web ou iOS. Comptes, droits, données partagées en direct, publication sur l'App Store et mises à jour.
• Et tout ce qui va avec : identité, SEO, contenu, maintenance, hébergement.

QUELQUES PROJETS EN LIGNE

RestoStock, coûts et stocks pour la restauration · Oplaa, planning d'équipe · Prout Box, application iOS sortie sur l'App Store · Chez Marcel et Bivouak Café, restauration dans l'Hérault · LUCAT1 et MOARASIÁ, press kits d'artistes · studio nogui, design produit · Ludorules, catalogue trilingue.

Dix-neuf projets au portfolio, quatorze consultables en ligne : amui.fr

COMMENT ÇA SE PASSE

Un seul interlocuteur du premier mot à la mise en ligne. On part de ce que vous voulez obtenir, pas d'un catalogue de fonctionnalités. Vous validez, on publie, et on reste là pour la suite.

Écrire : hello@amui.fr
```

---

# 2. Ton profil personnel

## 2.1 La photo de profil

**Il faut ton visage.** C'est le seul endroit du kit où je ne peux pas te fabriquer l'image :
sur un profil personnel, un logo à la place d'une tête fait « compte vide », et LinkedIn met
en avant les profils avec photo. Une page entreprise porte un logo ; une personne porte un
visage.

Ce qu'il faut, et ça se fait en dix minutes avec un téléphone :

- cadrage **poitrine-tête**, le visage occupe environ 60 % du carré, regard vers l'objectif ;
- **lumière du jour de face** (fenêtre devant toi, pas derrière), jamais le plafonnier ;
- fond **uni et clair** — un mur suffit ; le flou de portrait fait le reste ;
- tenue comme pour un premier rendez-vous client, pas de costume si tu n'en portes jamais ;
- format carré, 1 200 × 1 200 au moins (LinkedIn accepte dès 400 × 400).

**Envoie-moi la photo brute, je te la recadre, je l'éclaircis et je te la rends au bon format**
— avec si tu veux une variante sur le fond encre du site, pour que la pastille ronde soit
cohérente avec la Page.

En attendant, mets `page/logo-noir.png` — **le noir, pas le rouge** : le rouge est celui de
la Page, et deux pastilles identiques feraient croire à deux fois le même compte. Un logo
vaut toujours mieux que la silhouette grise par défaut, mais c'est du provisoire.

## 2.2 La bannière

`profil/banniere-profil.png` — 1584 × 396 (le fichier fait le double).

Le bas-gauche est vide : c'est là que vient se poser ta photo ronde. Sur téléphone, LinkedIn
rogne les côtés, c'est pourquoi tout le texte est groupé vers le centre.

## 2.3 Le titre (sous ton nom)

220 caractères maximum. Celui-ci en fait 134 — c'est le texte le plus lu de tout ton profil,
il apparaît dans la recherche, dans les commentaires et sous chaque publication :

```
Je conçois et je développe des sites et des applications sur mesure | Fondateur d'amuï studio | Symfony · iOS · Supabase | Montpellier
```

Variante plus orientée client, si tu préfères parler du résultat que de la technique :

```
Je mets votre site en ligne, pas en maquette | Sites, applications iOS et outils métier sur mesure | Fondateur d'amuï studio | Montpellier
```

## 2.4 « Infos » (le À propos du profil)

Première personne, et surtout : **les trois premières lignes sont les seules visibles** avant
le « voir plus ». 1 318 caractères sur les 2 600 autorisés.

```
Je fais des sites et des applications sur mesure, et je les mets en ligne.

C'est la partie qui manque souvent : beaucoup de gens repartent d'un rendez-vous avec une belle maquette, et personne pour la transformer en site qui tourne. Moi je prends le projet du premier mot jusqu'à la mise en ligne, et je reste là après.

J'ai fondé amuï studio pour ça. Dix-neuf projets livrés à ce jour : des press kits d'artistes (LUCAT1, MOARASIÁ, JATS), des sites de restaurants et de commerces (Chez Marcel, Bivouak Café), des vitrines de marque (studio nogui), des outils métier (RestoStock pour les coûts et les stocks en restauration, Oplaa pour les plannings d'équipe) et des applications iOS publiées sur l'App Store (Prout Box).

Comment je travaille : un seul interlocuteur, pas de sous-traitance invisible. On part de ce que vous voulez obtenir. Je construis, vous validez, je publie — et vous repartez avec une administration qui vous laisse tout modifier sans me rappeler.

Côté technique : Symfony et PHP pour les sites et les outils métier, Tailwind pour le design système, Swift pour l'iOS, Supabase quand il faut des comptes et des données partagées, et du soin sur ce qui ne se voit pas — vitesse, référencement, accessibilité, sauvegardes.

Un projet, une question, une idée encore floue : hello@amui.fr

amui.fr
```

## 2.5 Les autres sections, dans l'ordre où je les remplirais

**Expérience** — la plus importante, elle porte le logo de la Page :

- Intitulé : `Fondateur & développeur`
- Entreprise : `amuï studio` *(choisis la Page dans la liste pour que son logo apparaisse)*
- Type d'emploi : Travailleur indépendant · Lieu : La Grande-Motte, hybride
- Dates : **à compléter** (la date de création de SAS NOMAD)
- Description, à coller :

```
Conception et développement de sites web et d'applications, de la direction artistique à la mise en ligne.

• Sites vitrines et sites complets sur CMS maison (Symfony, Twig, Tailwind) : administration par blocs, multilingue, médias, SEO technique, redirections automatiques.
• Applications web (Supabase : comptes, droits, temps réel) et applications iOS publiées sur l'App Store.
• Press kits et sites d'artistes : page web, PDF web et impression, mise en ligne sur domaine.
• Hébergement, déploiement continu, maintenance et sauvegardes.

Dix-neuf projets livrés. Portfolio : amui.fr
```

- Ajoute en dessous les **compétences** rattachées à ce poste (LinkedIn le propose) : c'est
  ce qui te fait remonter dans les recherches.

**Sélection** (section « Sélection », en haut du profil) : y épingler quatre liens, LinkedIn
en fait des vignettes avec l'aperçu du site —
`amui.fr` · `restostock.fr` · `oplaa.pro` · `proutbox.com`

**Compétences** — mets ces trois-là en avant : `Symfony` · `Développement web` ·
`Conception de sites web`. Puis : PHP, Tailwind CSS, JavaScript, Twig, Doctrine, MySQL,
Swift, SwiftUI, Supabase, SEO technique, Design système, Direction artistique, UI/UX,
Accessibilité web, Docker, GitHub Actions, Netlify, Cloudflare Pages.

**Coordonnées** : site `amui.fr`, e-mail `hello@amui.fr`.
Tu peux aussi y mettre Instagram quand le compte sera ouvert.

**URL personnalisée** : `linkedin.com/in/noamadar` si elle est libre — à faire tout de suite,
elle part vite, et c'est elle qu'on colle dans une signature de mail.

**Ouvert à** : active « Fournir des services » et liste *Conception de sites web,
Développement web, Développement d'applications mobiles, SEO, Direction artistique*.
C'est gratuit, ça pose un badge sur ton profil et ça te fait apparaître dans la recherche
de prestataires — le seul endroit de LinkedIn où des clients cherchent activement.

---

# 3. Les premiers posts

Trois règles qui valent pour tous :

1. **Les deux premières lignes seules sont visibles** avant « voir plus ». Tout se joue là.
2. **Pas de lien dans le texte du post** : LinkedIn diffuse beaucoup moins les publications
   qui sortent du réseau. Le lien va en **premier commentaire**, écrit par toi juste après.
3. Publier **depuis ton profil**, puis partager depuis la Page. Et répondre aux commentaires
   dans l'heure : c'est ce qui relance la diffusion.

Rythme : un post par semaine, le mardi ou le jeudi matin. Trois posts d'un coup puis plus
rien est pire que rien.

## Post 1 — l'annonce (profil, puis relayé par la Page)

```
Je faisais des sites pour les autres. Maintenant j'ai un nom pour ça : amuï studio.

Pendant deux ans, j'ai construit des sites et des applications en silence : des press kits pour des DJ, des sites de restaurants, un outil de gestion de stock, une application iOS sortie sur l'App Store. Dix-neuf projets.

Ce que je faisais déjà sans le dire, je l'écris maintenant noir sur blanc :

→ Je prends le projet du premier mot à la mise en ligne. Pas de maquette à faire développer ailleurs, pas de sous-traitance invisible.
→ Vous repartez avec une administration pour tout modifier vous-même. Pas besoin de me rappeler pour changer une photo.
→ Je reste là après. Un site, ça vit.

La page du studio vient d'ouvrir, le portfolio est en ligne, et je commence à raconter ici les projets au fur et à mesure.

Si vous avez un projet, même flou : écrivez-moi.

#webdesign #developpementweb #montpellier
```

*Premier commentaire :* `Le portfolio : https://amui.fr`

## Post 2 — un projet, raconté par le problème (RestoStock)

```
Un restaurateur m'a montré son tableur de stocks. 14 onglets. Mis à jour le mois dernier.

Le problème n'était pas le tableur. C'était que personne, dans le coup de feu, n'a le temps d'ouvrir un tableur.

RestoStock est né de là. Entrées, sorties, alertes de seuil, et surtout : ce que chaque plat coûte réellement, au centime, quand le prix du beurre bouge.

Trois choses que j'ai apprises en le construisant :

1. Un outil métier se conçoit avec ceux qui s'en servent, pas pour eux. Les trois premières versions de l'écran de saisie ont été jetées parce que personne ne voulait taper au clavier pendant un service.

2. La donnée utile n'est pas celle qu'on peut afficher, c'est celle qui déclenche une décision. On a retiré la moitié des graphiques.

3. Un outil qu'on n'ouvre pas est un outil mort. Il tourne dans le navigateur, rien à installer, il s'ouvre sur un téléphone posé à côté de la plonge.

Si votre métier tourne encore sur un tableur que personne ne met à jour, le problème n'est probablement pas vos équipes.

#outilmetier #restauration #applicationweb
```

*Premier commentaire :* `RestoStock : https://restostock.fr`

## Post 3 — l'avis qui vous distingue (profil)

```
« On a une super maquette. Il nous manque juste quelqu'un pour la développer. »

J'entends cette phrase une fois par mois. Et à chaque fois, la maquette dort depuis six mois.

Une maquette, ce n'est pas la moitié d'un site. C'est une image. Entre l'image et le site en ligne il y a : le responsive réel, les textes qui débordent, l'administration, les formulaires, le référencement, l'hébergement, le nom de domaine, les sauvegardes, et les trente décisions que la maquette n'a pas tranchées.

C'est pour ça que chez amuï studio je ne vends pas de maquette. Je vends un site en ligne.

Concrètement : vous validez des écrans réels, dans un navigateur, cliquables. Ce que vous voyez est déjà le site. Le jour de la mise en ligne, il n'y a rien à « développer » : il y a un nom de domaine à brancher.

Un press kit en une semaine. Un site vitrine en deux à trois semaines. En ligne, pas en PDF.

#webdesign #freelance #montpellier
```

*Premier commentaire :* `Les formules : https://amui.fr/#formules`

## Post 4 — l'App Store (profil, ton plus léger)

```
J'ai publié une application qui fait des bruits de pet sur l'App Store. Et c'est un vrai projet.

Prout Box est un party game. Derrière la blague, exactement le même chemin que n'importe quelle application sérieuse : le développement, les tests, les captures d'écran, la fiche App Store, la politique de confidentialité, la soumission à Apple, le refus, la correction, la validation, le site web, et les mises à jour.

C'est ce chemin-là que les gens sous-estiment quand ils me disent « j'ai une idée d'appli ». L'idée, c'est la partie facile. Le reste, c'est six semaines et une centaine de décisions.

Je le fais de bout en bout : vous validez, je publie, je reste pour les versions suivantes.

Et oui, il y a des bruits de pet. Elle est sortie cette année.

#applicationios #appstore #indiedev
```

*Premier commentaire :* `Prout Box : https://proutbox.com`

## Ensuite

Une publication par semaine, dans cet ordre de priorité :

1. **Un projet livré** — toujours par le problème du client, jamais par « voici notre
   dernière réalisation ».
2. **Une coulisse** — un avant/après, une décision de design expliquée, une erreur corrigée.
   C'est ce qui marche le mieux et ce que personne ne fait.
3. **Un avis** sur le métier, comme le post 3 : c'est ce qui fait qu'on te suit entre deux
   projets.

Chaque nouveau site mis en ligne = un post. Les mêmes projets qu'Instagram, mais racontés
autrement : sur Instagram on montre, sur LinkedIn on explique pourquoi.

---

# 4. Une fois la Page créée

Le pied de page du site pointe encore sur l'accueil du réseau. L'adresse vit dans le réglage
`linkedin`, **chargé depuis les fixtures** (`AppFixtures.php`, ligne 54) : la modifier dans
l'admin suffit en local, mais la prochaine synchronisation de contenu l'écraserait. Donc :
corriger la valeur dans les fixtures, puis bumper `CONTENT_VERSION`. Dis-le-moi, je le fais.

---

# 5. La Page amuï event

L'activité événementielle a sa propre Page, séparée : elle vise un autre public, et une Page
LinkedIn n'accepte **qu'un seul secteur**. Mélanger les deux aurait rendu les deux illisibles.

## 5.1 Les champs

| Champ | Valeur |
|---|---|
| Nom | `amuï event` |
| URL publique | `linkedin.com/company/amui-event` |
| Secteur | Événementiel |
| Taille | 2-10 employés |
| Type | Société civile/Société commerciale/Autres types de sociétés |
| Logo | `event/logo-event.png` (le signe sur fond papier) |
| Bannière | `event/banniere-event.png` — 1128 × 191, fichier au double |
| Site web | `https://amuï.com` — l'event récupère ce domaine à la bascule |

**Slogan** (105 caractères sur 120) :

```
Dénicheur de lieux, créateur d'instants. Lieux exclusifs, direction artistique et coordination technique.
```

## 5.2 « Description » de la Page event

Écrite à partir du contenu réel d'amui.fr, rien d'inventé :

```
amuï event déniche des lieux de caractère et orchestre ce qui s'y passe.

amuï signifie « ensemble ». Plus qu'une agence, nous sommes des dénicheurs de lieux : demeures privées, mas isolés, restaurants authentiques, lofts industriels. Nous sélectionnons des terrains d'expression à part pour les entreprises comme pour les particuliers, puis nous pilotons le projet de bout en bout.

CE QU'ON FAIT

• Recherche de lieux — une sélection confidentielle, construite au fil des années dans tout le Sud de la France.
• Conception d'ambiances — scénographie, art de la table, mise en scène de l'expérience.
• Direction artistique — identité de l'événement, supports de communication, création graphique dédiée.
• Coordination technique — gestion des prestataires, logistique, pilotage intégral le jour J.

LE SHOWROOM

Au cœur du Marché du Lez à Montpellier, notre ancien atelier moto est devenu un espace brut et entièrement équipé : présentations de collections, vernissages et expositions, lancements de produits, réunions avec vidéo-projection et restauration sur mesure.

NOS PARTENAIRES

Nous travaillons avec une sélection d'experts — lieux, cuisines, talents — qui partagent la même exigence. Pour les rejoindre, écrivez-nous.

Basés à Montpellier, nous nous déplaçons dans tout le Sud de la France.

Écrire : hello@amui.fr
```

## 5.3 Le post de lancement de février, à rapatrier

Un post de lancement existe déjà, publié le **16/02/2026** sur la Page `amuï` — qui était
alors la Page de l'event. 84 impressions, 2 réactions, illustré par le logotype
« amuï — agence événementielle » sur fond de feu d'artifice.

**LinkedIn ne sait pas déplacer une publication d'une Page à une autre.** Il faut le
republier depuis `amuï event`, puis supprimer l'original. Son texte, sauvegardé ici :

```
Aujourd'hui, nous lançons officiellement la page LinkedIn d'AMUÏ.

Plus qu'une agence événementielle, AMUÏ est née d'une envie simple : transformer vos moments importants en expériences mémorables, avec une touche de créativité et beaucoup d'engagement.

Que ce soit pour des événements d'entreprise ou des moments privés, nous mettons notre expertise au service de vos projets pour concevoir l'exceptionnel.
```

Republier tel quel est possible, mais le post 1 ci-dessous dit la même chose en disant
*quoi* — « dénicheur de lieux » est ce qui distingue l'agence, et il n'y figure pas.

## 5.4 Les trois premiers posts d'amuï event

### Post 1 — le lancement, version qui dit le métier

```
Une agence événementielle ne vend pas des événements. Elle vend des endroits où ils peuvent arriver.

amuï event ouvre sa page LinkedIn. Depuis le début, notre travail commence par une chose : dénicher le lieu. Demeures privées, mas isolés, restaurants authentiques, lofts industriels — des endroits qui ne sont pas sur les plateformes, et qu'on a mis des années à réunir.

Ensuite seulement vient le reste : la scénographie, la direction artistique, la coordination des prestataires, le pilotage le jour J.

amuï signifie « ensemble ». C'est le mot qui résume le mieux la façon dont on travaille — avec des lieux, des cuisines et des talents choisis un par un.

Entreprises comme particuliers, dans tout le Sud de la France. Et à Montpellier, notre propre showroom au Marché du Lez.

Si vous cherchez un endroit pour quelque chose d'important : écrivez-nous.

#evenementiel #montpellier #lieuxdevenements
```

### Post 2 — le showroom, le plus concret

```
Un ancien atelier moto au Marché du Lez. C'est notre showroom.

On a gardé le béton, les traces au sol, la hauteur sous plafond. On a ajouté l'éclairage, la vidéo-projection, l'équipement nécessaire pour recevoir — et rien d'autre. Un lieu brut ne se décore pas, il se révèle.

Ce qu'on y accueille :

→ Présentations de collections : vos pièces méritent mieux qu'un portant dans une salle blanche.
→ Vernissages, expositions, création en direct : l'âme de l'atelier devient le décor.
→ Lancements de produits : une mise en situation réelle, pas un stand.
→ Réunions et présentations VIP : vidéo-projection et restauration sur mesure.

Un espace qui s'adapte à ce que vous y mettez, au lieu de l'inverse.

Visite sur demande.

#showroom #marchedulez #montpellier #evenementiel
```

### Post 3 — comment un lieu se trouve

```
Les plus beaux lieux ne sont sur aucune plateforme. C'est tout le métier.

Un mas isolé dont les propriétaires n'ont jamais fait de publicité. Une demeure privée qui n'ouvre que pour des gens recommandés. Un restaurant qui ne se privatise qu'en basse saison, et seulement si le projet lui plaît.

Ces endroits-là ne se trouvent pas en cherchant. Ils se trouvent en connaissant — et ça prend des années.

C'est pour ça qu'un brief chez nous ne commence jamais par un catalogue. Il commence par trois questions : combien de personnes, quelle saison, et surtout quelle sensation vous voulez que vos invités gardent. Le lieu découle de la réponse.

Et quand le lieu est juste, la moitié du travail est faite.

#evenementiel #lieuxdexception #suddelafrance
```

**Même règle que pour le studio** : publier depuis le profil de Noa, relayer par la Page,
le lien en premier commentaire et pas dans le texte.

## 5.5 La charte de l'event est la sienne, pas celle du studio

amuï event a son identité, antérieure : **crème `#FCF9F2` et noir `#111111`**, un logotype
gras, un sous-titre « AGENCE ÉVÉNEMENTIELLE » en capitales très étroites, et des dessins au
trait (feu d'artifice, verre à cocktail). Ses fichiers d'origine sont dans
`~/Local Sites/amui-event/AMUI event logo/`, recopiés ici dans `event/affiches/` :

| Fichier | Origine | Usage |
|---|---|---|
| `monogramme.png` | `a.png` | source du logo de la Page |
| `logo-event.png` | recadré au carré depuis le monogramme | **logo de la Page** — le « ä » reste lisible à 60 px, le logotype complet non |
| `affiche-feu-artifice.png` | `2.png` | visuel du post 1 |
| `affiche-cocktail.png` | `1.png` | visuel du post 2 |
| `affiche-logotype.png` | `3.png` | visuel du post 3 |
| `feu-artifice.png` | découpé de l'affiche 2 | élément de la bannière |

**La bannière `event/banniere-event.png` n'utilise donc pas Lexend** : elle est composée avec
leur feu d'artifice et Oswald, qui tient lieu du condensé de la charte (on n'a pas le fichier
de la fonte d'origine). Le fond est relevé au pixel sur leurs affiches — avec le crème du
studio, le dessin importé laissait un rectangle visible.

## 5.6 État au 19 décembre 2026

Page créée : **`linkedin.com/company/amui-event`**, id 147158001.

| Champ | Valeur |
|---|---|
| Logo | le monogramme « ä » |
| Bannière | `event/banniere-event.png` |
| Slogan | 105/120 |
| Description | la 5.2, 1 324 caractères |
| Spécialisations | 20 |
| Adresse | 1348 Avenue Raymond Dugrand, 34000 Montpellier — « Showroom - Marché du Lez », lieu principal |
| Année de création | 2023 (SAS NOMAD, immatriculée le 14/11/2023) |
| Bouton | Consulter le site web → amuï.com, messagerie activée |

Posts : **1 publié le 19/12**, **2 programmé le 22/12 à 9h**, **3 programmé le 06/01 à 9h**.

### Deux pièges rencontrés, à ne pas réapprendre

1. **Le formulaire « Modifier la page » ne recharge pas la description.** Rouvre l'onglet
   Détails et le champ « Vue d'ensemble » est vide, alors que la Page l'affiche bien.
   Enregistrer quoi que ce soit depuis cet onglet **efface la description**. Toujours la
   recoller avant de cliquer Enregistrer.
2. **Une valeur posée par script dans ce champ n'est pas enregistrée** si elle ne passe pas
   par le setter natif + un événement `input` : LinkedIn sauvegarde alors du vide, sans
   message d'erreur.

## 5.7 Ce qu'il reste

- Supprimer le post de lancement de février sur la Page `amuï` (le texte est sauvegardé en 5.3).
- Lier les deux Pages entre elles : un post de chaque côté qui présente l'autre activité.
- Ajouter le lien de la Page sur ton profil — LinkedIn fait circuler la visite entre les deux.
- Brancher le lien de la Page studio dans le réglage `linkedin` des fixtures (voir § 4).
