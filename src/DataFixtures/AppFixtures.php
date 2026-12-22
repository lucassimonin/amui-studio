<?php

namespace App\DataFixtures;

use App\Entity\Block;
use App\Entity\NavigationItem;
use App\Entity\Page;
use App\Entity\Setting;
use App\Entity\User;
use Doctrine\Bundle\FixturesBundle\Fixture;
use Doctrine\Persistence\ObjectManager;
use Symfony\Component\PasswordHasher\Hasher\UserPasswordHasherInterface;

/**
 * Site amuï studio (intégration de la maquette portfolio one-page).
 * Connexion admin : admin@agence.fr / admin
 */
class AppFixtures extends Fixture
{
    public function __construct(private readonly UserPasswordHasherInterface $hasher)
    {
    }

    public function load(ObjectManager $manager): void
    {
        $this->loadUser($manager);
        $this->loadSettings($manager);
        $this->loadNavigation($manager);
        $this->loadHomepage($manager);
        $this->loadLegalPage($manager);
        $this->loadNotFoundPage($manager);

        $manager->flush();
    }

    private function loadUser(ObjectManager $manager): void
    {
        $user = new User();
        $user->setEmail('admin@agence.fr')
            ->setRoles(['ROLE_ADMIN'])
            ->setPassword($this->hasher->hashPassword($user, 'admin'));
        $manager->persist($user);
    }

    private function loadSettings(ObjectManager $manager): void
    {
        $settings = [
            'site_name' => 'amuï studio',
            'tagline' => 'Sites web & applications sur mesure',
            'contact_email' => 'hello@amui.fr',
            'mailer_from' => 'no-reply@amui.fr',
            'phone' => '',
            'footer_text' => 'amuï studio. Minimalisme radical.',
            'linkedin' => 'https://www.linkedin.com/company/amu%C3%AF/',
        ];

        foreach ($settings as $key => $value) {
            $manager->persist((new Setting())->setKey($key)->setValue($value));
        }
    }

    private function loadNavigation(ObjectManager $manager): void
    {
        $header = [
            ['Projets', '#projets'],
            ['Formules', '#formules'],
            ['Agence', '#agence'],
            ['Contact', '#contact'],
        ];

        foreach ($header as $position => [$label, $url]) {
            $manager->persist((new NavigationItem())
                ->setLabel($label)->setUrl($url)
                ->setLocation(NavigationItem::LOCATION_HEADER)
                ->setPosition($position));
        }

        // Menu de la version anglaise
        $headerEn = [
            ['Projects', '#projets'],
            ['Packages', '#formules'],
            ['Studio', '#agence'],
            ['Contact', '#contact'],
        ];

        foreach ($headerEn as $position => [$label, $url]) {
            $manager->persist((new NavigationItem())
                ->setLabel($label)->setUrl($url)->setLocale('en')
                ->setLocation(NavigationItem::LOCATION_HEADER)
                ->setPosition($position));
        }

        $manager->persist((new NavigationItem())
            ->setLabel('Mentions légales')->setUrl('/mentions-legales')
            ->setLocation(NavigationItem::LOCATION_FOOTER)->setPosition(0));

        $manager->persist((new NavigationItem())
            ->setLabel('Legal notice')->setUrl('/en/legal-notice')->setLocale('en')
            ->setLocation(NavigationItem::LOCATION_FOOTER)->setPosition(0));
    }

    private function loadHomepage(ObjectManager $manager): void
    {
        $page = new Page();
        $page->setTitle('amuï studio — Portfolio')
            ->setSlug('accueil')
            ->setIsHomepage(true)
            ->setStatus(Page::STATUS_PUBLISHED)
            ->setMetaTitle('amuï studio — Sites web & applications')
            ->setMetaDescription("amuï studio — Sites web et applications sur mesure : design minimal, développement web et mobile, SEO.")
            ->setStructuredData(json_encode([
                '@context' => 'https://schema.org',
                '@type' => 'Organization',
                'name' => 'amuï studio',
                'description' => "Studio digital : sites web et applications sur mesure, direction artistique, design système, développement web et mobile.",
                'email' => 'hello@amui.fr',
                'url' => 'https://amui.fr',
            ], JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES | JSON_PRETTY_PRINT));

        $blocks = [
            ['hero_trema', [
                'wordmark' => 'amuï',
                'label_left' => 'Studio digital',
                'label_center' => 'Sites · Applications · SEO',
                'statement' => 'Sites web & applications sur mesure.',
                'text' => "Du site vitrine à l'application web ou mobile : design minimal, systèmes clairs, interfaces qui vont droit au but.",
                'primary_label' => 'Démarrer un projet',
                'primary_link' => '#contact',
                'secondary_label' => 'Voir les projets',
                'secondary_link' => '#projets',
                'stat_value' => '18',
                'stat_label' => 'projets livrés',
                'stat_link' => '#projets',
            ]],
            ['project_grid', [
                'anchor' => 'projets',
                'index' => '01',
                'title' => 'Projets',
                'projects' => [
[
                        'image' => '/images/projets/bivouak.webp',
                        'image_alt' => 'Aperçu du projet Bivouak Café',
                        'title' => 'Bivouak Café',
                        'meta' => 'Coffee shop · Lifestyle · One page',
                        'url' => 'https://www.bivouakcafe.fr',
                    ],
[
                        'image' => '/images/projets/oplaa.webp',
                        'image_alt' => "Aperçu d'Oplaa, application de planning d'équipe",
                        'title' => 'Oplaa',
                        'meta' => 'Application web · Planning · Supabase',
                        'year' => '2026',
                        'url' => 'https://oplaa.pro',
                    ],
[
                        'image' => '/images/projets/echorun.webp',
                        'image_alt' => "Aperçu d'EchoRun, application de course avec messages vocaux",
                        'title' => 'EchoRun',
                        'meta' => 'Application · Course à pied · Audio',
                        'year' => '2026',
                        'url' => 'https://echo-run.app',
                    ],
[
                        'image' => '/images/projets/moarasia.webp',
                        'image_alt' => 'Aperçu du site de MOARASIÁ, duo de DJ et producteurs',
                        'title' => 'MOARASIÁ',
                        'meta' => 'Duo DJ · Site artiste · Écoute intégrée',
                        'year' => '2026',
                        'url' => 'https://moarasia.pages.dev',
                    ],
[
                        'image' => '/images/projets/proutbox.webp',
                        'image_alt' => 'Aperçu du site de Prout Box, le party game des prouts',
                        'title' => 'Prout Box',
                        'meta' => 'Application iOS · Party game · Site',
                        'year' => '2026',
                        'url' => 'https://proutbox.com',
                    ],
                    [
                        'image' => '/images/projets/memewar.webp',
                        'image_alt' => 'Aperçu de MemeWar, party game de mèmes sur téléphone',
                        'title' => 'MemeWar',
                        'meta' => 'Application iOS · Multijoueur · Site',
                        'year' => '2026',
                        'url' => 'https://memewar.fr',
                    ],
[
                        'image' => '/images/projets/ludorules.webp',
                        'image_alt' => 'Aperçu du site Ludorules, catalogue de jeux de cartes et de dés',
                        'title' => 'Ludorules',
                        'meta' => 'Application web · Catalogue de jeux · Trilingue',
                        'year' => '',
                        'url' => 'https://ludorules.com',
                    ],
[
                        'image' => '/images/projets/noma.webp',
                        'image_alt' => 'Aperçu du site de Noma, DJ et producteur',
                        'title' => 'Noma',
                        'meta' => 'DJ · Portfolio artiste · Booking',
                        'year' => '2026',
                        'url' => 'https://dj-noma.netlify.app',
                    ],
[
                        'image' => '/images/projets/amui-event.webp',
                        'image_alt' => 'Aperçu du site amuï event',
                        'title' => 'amuï event',
                        'meta' => 'Événementiel · Vitrine · WordPress',
                        'year' => '',
                        'url' => 'https://xn--amu-1ma.com',
                    ],
[
                        'image' => '/images/projets/jats-carnet.webp',
                        'image_alt' => 'Aperçu du site de JATS, producteur de musique électronique',
                        'title' => 'JATS — Le Carnet',
                        'meta' => 'Site artiste · Presse · Booking',
                        'year' => '2026',
                        'url' => 'https://jats-carnet.netlify.app',
                    ],
[
                        'image' => '/images/projets/jats-power.webp',
                        'image_alt' => 'Aperçu de la carte de visite numérique de JATS',
                        'title' => 'JATS — La Carte',
                        'meta' => 'One page · Carte numérique · Presse',
                        'year' => '2026',
                        'url' => 'https://power.jatsmusic.workers.dev',
                    ],
[
                        'image' => '/images/projets/bois-jeanmich.webp',
                        'image_alt' => 'Aperçu du site JEANMICH, bois et dérivés du Sud',
                        'title' => 'JEANMICH',
                        'meta' => 'Bois et dérivés · Vitrine · Devis en ligne',
                        'year' => '',
                        'url' => '',
                    ],
[
                        'image' => '/images/projets/chez-marcel.webp',
                        'image_alt' => 'Aperçu du site de Chez Marcel, restaurant et glacier à Palavas-les-Flots',
                        'title' => 'Chez Marcel',
                        'meta' => 'Restaurant · Glacier · Réservation',
                        'year' => '',
                        'url' => 'https://chezmarcel-palavas.fr',
                    ],
[
                        'image' => '/images/projets/restostock.webp',
                        'image_alt' => "Aperçu de RestoStock, application de suivi des coûts et des stocks en restauration",
                        'title' => 'RestoStock',
                        'meta' => 'Application web · Restauration · Coûts & stocks',
                        'year' => '2026',
                        'url' => 'https://restostock.fr',
                    ],
[
                        'image' => '/images/projets/nogui.webp',
                        'image_alt' => "Aperçu du site studio nogui, designer d'espaces et d'objets",
                        'title' => 'studio nogui',
                        'meta' => 'Design produit · Vitrine · Catalogue',
                        'year' => '2026',
                        'url' => 'https://nogui.fr',
                    ],
[
                        'image' => '/images/projets/lucat1.webp',
                        'image_alt' => 'Aperçu du press kit de LUCAT1, DJ et producteur',
                        'title' => 'LUCAT1',
                        'meta' => 'Press kit · DJ · Booking',
                        'year' => '2026',
                        'url' => 'https://lucat1.netlify.app',
                    ],
[
                        'image' => '/images/projets/electricien.webp',
                        'image_alt' => 'Aperçu du site BH Électricité, artisan électricien à La Grande-Motte',
                        'title' => 'BH Électricité',
                        'meta' => 'Électricité · Climatisation · Bornes de recharge',
                        'year' => '',
                        'url' => '',
                    ],
[
                        'image' => '/images/projets/cote-carnon.webp',
                        'image_alt' => 'Aperçu du site Côté Carnon, conciergerie de locations saisonnières',
                        'title' => 'Côté Carnon',
                        'meta' => 'Conciergerie · Vitrine · Locations saisonnières',
                        'year' => '2026',
                        'url' => '',
                    ],
                    // BDL retiré de la grille le 22/12/2026, le temps que le site sorte.
                    // [
                    //     'image' => '/images/projets/bdl.webp',
                    //     'image_alt' => 'Aperçu du site BDL, bières craft brassées localement',
                    //     'title' => 'BDL',
                    //     'meta' => 'Bières craft · Vitrine · Canette 3D',
                    //     'year' => '',
                    //     'url' => '',
                    // ],
                    // Nuans retiré de la grille : le site n'est pas de nous, et sa
                    // vignette était chargée depuis le serveur du salon. Gardé ici
                    // commenté au cas où on le remette un jour.
                    // [
                    //     'image' => 'https://nuans-salon.com/wp-content/uploads/2018/12/Nuans-marchedulez-ambiance1-min.png',
                    //     'image_alt' => 'Aperçu du projet Nuans — salon de coiffure',
                    //     'title' => 'Nuans',
                    //     'meta' => 'E-commerce · UI System',
                    //     'url' => '#',
                    // ],
                ],
            ]],
            ['offer_list', [
                'anchor' => 'formules',
                'index' => '02',
                'title' => 'Formules',
                'intro' => "Trois points de départ, un seul interlocuteur. Chaque formule est livrée en ligne, pas en maquette.",
                'offers' => [
                    [
                        'title' => 'Press kit',
                        'pitch' => "Une page qui se suffit à elle-même, à envoyer aux programmateurs, à la presse ou aux marques.",
                        'items' => "Présentation, musique et visuels\nRevue de presse et dates\nContacts booking et management\nVersion carte à envoyer par message\nNom de domaine et mise en ligne",
                        'note' => 'Livré en une semaine',
                    ],
                    [
                        'title' => 'One page',
                        'pitch' => "Le site vitrine qui dit l'essentiel : qui vous êtes, ce que vous faites, comment vous joindre.",
                        'items' => "Design sur mesure, pas de gabarit\nTextes structurés avec vous\nFormulaire de contact anti-spam\nMobile soigné autant que l'ordinateur\nRéférencement de base inclus\nAdministration pour tout modifier",
                        'note' => 'Livré en deux à trois semaines',
                    ],
                    [
                        'title' => 'Site complet',
                        'pitch' => "Plusieurs pages, actualités, multilingue : quand le contenu grandit et doit rester tenable.",
                        'items' => "Pages construites en blocs, à volonté\nActualités et catégories\nFrançais, anglais, et plus si besoin\nBibliothèque d'images intégrée\nRedirections automatiques au changement d'adresse\nFormation à l'administration",
                        'note' => 'Sur devis',
                    ],
                ],
                'options_label' => 'Et tout ce qui va avec',
                'options' => "SEO | Mots-clés, données structurées, visibilité locale, suivi des positions.\nIdentité | Logotype, palette, typographies, déclinaisons réseaux.\nContenu | Rédaction, photos, retouches et textes alternatifs.\nMaintenance | Mises à jour, sauvegardes, sécurité et hébergement.",
                'cta_label' => 'Parler de votre projet',
                'cta_link' => '#contact',
            ]],
            ['split_intro', [
                'anchor' => 'agence',
                'index' => '03',
                'title' => "L'Agence",
                'subtitle' => 'Studio digital. Direction artistique, design système, front-end créatif.',
                'statement' => "Le minimalisme au service de l'efficacité.",
                'text' => "Nous construisons des expériences digitales structurées, rapides, et lisibles — du concept à l'interface. Chaque élément doit justifier sa présence. Rien de plus.",
                'boxes' => "Design | Identité · UI System · Typographie\nDéveloppement | Sites · Applications web & mobile · Performance\nSEO | Référencement · Données structurées · Visibilité locale\nMaintenance | Mises à jour · Sécurité · Sauvegardes",
            ]],
            ['contact_simple', [
                'anchor' => 'contact',
                'index' => '04',
                'title' => 'Contact',
                'text' => "Un message clair, une réponse rapide. Dites-nous ce que vous voulez faire — on vous dira comment le faire bien.",
                'infos_label' => 'Écrivez-nous',
                'form_labels' => "Nom | Votre nom\nEmail | vous@exemple.com\nSujet | Site, identité, refonte…\nMessage | Décrivez le contexte, l'objectif, et une contrainte clé.",
                'submit_label' => 'Envoyer',
                'email' => 'hello@amui.fr',
                'phone' => '',
                'form_note' => 'En envoyant, vous acceptez un retour par email.',
                'recipient' => '',
            ]],
        ];

        foreach ($blocks as $position => [$type, $data]) {
            $block = new Block();
            $block->setType($type)->setData($data)->setPosition($position);
            $page->addBlock($block);
        }

        $manager->persist($page);
        $this->loadEnglishHomepage($manager, $page);
    }

    /** Version anglaise de la homepage — même translationGroup (hreflang + sélecteur de langue) */
    private function loadEnglishHomepage(ObjectManager $manager, Page $frenchHomepage): void
    {
        $page = new Page();
        $page->setTitle('amuï studio — Portfolio')
            ->setSlug('home')
            ->setLocale('en')
            ->setTranslationGroup($frenchHomepage->getTranslationGroup())
            ->setIsHomepage(true)
            ->setStatus(Page::STATUS_PUBLISHED)
            ->setMetaTitle('amuï studio — Websites & apps')
            ->setMetaDescription('amuï studio — custom websites and apps: minimal design, web and mobile development, SEO.')
            ->setStructuredData(json_encode([
                '@context' => 'https://schema.org',
                '@type' => 'Organization',
                'name' => 'amuï studio',
                'description' => 'Digital studio: custom websites and apps, art direction, design systems, web and mobile development.',
                'email' => 'hello@amui.fr',
                'url' => 'https://amui.fr',
            ], JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES | JSON_PRETTY_PRINT));

        $blocks = [
            ['hero_trema', [
                'wordmark' => 'amuï',
                'label_left' => 'Digital studio',
                'label_center' => 'Websites · Apps · SEO',
                'statement' => 'Custom websites & apps.',
                'text' => 'From showcase websites to web and mobile apps: minimal design, clear systems, interfaces that get straight to the point.',
                'primary_label' => 'Start a project',
                'primary_link' => '#contact',
                'secondary_label' => 'See projects',
                'secondary_link' => '#projets',
                'stat_value' => '18',
                'stat_label' => 'projects shipped',
                'stat_link' => '#projets',
            ]],
            ['project_grid', [
                'anchor' => 'projets',
                'index' => '01',
                'title' => 'Projects',
                'projects' => [
[
                        'image' => '/images/projets/bivouak.webp',
                        'image_alt' => 'Preview of the Bivouak Café project',
                        'title' => 'Bivouak Café',
                        'meta' => 'Coffee shop · Lifestyle · One page',
                        'url' => 'https://www.bivouakcafe.fr',
                    ],
[
                        'image' => '/images/projets/oplaa.webp',
                        'image_alt' => 'Preview of Oplaa, a team scheduling web app',
                        'title' => 'Oplaa',
                        'meta' => 'Web app · Scheduling · Supabase',
                        'year' => '2026',
                        'url' => 'https://oplaa.pro',
                    ],
[
                        'image' => '/images/projets/echorun.webp',
                        'image_alt' => "Preview of EchoRun, a running app with voice messages",
                        'title' => 'EchoRun',
                        'meta' => 'App · Running · Audio',
                        'year' => '2026',
                        'url' => 'https://echo-run.app',
                    ],
[
                        'image' => '/images/projets/moarasia.webp',
                        'image_alt' => 'Preview of the website of MOARASIÁ, DJ and producer duo',
                        'title' => 'MOARASIÁ',
                        'meta' => 'DJ duo · Artist site · Built-in listening',
                        'year' => '2026',
                        'url' => 'https://moarasia.pages.dev',
                    ],
[
                        'image' => '/images/projets/proutbox.webp',
                        'image_alt' => 'Preview of the Prout Box website, a party game',
                        'title' => 'Prout Box',
                        'meta' => 'iOS app · Party game · Website',
                        'year' => '2026',
                        'url' => 'https://proutbox.com',
                    ],
                    [
                        'image' => '/images/projets/memewar.webp',
                        'image_alt' => 'Preview of MemeWar, a meme party game played on phones',
                        'title' => 'MemeWar',
                        'meta' => 'iOS app · Multiplayer · Website',
                        'year' => '2026',
                        'url' => 'https://memewar.fr',
                    ],
[
                        'image' => '/images/projets/ludorules.webp',
                        'image_alt' => 'Preview of Ludorules, a catalogue of card and dice games',
                        'title' => 'Ludorules',
                        'meta' => 'Web app · Game catalogue · Trilingual',
                        'year' => '',
                        'url' => 'https://ludorules.com',
                    ],
[
                        'image' => '/images/projets/noma.webp',
                        'image_alt' => 'Preview of the website of Noma, DJ and producer',
                        'title' => 'Noma',
                        'meta' => 'DJ · Artist portfolio · Booking',
                        'year' => '2026',
                        'url' => 'https://dj-noma.netlify.app',
                    ],
[
                        'image' => '/images/projets/amui-event.webp',
                        'image_alt' => 'Preview of the amuï event website',
                        'title' => 'amuï event',
                        'meta' => 'Events · Showcase · WordPress',
                        'year' => '',
                        'url' => 'https://xn--amu-1ma.com',
                    ],
[
                        'image' => '/images/projets/jats-carnet.webp',
                        'image_alt' => 'Preview of the website of JATS, electronic music producer',
                        'title' => 'JATS — Press kit',
                        'meta' => 'Artist site · Press · Booking',
                        'year' => '2026',
                        'url' => 'https://jats-carnet.netlify.app',
                    ],
[
                        'image' => '/images/projets/jats-power.webp',
                        'image_alt' => 'Preview of the digital business card of JATS',
                        'title' => 'JATS — Card',
                        'meta' => 'One page · Digital card · Press',
                        'year' => '2026',
                        'url' => 'https://power.jatsmusic.workers.dev',
                    ],
[
                        'image' => '/images/projets/bois-jeanmich.webp',
                        'image_alt' => 'Preview of JEANMICH, timber and wood products',
                        'title' => 'JEANMICH',
                        'meta' => 'Timber · Showcase · Online quote',
                        'year' => '',
                        'url' => '',
                    ],
[
                        'image' => '/images/projets/chez-marcel.webp',
                        'image_alt' => 'Preview of Chez Marcel, a restaurant and ice cream parlour in Palavas-les-Flots',
                        'title' => 'Chez Marcel',
                        'meta' => 'Restaurant · Ice cream · Booking',
                        'year' => '',
                        'url' => 'https://chezmarcel-palavas.fr',
                    ],
[
                        'image' => '/images/projets/restostock.webp',
                        'image_alt' => 'Preview of RestoStock, a food cost and stock tracking web app',
                        'title' => 'RestoStock',
                        'meta' => 'Web app · Restaurants · Costs & stock',
                        'year' => '2026',
                        'url' => 'https://restostock.fr',
                    ],
[
                        'image' => '/images/projets/nogui.webp',
                        'image_alt' => "Preview of studio nogui, a space and object designer",
                        'title' => 'studio nogui',
                        'meta' => 'Product design · Showcase · Catalogue',
                        'year' => '2026',
                        'url' => 'https://nogui.fr',
                    ],
[
                        'image' => '/images/projets/lucat1.webp',
                        'image_alt' => 'Preview of the press kit of LUCAT1, DJ and producer',
                        'title' => 'LUCAT1',
                        'meta' => 'Press kit · DJ · Booking',
                        'year' => '2026',
                        'url' => 'https://lucat1.netlify.app',
                    ],
[
                        'image' => '/images/projets/electricien.webp',
                        'image_alt' => 'Preview of BH Électricité, an electrician in La Grande-Motte',
                        'title' => 'BH Électricité',
                        'meta' => 'Electrical work · Air conditioning · EV chargers',
                        'year' => '',
                        'url' => '',
                    ],
[
                        'image' => '/images/projets/cote-carnon.webp',
                        'image_alt' => 'Preview of Côté Carnon, a holiday rental concierge service',
                        'title' => 'Côté Carnon',
                        'meta' => 'Concierge service · Showcase · Holiday rentals',
                        'year' => '2026',
                        'url' => '',
                    ],
                    // Voir la version française : BDL est retiré de la grille.
                    // [
                    //     'image' => '/images/projets/bdl.webp',
                    //     'image_alt' => 'Preview of BDL, locally brewed craft beers',
                    //     'title' => 'BDL',
                    //     'meta' => 'Craft beer · Showcase · 3D can',
                    //     'year' => '',
                    //     'url' => '',
                    // ],
                    // Voir la version française : Nuans est retiré de la grille.
                    // [
                    //     'image' => 'https://nuans-salon.com/wp-content/uploads/2018/12/Nuans-marchedulez-ambiance1-min.png',
                    //     'image_alt' => 'Preview of the Nuans hair salon project',
                    //     'title' => 'Nuans',
                    //     'meta' => 'E-commerce · UI System',
                    //     'url' => '#',
                    // ],
                ],
            ]],
            ['offer_list', [
                'anchor' => 'formules',
                'index' => '02',
                'title' => 'Packages',
                'intro' => 'Three starting points, one person to talk to. Every package ships online, not as a mockup.',
                'offers' => [
                    [
                        'title' => 'Press kit',
                        'pitch' => 'A single page that stands on its own — for bookers, press and brands.',
                        'items' => "Bio, music and visuals\nPress coverage and dates\nBooking and management contacts\nCard version to send by message\nDomain name and going live",
                        'note' => 'Delivered in one week',
                    ],
                    [
                        'title' => 'One page',
                        'pitch' => 'The showcase site that says what matters: who you are, what you do, how to reach you.',
                        'items' => "Custom design, no template\nCopy structured with you\nSpam-proof contact form\nMobile as polished as desktop\nBasic SEO included\nBack office to edit everything",
                        'note' => 'Delivered in two to three weeks',
                    ],
                    [
                        'title' => 'Full website',
                        'pitch' => 'Several pages, news, multilingual — when content grows and has to stay manageable.',
                        'items' => "Pages built from blocks, as many as needed\nNews and categories\nFrench, English and more\nBuilt-in media library\nAutomatic redirects when an address changes\nTraining on the back office",
                        'note' => 'On quote',
                    ],
                ],
                'options_label' => 'And everything that goes with it',
                'options' => "SEO | Keywords, structured data, local visibility, ranking follow-up.\nBranding | Logotype, palette, typefaces, social media variants.\nContent | Copywriting, photos, retouching and alt text.\nMaintenance | Updates, backups, security and hosting.",
                'cta_label' => 'Tell us about your project',
                'cta_link' => '#contact',
            ]],
            ['split_intro', [
                'anchor' => 'agence',
                'index' => '03',
                'title' => 'The Studio',
                'subtitle' => 'Digital studio. Art direction, design systems, creative front-end.',
                'statement' => 'Minimalism in the service of efficiency.',
                'text' => 'We build structured, fast and legible digital experiences — from concept to interface. Every element must justify its presence. Nothing more.',
                'boxes' => "Design | Identity · UI System · Typography\nDevelopment | Websites · Web & mobile apps · Performance\nSEO | Search · Structured data · Local visibility\nMaintenance | Updates · Security · Backups",
            ]],
            ['contact_simple', [
                'anchor' => 'contact',
                'index' => '04',
                'title' => 'Contact',
                'text' => "A clear message, a quick reply. Tell us what you want to do — we'll tell you how to do it well.",
                'infos_label' => 'Write to us',
                'form_labels' => "Name | Your name\nEmail | you@example.com\nSubject | Website, branding, redesign…\nMessage | Tell us the context, the goal, and one key constraint.",
                'submit_label' => 'Send',
                'email' => 'hello@amui.fr',
                'phone' => '',
                'form_note' => 'By sending this, you agree to a reply by email.',
                'recipient' => '',
            ]],
        ];

        foreach ($blocks as $position => [$type, $data]) {
            $block = new Block();
            $block->setType($type)->setData($data)->setPosition($position);
            $page->addBlock($block);
        }

        $manager->persist($page);
    }

    /** Page 404 éditable : rendue par RedirectSubscriber sur toute URL inconnue. */
    private function loadNotFoundPage(ObjectManager $manager): void
    {
        $page = new Page();
        $page->setTitle('Page introuvable')
            ->setSlug('erreur-404')
            ->setStatus(Page::STATUS_PUBLISHED)
            ->setNoindex(true)
            ->setMetaTitle('Page introuvable — amuï studio');

        $block = new Block();
        $block->setType('hero_trema')->setPosition(0)->setData([
            'wordmark' => '404',
            'label_left' => 'Page introuvable',
            'label_center' => 'Erreur 404',
            'statement' => "Cette page n'existe pas (ou plus).",
            'text' => "Le lien est peut-être erroné, ou la page a été déplacée. Reprenez par l'accueil ou regardez les projets.",
            'primary_label' => "Retour à l'accueil",
            'primary_link' => '/',
            'secondary_label' => 'Voir les projets',
            'secondary_link' => '/#projets',
            'stat_value' => '',
            'stat_label' => '',
            'stat_link' => '',
        ]);
        $page->addBlock($block);

        $manager->persist($page);
    }

    private function loadLegalPage(ObjectManager $manager): void
    {
        $page = new Page();
        $page->setTitle('Mentions légales')
            ->setSlug('mentions-legales')
            ->setStatus(Page::STATUS_PUBLISHED)
            ->setNoindex(true)
            ->setMetaTitle('Mentions légales — amuï studio');

        $block = new Block();
        $block->setType('rich_text')->setPosition(0)->setData([
            'kicker' => '',
            'title' => 'Mentions légales',
            // Ce bloc porte le titre de la page : h1, pas h2.
            'level' => 'h1',
            // Identité de l'éditeur : art. 6-III de la LCEN. Reprend mot pour mot les
            // mentions d'oplaa.pro, pour que tous les sites de SAS NOMAD concordent.
            // Manque encore le téléphone de l'éditeur, que la loi demande aussi.
            'content' => "<h2>Éditeur du site</h2>\n<p>Le site amui.fr est édité par <strong>SAS NOMAD</strong>, qui exploite la marque <strong>amuï studio</strong>, studio digital spécialisé dans la création de sites web et d'applications.</p>\n<p>Raison sociale : NOMAD · Forme juridique : société par actions simplifiée (SAS) · Immatriculée au RCS de Montpellier · Capital social indiqué au RCS de Montpellier</p>\n<p>SIREN : 982 466 708 · SIRET (siège) : 982 466 708 00012 · TVA intracommunautaire : FR40 982 466 708</p>\n<p>Siège social : 55 avenue de Melgueil, 34280 La Grande-Motte, France</p>\n<p>Directeur de la publication : Noa Madar, président de SAS NOMAD</p>\n<p>Contact : <a href=\"mailto:hello@amui.fr\">hello@amui.fr</a></p>\n<h2>Hébergement</h2>\n<p>OVH SAS — 2 rue Kellermann, 59100 Roubaix, France — <a href=\"https://www.ovhcloud.com\">ovhcloud.com</a> — +33 9 72 10 10 07</p>\n<h2>Propriété intellectuelle</h2>\n<p>L'ensemble des contenus de ce site (textes, logotype, éléments graphiques, mise en page) est la propriété de SAS NOMAD (amuï studio), sauf mention contraire. Toute reproduction, même partielle, est interdite sans autorisation écrite préalable.</p>\n<p>Les visuels des projets présentés dans le portfolio restent la propriété de leurs titulaires respectifs et sont reproduits à titre de références.</p>\n<h2>Données personnelles</h2>\n<p>Les informations transmises via le formulaire de contact (nom, email, sujet, message) sont utilisées uniquement pour répondre à votre demande. Elles sont destinées à SAS NOMAD (amuï studio), responsable du traitement, et ne sont ni cédées ni revendues. Elles sont conservées le temps nécessaire au traitement de la demande.</p>\n<p>Conformément au Règlement général sur la protection des données (RGPD) et à la loi Informatique et Libertés, vous disposez d'un droit d'accès, de rectification, d'effacement, d'opposition, de limitation et de portabilité de vos données. Pour l'exercer, écrivez à <a href=\"mailto:hello@amui.fr\">hello@amui.fr</a>. Vous pouvez également introduire une réclamation auprès de la CNIL (<a href=\"https://www.cnil.fr\">cnil.fr</a>).</p>\n<h2>Cookies</h2>\n<p>Ce site ne dépose aucun cookie publicitaire ni de mesure d'audience. Seul un cookie technique de session est utilisé pour sécuriser le formulaire de contact ; il est strictement nécessaire au fonctionnement du site et ne requiert pas de consentement.</p>\n<h2>Crédits</h2>\n<p>Conception, design et développement : amuï studio — Noa Madar.</p>",
        ]);
        $page->addBlock($block);

        $manager->persist($page);
        $this->loadEnglishLegalPage($manager, $page);
    }

    /** Version anglaise des mentions — même translationGroup que la française */
    private function loadEnglishLegalPage(ObjectManager $manager, Page $french): void
    {
        $page = new Page();
        $page->setTitle('Legal notice')
            ->setSlug('legal-notice')
            ->setLocale('en')
            ->setTranslationGroup($french->getTranslationGroup())
            ->setStatus(Page::STATUS_PUBLISHED)
            ->setNoindex(true)
            ->setMetaTitle('Legal notice — amuï studio');

        $block = new Block();
        $block->setType('rich_text')->setPosition(0)->setData([
            'kicker' => '',
            'title' => 'Legal notice',
            // Ce bloc porte le titre de la page : h1, pas h2.
            'level' => 'h1',
            // Traduction de la version française : mêmes informations, même ordre.
            // L'identité de la société reste telle qu'enregistrée en France.
            'content' => "<h2>Publisher</h2>\n<p>The amui.fr website is published by <strong>SAS NOMAD</strong>, which operates the <strong>amuï studio</strong> brand, a digital studio building custom websites and apps.</p>\n<p>Company name: NOMAD · Legal form: société par actions simplifiée (SAS), a French simplified joint-stock company · Registered with the Montpellier Trade and Companies Register · Share capital as filed with that register</p>\n<p>SIREN: 982 466 708 · SIRET (registered office): 982 466 708 00012 · EU VAT number: FR40 982 466 708</p>\n<p>Registered office: 55 avenue de Melgueil, 34280 La Grande-Motte, France</p>\n<p>Publication director: Noa Madar, president of SAS NOMAD</p>\n<p>Contact: <a href=\"mailto:hello@amui.fr\">hello@amui.fr</a></p>\n<h2>Hosting</h2>\n<p>OVH SAS — 2 rue Kellermann, 59100 Roubaix, France — <a href=\"https://www.ovhcloud.com\">ovhcloud.com</a> — +33 9 72 10 10 07</p>\n<h2>Intellectual property</h2>\n<p>All content on this site (text, logotype, graphics, layout) belongs to SAS NOMAD (amuï studio) unless stated otherwise. Any reproduction, even partial, is forbidden without prior written permission.</p>\n<p>The project visuals shown in the portfolio remain the property of their respective owners and appear here as references.</p>\n<h2>Personal data</h2>\n<p>The information sent through the contact form (name, email, subject, message) is used only to answer your enquiry. It is held by SAS NOMAD (amuï studio) as data controller, and is never sold or passed on. It is kept for as long as handling the enquiry requires.</p>\n<p>Under the General Data Protection Regulation (GDPR) and the French Data Protection Act, you may access, correct, erase, object to, restrict and port your data. To do so, write to <a href=\"mailto:hello@amui.fr\">hello@amui.fr</a>. You may also lodge a complaint with the CNIL, the French data protection authority (<a href=\"https://www.cnil.fr\">cnil.fr</a>).</p>\n<h2>Cookies</h2>\n<p>This site sets no advertising or analytics cookies. Only a technical session cookie is used to secure the contact form; it is strictly necessary for the site to work and requires no consent.</p>\n<h2>Credits</h2>\n<p>Design and development: amuï studio — Noa Madar.</p>",
        ]);
        $page->addBlock($block);

        $manager->persist($page);
    }
}
