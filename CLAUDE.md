# CLAUDE.md — Contexte du projet

## Qui / quoi

Je suis une **agence web**. Ce dépôt est le **site amuï studio**, généré depuis mon CMS starter kit Symfony (projet `starter-kit`). Même stack, mêmes conventions. Le framework a été **mis à niveau sur la dernière version du kit** (actualités, révisions, mode maintenance, SEO checker, sélecteur de médias, éditeur riche, multilingue, config de déploiement FrankenPHP) tout en conservant le contenu et le design propres à amuï.

## Stack (ne pas changer sans me demander)

- Symfony 7.4 LTS, PHP ≥ 8.2, Doctrine ORM 3, MySQL 8 (Docker : `compose.yaml`)
- Emails en local : **Mailpit** (service `mailer` dans compose.yaml, SMTP :1025, interface http://localhost:8025) — `MAILER_DSN=smtp://localhost:1025` en dev
- Tests : PHPUnit (`tests/Unit`, `tests/Functional` sur SQLite) + Behat (`features/`) — toute nouvelle fonctionnalité doit être couverte
- CI : GitHub Actions (`.github/workflows/ci.yml`) — lint twig/yaml/container + PHPUnit + Behat à chaque push
- Front : Twig + **Tailwind v4** compilé (symfonycasts/tailwind-bundle, config dans `assets/styles/app.css` via `@theme`) — **jamais de Tailwind CDN**
- JS : AssetMapper + importmap, **vanilla JS** (pas de framework front). Drag & drop admin : SortableJS
- Icônes front : Lucide (CDN unpkg, tolérée pour les icônes uniquement)
- Admin : templates dans `templates/admin/`, **même identité que le site** (ink/paper/accent, angles droits, à plat, titres Lexend, étiquettes JetBrains Mono), formulaires stylés par `templates/admin/_form_theme.html.twig`. Fond d'interface opaque `--color-canvas` : les fonds translucides laissaient passer le thème sombre du navigateur

## Architecture à respecter

- **1 type de bloc = 3 choses** : classe dans `src/Block/Type/` (clé, label, formulaire, défauts) + template `templates/blocks/{clé}.html.twig` + rien d'autre (auto-enregistré via le tag `app.block_type`)
- Contenu des blocs : tableau JSON dans `Block::data`. Champs multi-lignes "gauche | droite" parsés par le filtre Twig `split_pairs` (menus, témoignages, liens, bullets)
- Collections (cartes, catégories, projets, formules) : `CollectionType` + prototype, géré par `assets/admin.js`, **réordonnables au glisser-déposer** (poignée ⠿) — `renumberCollection()` renumérote les champs après déplacement, sinon Symfony ignore l'ordre affiché
- SEO : champs sur `Page` (metaTitle, metaDescription, ogImage, canonical, noindex, structuredData JSON-LD). Sitemap + robots dans `SeoController`. **Un changement de slug crée automatiquement une redirection 301** (`SlugHistoryListener`)
- Réglages globaux : entité `Setting` clé/valeur via `SettingsProvider`, accessibles en Twig par `setting('clé')`
- Navigation : entité `NavigationItem` (header/footer, position, isButton), rendue dans `templates/front/base.html.twig`
- Tous les POST admin passent un token CSRF `csrf_token('admin')` ; formulaire de contact : token `contact` + honeypot `website` + destinataire lu depuis le bloc en base (jamais depuis le POST) + horodatage signé `ts` (fonction Twig `contact_stamp()`, délai minimum `app.contact_min_seconds`) + limite par IP (`app.contact_rate_limit`, non bloquante si le compteur tombe en panne) + rejet des messages à trois liens ou plus
- Chaque envoi du formulaire de contact part par email **et** est enregistré en base (`ContactMessage`), consultable dans Admin → Messages (badge non-lus dans la sidebar, marquer lu, répondre, supprimer)
- Cookies (RGPD) : barre de consentement affichée seulement si `setting('analytics_id')` est renseigné ; Analytics chargé par `assets/app.js` **uniquement après acceptation** (jamais injecté côté serveur), choix conservé 6 mois (cookie `cookie_consent`), retrait via « Gérer les cookies » dans le footer. Textes personnalisables dans Réglages (`cookie_banner_text`, `privacy_url`)
- **Champs image dans les formulaires admin : toujours `MediaPickerType`** (`src/Form/MediaPickerType.php`) — bouton « Parcourir » ouvrant la bibliothèque en modale (`#mediaPicker` dans `admin/base.html.twig`, endpoint JSON `admin_media_picker`, JS dans `admin.js`)
- **Contenu HTML éditable : toujours `RichTextType`** (`src/Form/RichTextType.php`) — éditeur contenteditable vanilla (H2/H3, gras, italique, listes, liens), rendu par `rich_text_editor_widget` dans `_form_theme`, synchronisé avec le textarea par `admin.js`
- Checklist SEO : service `SeoChecker` (`src/Service/SeoChecker.php`) — score /100 et pastilles dans le panneau SEO du builder (meta title/description, OG image, blocs actifs, alt manquants, JSON-LD valide, noindex)
- **Module actualités** : entités `Post` (publié si `publishedAt` non nul et passé, sinon brouillon prévisualisable par les admins) et `PostCategory`. Front : `/actualites` (listing paginé 9/page, filtre `?categorie=slug`), `/actualites/{slug}` (article + OG + JSON-LD BlogPosting), `/actualites/rss.xml`. Admin : `/admin/posts` (CRUD, publier/brouillon, catégories). Les articles sont dans le sitemap et le changement de slug d'un Post crée aussi une 301 (préfixe `/actualites/`)
- **Multilingue** : locales dans `services.yaml` (`app.locales`, `app.default_locale`, `app.extra_locales_pattern`). Langue par défaut sans préfixe d'URL, autres langues sous `/{locale}/…`. `Page`/`Post`/`NavigationItem` portent `locale` ; les traductions d'une page partagent un `translationGroup` (hreflang + sélecteur de langue automatiques, une accueil par langue, slug unique par langue). Panneau « Traductions » dans le builder pour créer une version à traduire. Helpers Twig : `page_path()`, `post_path()`, `page_translations()`
- **Prévisualisation partageable** : chaque page a un `previewToken` — un brouillon est visible via `?preview={token}` sans compte (bouton « Lien de prévisualisation » dans le builder)
- **Duplication de page** (blocs + SEO, en brouillon) et **export/import JSON** (`/admin/pages/{id}/export`, bouton « Importer un JSON ») pour faire circuler les pages entre projets — les types de blocs inconnus sont ignorés à l'import
- **Page 404 éditable** : la page de slug `erreur-404` (publiée) est rendue sur toute URL introuvable (`RedirectSubscriber`). **Mode maintenance** : case à cocher dans Réglages → front en 503 (admin et admins connectés épargnés), template `front/maintenance.html.twig`
- **Historique** : `PageRevision` — snapshot des blocs pris avant chaque modification (ajout, édition, réorganisation, suppression…), 20 conservés, restauration en un clic depuis le builder (`RevisionRecorder`)
- Login admin protégé par rate limiting (`login_throttling` : 5 essais / 15 min)

## Workflow d'intégration d'une maquette client

1. Lire la maquette HTML fournie, **lister les blocs identifiés et attendre ma validation** avant d'intégrer
2. Extraire couleurs/fonts → variables `@theme` dans `assets/styles/app.css`
3. Réutiliser les blocs existants quand la structure correspond ; sinon créer de nouveaux types de blocs (le catalogue s'enrichit à chaque projet)
4. Seeder le contenu réel dans `src/DataFixtures/AppFixtures.php`
5. SEO : meta + JSON-LD adapté à l'activité (Restaurant, LocalBusiness…)
6. Fidélité visuelle maximale à la maquette (espacements, animations `reveal`, comportement du header au scroll)

## Conventions

- Tout le contenu visible doit être éditable dans l'admin
- Textes UI et commentaires en **français**
- Classes Tailwind littérales dans les templates (jamais de classes construites dynamiquement — le scanner ne les verrait pas)
- Images de contenu : passer par la bibliothèque Médias (WebP auto), `loading="lazy"` hors hero, `alt` toujours renseigné
- Pas de nouveau bundle sans me demander

## Commandes utiles (Makefile)

```bash
make install       # installation complète (deps, assets, db, fixtures, serveur)
make db.reset      # base neuve + fixtures (admin@agence.fr / admin)
make asset.watch   # Tailwind en continu
make test          # PHPUnit ; make behat ; make test.all ; make lint
make prod.content  # (serveur) resynchronise pages et réglages depuis les fixtures
```

Après toute modification de code : lancer `make test.all` et `make lint` avant de considérer le travail terminé.

Les tests tournent avec le PHP du système (`TEST_PHP`), **pas** avec `symfony php` : la CLI injecte le
`DATABASE_URL` du conteneur Docker, qui écrase le SQLite de `.env.test` et écrasait la base de développement.

## Déploiement et contenu

- Push sur `main` → CI (lint + PHPUnit + Behat) puis `Deploy` par SSH (`.github/workflows/main.yml`,
  `make prod.deploy`). Le serveur OVH héberge plusieurs sites derrière le proxy partagé `amui-proxy`.
- **Le contenu se synchronise au déploiement**, mais seulement quand le fichier `CONTENT_VERSION` change.
  `make prod.content` met de côté ce qui n'appartient pas aux fixtures — comptes, messages reçus, médias,
  redirections 301 — recharge pages et réglages, puis restaure ces tables. Sauvegarde complète avant,
  arrêt si un export est vide. **Donc : toute modification de contenu passe par les fixtures + un bump de
  `CONTENT_VERSION`**, jamais par un `doctrine:fixtures:load` direct en production (il viderait tout).
- Deux workflows manuels dans l'onglet Actions : « Contenu — recharger les fixtures » et
  « Compte admin — changer le mot de passe » (mot de passe lu dans le secret `ADMIN_PASSWORD`, jamais en paramètre).

## Site actuel

En ligne sur **https://amui.fr**. Les deux domaines ont été échangés le 19 décembre 2026 :
amui.fr sert désormais ce portfolio, et **amuï.com (`xn--amu-1ma.com`) sert amuï event**, l'activité
événementielle sous WordPress (présentée dans le portfolio sous « amuï event »). Toute mention de
amuï.com comme adresse du studio est donc périmée — y compris dans les kits marketing.

**Signature de la marque : le tréma.** Chaque « ï » est dessiné par la macro `front/_trema.html.twig`
(un « ı » surmonté de deux points en accent, calés sur les métriques réelles de Lexend 900) ; le texte
lu par les lecteurs d'écran reste intact. On le retrouve dans le header, le hero, le footer en filigrane,
l'admin, l'icône du site (le « ä ») et le bandeau de partage.

Homepage (FR + EN) : `hero_trema` (logotype géant), `project_grid` (**17 projets**, 14 avec un lien), `offer_list`
(les formules), `split_intro` (L'Agence), `contact_simple` (email géant, formulaire numéroté).
Sections numérotées 01 Projets · 02 Formules · 03 L'Agence · 04 Contact, en-tête commun
`front/_section_head.html.twig`.

Autres pages : mentions légales (noindex), **page 404 éditable** (slug `erreur-404`, bloc `hero_trema`
avec « 404 » en logotype), actualités, maintenance.

Icône et image de partage dans `public/images/` (favicon 32/180/512 + `og-amui.png`), servies par défaut
si les réglages ne les renseignent pas. Captures des projets dans `public/images/projets/` (WebP) :
les sites pas encore publiés sont capturés en local et leur carte reste non cliquable (`url` vide).

Ces blocs et ce thème sont **propres à amuï** (dans `src/Block/Type/`, `templates/blocks/`,
`assets/styles/app.css`, `src/DataFixtures/AppFixtures.php`).

Le reste (entités, contrôleurs, admin, services, config, déploiement) provient du **framework du kit** et ne doit pas être personnalisé sans raison — pour repartir d'une base propre, resynchroniser depuis `starter-kit`.

> Les gabarits communs du kit (actualités, maintenance) sont reskinés via les tokens
> `--color-sand/forest/sage/…` de `app.css`, mappés sur la palette amuï.
> `app.locales` vaut `['fr','en']` et **les deux langues sont remplies** : toute modification de contenu
> doit être faite dans les deux versions des fixtures.

## Ce qui reste à faire

- `MAILER_DSN` sur le serveur : tant qu'il n'est pas configuré, les messages du formulaire n'arrivent
  pas par email (ils restent consultables dans Admin → Messages).
- Mentions légales : il ne manque plus que le **montant du capital social** (la page renvoie au RCS,
  alors que l'art. R123-237 demande le chiffre). Statut juridique, SIREN/SIRET, TVA, adresse et
  directeur de la publication sont renseignés et vérifiés au registre.
- Réglages à renseigner : téléphone (vide, donc masqué partout), compte Instagram quand il existera.
  Le lien LinkedIn pointe désormais sur la Page `linkedin.com/company/amuï`.
- Projets sans lien faute de mise en ligne : JEANMICH, BH Électricité, Côté Carnon.
- Retirés de la grille, gardés commentés dans les fixtures : Nuans (site pas de nous), BDL
  (le 22/12/2026, en attendant la mise en ligne). MemeWar reste à ajouter, en 6e position.
- L'ordre de la grille est éditorial (Bivouak, Oplaa, EchoRun, MOARASIÁ, Prout Box…) et
  verrouillé par un test : voir `testProjectGridOpensOnTheCuratedOrder`.
