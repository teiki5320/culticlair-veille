# Les pages que lit le robot

Une page par organisme, la plus stable possible (une liste d'aides plutôt qu'un appel à projets daté). Toute la
France : les sites nationaux, les 18 régions, les 101 départements, les agences de l'eau. Pages trouvées et
vérifiées le 2026-12-06 (elles répondaient `200`, sauf mention « NON vérifiée »). Le propriétaire peut corriger cette liste ; le
robot ne la modifie jamais.

- Le code entre parenthèses dans le titre d'une section est le code INSEE à mettre dans `perimetre`.
- Une page marquée « aucune aide aux exploitations trouvée » est relue quand même : une aide peut y apparaître.
- Certains sites bloquent les robots (réponse `403`) ou se chargent par script : si la page ne se lit pas, garde les
  aides déjà connues qui venaient d'elle et note-le dans le journal.

## France entière

- Ministère de l'Agriculture : https://agriculture.gouv.fr — aides de la PAC, bio, annonces nationales.
- Telepac : https://www.telepac.agriculture.gouv.fr/telepac/accueil.action — calendrier des déclarations PAC (aides
  bio à la conversion et au maintien, chaque printemps).

## Région Auvergne-Rhône-Alpes (code 84)

- Aides agriculture : https://www.auvergnerhonealpes.fr/professionnels/agriculteur — page « Agriculteur » du site de la Région : aides FEADER (investissements élevage et productions végétales, irrigation, transformation, installation/DJA), emploi partagé, plans de filières, pactes départementaux, aides conjoncturelles (le contenu se charge par script, texte non lisible par un simple téléchargement).
- Catalogue complet des aides, filtré agriculteurs : https://www.auvergnerhonealpes.fr/aides?thematique=7&type=ETU — recherche d'aides de la Région (environ 40 aides agricoles) ; page dynamique, filtre « thématique 7 » à confirmer côté robot.

### Ain (code 01)

- Aucune page d'aides aux exploitations trouvée le 06/12 sur ain.fr : le seul contenu agricole repéré (haies, apiculture, pastoralisme, MAEC) est ancien et n'est plus sur la page « Préserver et favoriser la biodiversité » (https://www.ain.fr/solutions/preserver-favoriser-biodiversite/, mise à jour 01/2025, répond 200). Attention : ain.fr renvoie une page de vérification anti-robot (js-challenge) aux téléchargements sans navigateur.

### Allier (code 03)

- Aides du Département (liste filtrable, rubrique « Agriculture et forêt ») : https://www.allier.fr/1151-les-aides.htm — 114 aides, dont diversification/transformation (25 %, plafond 10 000 €), investissements innovants, agritourisme, irrigation, productions végétales, aide à l'acquisition de cheptel à l'installation.

### Ardèche (code 07)

- Guide des aides du Département : https://www.ardeche.fr/guide-des-aides/ — guide complet ; fiches agricoles : irrigation (205), aléas climatiques (203), châtaigneraie, truffières, remplacement, FCO 8.
- Page Agriculture (aides listées pour les exploitants) : https://www.ardeche.fr/mon-quotidien/agriculture/ — aide FCO 8 aux éleveurs, cliniques vétérinaires rurales, et dispositifs cofinancés Région/FEADER (203, 205, 206, 207, châtaigneraie, truffières, remplacement).

### Cantal (code 15)

- Aides du Département aux agriculteurs : https://mesdemarches.cantal.fr/ — catalogue des démarches avec filtre « Exploitant agricole » / thématique « Agriculture » (programme agricole 2023-2027 : investissement élevage, équipements connectés, bio, remplacement, exploitations en difficulté, eau, prédation). Page dynamique.
- Page de présentation côté Département : https://www.cantal.fr/agriculture/ — renvoie vers « Aides et subventions » (mesdemarches.cantal.fr), pas de liste.

### Drôme (code 26)

- Aides du Département aux agriculteurs : https://www.ladrome.fr/mon-quotidien/economie/agriculture/ — transmission/installation/modernisation, conversion bio, aléas climatiques, expérimentation (détail des montants non listé).
- Stratégie « Agricole par nature » 2023-2028 : https://www.ladrome.fr/agricoleparnature/ — cadre de la politique agricole (bâtiments d'élevage, agritourisme, irrigation, investissements collectifs).

### Isère (code 38)

- Aides et démarches (filtre thématique « Agriculture ») : https://www.isere.fr/aides-demarches — investir dans les exploitations d'élevage, productions végétales à enjeu de souveraineté, transformation/commercialisation, viticulture, méthanisation, aide aux agriculteurs victimes d'actes de malveillance.

### Loire (code 42)

- Économie agricole, aides aux exploitations : https://www.loire.fr/jcms/lw_1332003/fr/economie-agricole — 8 aides : qualité/transformation à la ferme, vente directe, efficacité énergétique, élevage (dispositif régional), intégration paysagère, solidarité/exploitations en difficulté.

### Haute-Loire (code 43)

- Recherche d'aides départementales : https://www.hauteloire.fr/Recherche-d-aides-departementales.html — renvoie vers le portail Aides Territoires, entrée « agriculteurs » (le Département ne détaille pas les aides sur son propre site).
- Développement économique (cadre général) : https://www.hauteloire.fr/Le-developpement-economique.html — mentionne seulement le soutien à la modernisation et à l'installation des jeunes agriculteurs ; aucune liste détaillée d'aides aux exploitations trouvée le 06/12.

### Puy-de-Dôme (code 63)

- Guide des aides départementales (filtre « Agriculture et développement rural », bénéficiaires « Agriculteurs ») : https://www.puy-de-dome.fr/subventions/guide-des-aides-departementales.html — installation (dotation 3 000 à 6 000 €), modernisation des ateliers de transformation, restructuration foncière, foncier, agroforesterie ; répond lentement.
- Politique agricole 2023-2026 : https://www.puy-de-dome.fr/territoires/agriculture-et-foret/22-mesures.html — « 3 ambitions en 22 mesures financières ».

### Rhône (code 69)

- Plan ressource en eau des exploitations agricoles 2022-2027 : https://www.rhone.fr/jcms/pl01_2009339/fr/appel-a-projets-plan-ressource-en-eau-des-exploitations-agricoles-2022-2027 — forage, récupération d'eau de toiture, mare, outils de pilotage de l'irrigation. Seule aide aux exploitations trouvée ; pas de page « liste des aides agriculture » (demandes via subventions.rhone.fr, non vérifié en 200).
- PENAP (espaces agricoles périurbains, appels à projets, dernier clos le 13/12/2024) : https://www.rhone.fr/jcms/pl01_2011670/fr/la-politique-de-protection-des-espaces-naturels-et-agricoles-periurbains-penap

### Savoie (code 73)

- Soutiens Agriculture : https://www.savoie.fr/web/sw_136978/soutiens-agriculture — 11 contrats de filière (apiculture, arboriculture, bovins lait/viande, caprins, horticulture, légumes, ovins, petites filières, viticulture, volailles) et 2 contrats thématiques (pastoralisme, foncier), chacun avec sa page.
- Subventions (liste générale) : https://www.savoie.fr/web/sw_174710/subventions

### Haute-Savoie (code 74)

- Agriculture / Forêts : https://hautesavoie.fr/en-pratique/agriculture-forets/ — 18 mesures du plan stratégique régional cofinancées (élevage, productions végétales, irrigation, pastoralisme, foncier, transformation) et plans départementaux de filières (ovin, caprin, viticulture, maraîchage/horticulture) ; demandes sur le portail de la Région.
- Plan ovin (exemple de page filière, subvention petits équipements) : https://hautesavoie.fr/le-departement/notre-action/soutenir-lagriculture/plan-ovin-departemental/

## Région Bourgogne-Franche-Comté (code 27)

- Guide des aides (385 résultats, filtre domaine « Agriculture - Forêt - Bois - Oenotourisme ») : https://www.bourgognefranchecomte.fr/guide-des-aides — qualification en agriculture biologique, petits équipements agricoles, circuits courts, reproducteurs ovins, engraissement de bovins, pastoralisme ; aucune aide d'installation agricole visible en première page.
- Accompagner les exploitations dans la transition écologique : https://www.bourgognefranchecomte.fr/accompagner-les-exploitations-dans-la-transition-ecologique — conseil individuel aux exploitations, investissements, transition écologique.
- Aider l'agriculture à répondre au défi climatique : https://www.bourgognefranchecomte.fr/aider-lagriculture-repondre-au-defi-climatique — aides climat (gel, sécheresse, calamités).
- Installation/transmission (DJA) : aucune page régionale stable trouvée en 200 sur bourgognefranchecomte.fr le 06/12 ; la DJA passe par europe-bfc.eu / DRAAF (non vérifiés).

### Côte-d'Or (code 21)

- Agriculteurs : https://www.cotedor.fr/agriculteurs — « Faire Face, ENSEMBLE » (agriculteurs en difficulté), aide au stockage d'eau de pluie, promotion des produits locaux, soutien après le gel.
- Agriculture, aménagement rural et filières : https://www.cotedor.fr/votre-service/amenagement-et-animation-des-territoires/agriculture-amenagement-rural-et-filiere — cadre et accord 2026-2030 avec la Chambre d'agriculture ; les fiches d'aides sont sous https://www.cotedor.fr/aide/... (élevage ovin/caprin, stockage fourrages, agroforesterie).

### Doubs (code 25)

- Activités agricoles et forestières : https://www.doubs.fr/index.php/activites-agricoles-et-forestieres — cofinancement de dispositifs régionaux : bâtiments d'élevage, effluents, énergie, transition agro-écologique, diversification, exploitations en difficulté, santé animale.

### Jura (code 39)

- Agriculture et forêt, politique agricole : https://www.jura.fr/politique-agricole/politique-agricole/ — « Avenir Agriculture Jura », cofinancement du programme de développement rural (bâtiments d'élevage, intrants, énergie, diversification).
- Avenir Agriculture Jura : https://www.jura.fr/politique-agricole/avenir-agriculture-jura/ — plan d'ensemble (remplacement, foncier, soutien aux organisations).

### Nièvre (code 58)

- Agriculture : https://nievre.fr/cadre-de-vie/amenagement-developpement-territoires/agriculture-alimentation-espace-rural/agriculture/ — contrat de projet individuel (3 000 à 14 000 €), cofinancement PSN (élevage, diversification, agroécologie), parts de CUMA des jeunes agriculteurs, espaces test, exploitations en difficulté.

### Haute-Saône (code 70)

- Guide des aides du Département : https://www.haute-saone.fr/index.php/nos-e-services/guide-des-aides/ — aucune aide aux exploitations trouvée le 06/12 (guide PDF de 185 pages sans filtre ; la rubrique ne cite ni agriculture ni agriculteurs ; les anciennes aides diversification/installation relèvent du programme 2015-2020).

### Saône-et-Loire (code 71)

- Guide des aides (filtre bénéficiaires « Agriculteurs et viticulteurs », thématique « Agriculture ») : https://www.saoneetloire.fr/guide-des-aides/ — 81 aides ; récupérateurs d'eau de pluie (65 %, plafond 35 000 €), abondement aux aides régionales haies/vergers (80 %). Attention : l'ancien domaine saoneetloire71.fr n'affiche qu'une page par défaut ; le site vivant est saoneetloire.fr.
- Rubrique Agriculture : https://www.saoneetloire.fr/nos-actions/agriculture/ — replantation de vignes (30 %, plafond 2 500 €), récupérateurs d'eau, solidarité et santé des exploitants.

### Yonne (code 89)

- Environnement / Agriculture, notre mission : https://www.yonne.fr/mon-quotidien/environnement-agriculture-notre-mission/ — cofinancement FEADER 2023-2027 (modernisation des élevages, diversification, transitions agroécologiques, 440 000 €/an), maillage vétérinaire ; pas de barème détaillé.
- Actualité aide d'urgence 500 000 € aux agriculteurs en difficulté (délibération de mise en œuvre prévue en décembre 2026) : https://www.yonne.fr/2026/10/27/le-departement-de-lyonne-mobilise-500-000-e-pour-soutenir-les-agriculteurs-en-difficulte/

### Territoire de Belfort (code 90)

- Le Département engagé pour une agriculture locale et durable : https://www.territoiredebelfort.fr/actualites/le-departement-engage-pour-une-agriculture-locale-et-durable — cofinancement FEADER 2023-2027 avec la Région (35 000 €/an : élevage, diversification), petits équipements hors FEADER, couverts d'interculture. Aucune page « liste des aides » stable trouvée le 06/12 (page d'actualité, la seule aide agricole décrite).

## Région Bretagne (code 53)

- Aides agriculture : https://www.bretagne.bzh/actions/economie-emploi/agriculture-agroalimentaire/ — Agri'Invest (investissements), Agri Install / Agri Transmission, contrat de transition agroécologique, bio. ATTENTION : cette adresse (vue dans les résultats de recherche) répond 403 à curl et à WebFetch (blocage anti-robot), donc NON vérifiée en 200 le 06/12 ; le robot de veille risque de ne pas pouvoir la lire.

### Côtes-d'Armor (code 22)

- Agriculture : https://www.cotesdarmor.fr/vos-services/agriculture — aides du Département aux agriculteurs.

### Finistère (code 29)

- Agriculture et alimentation : https://www.finistere.fr/aides-et-services/economie-attractivite/agriculture-et-alimentation/ — aides du Département aux agriculteurs.

### Ille-et-Vilaine (code 35)

- Agriculture : https://www.ille-et-vilaine.fr/agriculture — aides du Département aux agriculteurs.

### Morbihan (code 56)

- Rechercher une aide : https://www.morbihan.fr/aides-et-services/rechercher-une-aide — aucune aide aux exploitations trouvée le 06/12.

## Région Centre-Val de Loire (code 24)

- Guide des aides de la Région (filtre « Agriculteurs ») : https://www.centre-valdeloire.fr/le-guide-des-aides-de-la-region-centre-val-de-loire — catalogue de 82 aides, filtrable par profil Agriculteurs / thème Agriculture (filières, projets collectifs, modernisation).
- Installation des nouveaux agriculteurs : https://www.centre-valdeloire.fr/le-guide-des-aides-de-la-region-centre-val-de-loire/installation-des-nouveaux-agriculteurs — Dotation Nouvel Agriculteur (installation).

### Cher (code 18)

- Aucune page d'aides aux exploitations trouvée le 06/12 : le site du Département (https://www.departement18.fr/ répond 200) n'a pas de rubrique agriculture visible ; cher.fr ne répond pas. Le Département a un dispositif installation / bâtiments d'élevage (documents de 2017 à 2022) mais sans page de présentation retrouvée.

### Eure-et-Loir (code 28)

- Aucune page d'aides aux exploitations trouvée le 06/12 : eurelien.fr (200) ne présente que des actualités (circuits courts, restauration collective), pas de liste d'aides aux agriculteurs.

### Indre (code 36)

- Aucune aide aux exploitations trouvée le 06/12 : https://www.indre.fr/ (200) ; le Département n'a que des vœux de soutien et le Fonds d'Action Rurale réservé aux communes.

### Indre-et-Loire (code 37)

- Aide du Département à la diversification agricole (25 % des investissements) : https://www.touraine.fr/mes-services-au-quotidien/insertion-emploi/investir-en-touraine.html — seule aide aux agriculteurs de la page, relais quand le projet n'est pas finançable par la Région.

### Loir-et-Cher (code 41)

- Arbres et haies 41 (plantations, agriculteurs éligibles, taux majoré en élevage) : https://www.departement41.fr/au-quotidien/environnement/etre-accompagne-environnement/arbres-et-haies-41-plantons-pour-demain/ — seule aide ouverte aux exploitations trouvée le 06/12 ; l'ancienne page « secteur agricole et viticole » donne 404.

### Loiret (code 45)

- Aides du Département : https://www.loiret.fr/connaitre-les-aides — liste générale ; aucune page dédiée aux exploitations trouvée le 06/12. Article sur les aides à l'investissement agricole cofinancées FEADER : https://www.loiret.fr/actualite/les-agriculteurs-loiretains-investissent-pour-moderniser-et-perenniser-leurs

## Région Normandie (code 28)

- Agriculture (liste des aides, installation, investissement, garantie) : https://www.normandie.fr/agriculture — Normandie Démarrage Installation, Normandie Agriculture Investissement, garantie Agri, contrat de parrainage. ATTENTION : répond 403 à curl et à WebFetch (blocage anti-robot), donc NON vérifiée en 200 le 06/12.
- Dépôt des demandes d'aides (portail officiel de la Région) : https://monespace-aides.normandie.fr — répond 200 ; c'est le guichet, pas la liste des aides.

### Calvados (code 14)

- Aide du Département pour un projet agricole inférieur à 10 000 € HT : https://www.calvados.fr/contents/fiche/fiches-aide--services/aide-pour-un-projet-agricole-inf.html — petits investissements (40 %, bonifié bio / HVE).
- Page d'ensemble « Le Département au plus près des agriculteurs » : https://www.calvados.fr/accueil/le-departement/routes-environnement--territoire/agriculture--activites-maritimes/le-departement-au-plus-pres-des.html — politique agricole du Département.

### Eure (code 27)

- Aucune page trouvée le 06/12 : eure.fr ne répond pas à curl (connexion impossible) et la recherche n'a donné aucune page d'aides aux exploitations (le portail agencedelaruralite-eure.fr/centre-de-ressources/aides-departementales/ donne 404).

### Manche (code 50)

- Guide des aides, petits investissements des exploitations agricoles : https://www.manche.fr/guide-des-aides/aide-sur-les-petits-investissements-des-exploitations-agricoles/ — 40 à 60 % pour des projets de 1 500 à 10 000 € HT. ATTENTION : manche.fr répond 403 à curl (blocage anti-robot), NON vérifiée en 200 le 06/12.

### Orne (code 61)

- Agriculture (panorama des aides du Département) : https://www.orne.fr/services/panorama-economique/agriculture — aide aux petits investissements (1 000 à 10 000 € HT), prophylaxie, comices, installation des jeunes ; prochaines demandes à partir du 01/01/2027.

### Seine-Maritime (code 76)

- Aucune adresse vérifiée le 06/12 : seinemaritime.fr ne répond pas à curl (délai dépassé / connexion impossible). Pages vues dans les résultats de recherche mais non vérifiées (à revérifier plus tard) : https://www.seinemaritime.fr/guide-des-aides/mon-cadre-de-vie/aides-aux-communes/guide-des-aides/agriculture-et-peche/ (guide des aides agriculture et pêche ; petits investissements matériels de moins de 10 000 €).

## Région Pays de la Loire (code 52)

- Liste des aides agriculture : https://www.paysdelaloire.fr/les-aides?thematique%5B%5D=48 — DJA, PCAE élevage et
  végétal (deux appels par an), plan canicule, bocage, Pass bio… Si le filtre n'affiche pas tout, lire aussi
  https://www.paysdelaloire.fr/les-aides.
- Installation : https://www.paysdelaloire.fr/economie-et-innovation/creer-reprendre-transmettre/creer-reprendre-transmettre-mon-activite-agricole-halieutique-foret
- DRAAF (bio) : https://draaf.pays-de-la-loire.agriculture.gouv.fr/conversion-et-maintien-en-agriculture-biologique-a195.html
  — arrêtés et notices de la conversion et du maintien en bio, campagne par campagne.

### Loire-Atlantique (code 44)

- Accompagnement des agriculteurs en difficulté : https://www.loire-atlantique.fr/44/amenagement-economie/accompagnement-des-agriculteurs-en-difficulte/c_1302486 — seule aide aux exploitations ouverte trouvée le 06/12 (aide à la transformation à la ferme visible seulement dans des délibérations, pas sur une page de guide).

### Maine-et-Loire (code 49)

- Aide à la transformation et à la commercialisation de produits agricoles à la ferme : https://www.maine-et-loire.fr/aides-et-services/professionnels/guide-des-aides/aide-a-la-transformation-et-la-commercialisation-de-produits-agricoles — projets de moins de 50 000 €, 30 à 40 % ; période de dépôt 15/04 au 31/08/2026 passée.
- Soutenir l'agriculture en Anjou : https://www.maine-et-loire.fr/conseil-departemental/missions/environnement-et-developpement-durable/soutenir-lagriculture-en-anjou — présentation de la politique agricole du Département.

### Mayenne (code 53)

- May Aides (catalogue des aides du Département) : https://lamayenne.fr/may-aides — contient les aides à la transformation à la ferme, au stage de parrainage, etc.
- Aide à l'installation des jeunes agriculteurs : https://www.lamayenne.fr/service/aide-linstallation-des-jeunes-agriculteurs — installation.

### Sarthe (code 72)

- Agriculture : https://www.sarthe.fr/developpement-territoires-environnement/agriculture — stage préparatoire à l'installation, transformation à la ferme, bocage, méthanisation (fiches téléchargeables).

### Vendée (code 85)

- Aides du Département pour les producteurs : https://www.vendee.fr/amenager-et-preserver-leur-cadre-de-vie/garantir-les-conditions-de-reussite-des-entreprises/pour-les-producteurs
  — installation, transformation, haies, agroforesterie… Ne garder que les aides dont la page dit qu'elles sont
  ouvertes aux exploitations agricoles.

## Région Grand Est (code 44)

- Aides agriculture : https://www.grandest.fr/vos-aides-regionales/ — liste générale des aides régionales, filtrable par thématique « Agriculture, Viticulture et Forêt » (Ambition Éleveurs, conseil à l'installation, etc.).
- Installation : https://www.grandest.fr/vos-aides-regionales/installation-agriculture/ — aide à l'installation en agriculture (AIA), 18-40 ans, jusqu'à 44 000 €, FEADER + Région, dépôt sur Euro-PAC.
- Fonds européens agricoles : https://beeurope.grandest.fr/aides/ — guide des appels FEADER (MAEC, Ambition Éleveurs investissements et conseil, etc.).

### Ardennes (code 08)

- Aucune aide directe aux exploitations trouvée le 06/12 : https://www.cd08.fr/amenagements-fonciers-agricoles-forestiers-et-environnementaux — le Département finance surtout la Chambre d'agriculture et pilote les aménagements fonciers (AFAFE).

### Aube (code 10)

- Aucune aide aux exploitations trouvée le 06/12 : https://www.aube.fr/guide-des-aides/ — guide des aides du Département (58 fiches, aucune agricole repérée, hors RSA et emploi saisonnier dans les vignes).

### Marne (code 51)

- Aucune aide aux exploitations trouvée le 06/12 : https://www.marne.fr/partenariats-et-soutiens — page partenariats et fonds européens (FEADER) ; pas de liste d'aides agricoles du Département.

### Haute-Marne (code 52)

- Aides du Département aux agriculteurs : https://haute-marne.fr/accueil/vous-et-nous/guide-des-aides/ — guide des aides, rubrique agriculture : modernisation et diversification des exploitations, eau pour maraîchage et arboriculture, plan loup, aménagement foncier.
- Page agriculture : https://haute-marne.fr/agriculture/ — rubrique agriculture du Département.

### Meurthe-et-Moselle (code 54)

- Aucune aide aux exploitations trouvée le 06/12 : https://www.meurthe-et-moselle.fr/agriculture — « soutien ciblé au monde agricole » par une charte avec une quinzaine de structures agricoles ; pas d'aide à une exploitation.

### Meuse (code 55)

- Aides du Département aux agriculteurs : https://www.meuse.fr/le-departement/agit-pour-vous/transition-ecologique/agriculture-et-circuits-courts — soutien à l'investissement pour une agriculture résiliente (exploitants), et promotion de l'agriculture meusienne (associations).

### Moselle (code 57)

- Aides départementales agricoles : https://www.moselle.fr/jcms/pl_38224/fr/aides-departementales-agricoles — 14 aides : installation, élevage, filières végétales, pisciculture, transformation, MAEC, viticulture, haies, énergie.

### Bas-Rhin (code 67) et Haut-Rhin (code 68) — Collectivité européenne d'Alsace

- Aucune liste d'aides aux exploitations trouvée le 06/12 : https://www.alsace.eu/aides-et-services/environnement/plan-gestion-l-espace-rural-et-periurbain-gerplan/ — GERPLAN (agro-environnement, haies, vergers), seule page d'aide ouverte aux exploitants repérée ; la rubrique « aides et services » n'a pas de volet agriculture.

### Vosges (code 88)

- Aides du Département (thème Économie, Agriculture et Tourisme) : https://www.vosges.fr/dispositifs/?territoire%5B%5D=economie-34 — soutien aux investissements à l'installation (SDIA), soutien à l'agriculture biologique (SDAB), aide aux associations agricoles.

## Région Hauts-de-France (code 32)

- Aides agriculture : https://www.hautsdefrance.fr/agriculteurs-aides-projets/ — avance remboursable à 0 % pour investissements et fonds régional de garantie des prêts.
- Guide des aides (filtre « Agriculture et Développement rural ») : https://guide-aides.hautsdefrance.fr/ — installation (ARSI, Activ'ton installation), Pass'Agri filières, prêt à taux réduit, Cap Fil'Agri.

### Aisne (code 02)

- Soutien à l'agriculture : https://aisne.com/votre-service/environnement-eau-agriculture/soutien-lagriculture — investissements élevage et environnement, circuits courts, agriculture durable, agriculteurs en difficulté.
- Aides aux agriculteurs (diversification) : https://aisne.com/aides/aides-aux-agriculteurs-dans-cadre-diversification-agricole-creation-valeur-ajoutee-developpement-circuits-courts — diversification, valeur ajoutée, circuits courts.

### Nord (code 59)

- Ce que fait le Département pour l'agriculture : https://info.lenord.fr/ce-que-le-departement-du-nord-fait-pour-lagriculture — Pass'Agri filière (2 000 à 30 000 € HT, enveloppe 200 000 €/an), RSA et salaire agricole. La page de service « Aides aux investissements agricoles » (services.lenord.fr) boucle en redirection, non vérifiée à 200.

### Oise (code 60)

- Aucune adresse vérifiée : oise.fr répond 403 aux contrôles automatiques (curl et WebFetch). La page vue dans les résultats de recherche est https://www.oise.fr/actions/environnement/agriculture (non vérifiée, aides diversification, incendies agricoles, parcs de contention) ; à tester depuis un navigateur.

### Pas-de-Calais (code 62)

- Aides agricoles du Département (page générale ruralité) : https://www.pasdecalais.fr/le-departement-du-pas-de-calais-et-la-realite-de-la-ruralite — aides directes à des projets agricoles locaux (140 000 € en 2024-2025), appui aux agriculteurs en difficulté via la Chambre d'agriculture ; pas de page « liste des aides » dédiée trouvée le 06/12.

### Somme (code 80)

- Aides du Département au monde agricole : https://www.somme.fr/services/agriculture/aides-au-monde-agricole/ — Pass'Agri filières, investissements agricoles et agroalimentaires, travaux connexes, méthanisation.

## Région Île-de-France (code 11)

- Aides agriculture : https://www.iledefrance.fr/tous-les-services/ma-region-pres-de-chez-moi/economie/agriculture — liste des actions et aides agricoles de la Région (certification bio, Bio+, investissements, FEADER).
- Installation / transmission : https://www.iledefrance.fr/toutes-les-actualites/agriculture-30-000-euros-pour-accompagner-la-transmission-des-exploitations — aide cédant/repreneur et installation (dotation jeunes agriculteurs relevée).
- Pacte agricole : https://www.iledefrance.fr/toutes-les-actualites/150-millions-deuros-daides-lagriculture-francilienne-avec-le-nouveau-pacte-agricole — vue d'ensemble des aides régionales aux exploitations.
- Aide rebond 2026 : https://www.iledefrance.fr/aides-et-appels-a-projets/aide-rebond-pour-les-exploitations-agricoles-franciliennes — aide à la trésorerie des exploitations fragilisées.

### Paris (code 75)

- Aucune aide aux exploitations trouvée le 06/12 : https://www.paris.fr/pages/agriculture-urbaine-paris-seme-soutient-13-nouveaux-projets-22292 — « Paris Sème », appel à projets d'agriculture urbaine (serres, matériel) ; pas d'aide aux exploitations agricoles classiques.

### Seine-et-Marne (code 77)

- Soutien aux filières agricoles : https://seine-et-marne.fr/fr/soutien-aux-filieres-agricoles-et-forestieres-de-seine-et-marne — paiements agro-environnementaux (MAEC), matériel de réduction des intrants, aide rebond et indemnités exceptionnelles de crise.
- Page agriculture : https://www.seine-et-marne.fr/fr/agriculture — rubrique agriculture du Département.

### Yvelines (code 78)

- Politique agricole « Vision 2027 » : https://www.yvelines.fr/economie-et-emploi/economie/agriculture-alimentation-et-circuit-court/vision-2027-la-nouvelle-politique-agricole-et-alimentaire-des-yvelines/ — 8 dispositifs d'aide (investissements, diversification, transformation), seul le titre de la page est lisible par robot.
- Rubrique agriculture : https://www.yvelines.fr/economie-et-emploi/economie/agriculture-alimentation-et-circuit-court/ — page d'entrée de la politique agricole.

### Essonne (code 91)

- Aucune page dédiée vérifiée le 06/12 : https://www.essonne.fr — le Département a un dispositif « Investissement en faveur de l'agriculture » (délibérations de commission permanente), mais sa page n'a pas répondu 200 (anciennes adresses en 404) ; à rechercher dans le site.

### Hauts-de-Seine (code 92)

- Aucune page d'aides aux exploitations trouvée : département urbain, seulement de la coopération internationale agricole et la participation au Salon de l'agriculture ; pas de guide agricole.

### Seine-Saint-Denis (code 93)

- Aucune aide aux exploitations trouvée le 06/12 : https://seinesaintdenis.fr/Terre-en-partage — agriculture urbaine (foncier mis à disposition, Parisculteurs, Cité maraîchère).

### Val-de-Marne (code 94)

- Aucune aide directe aux exploitations trouvée le 06/12 : https://www.valdemarne.fr/le-conseil-departemental/economie/emploi/soutenir-lactivite-economique-et-le-developpement-territorial/le-soutien-a-lagriculture — politique de soutien à l'agriculture (charte, partenariat avec la Région pour la modernisation, protection des terres) sans montants.

### Val-d'Oise (code 95)

- Aides à l'investissement agricole : https://www.valdoise.fr/actualite/2443/175-des-aides-a-l-investissement-agricole.htm — aides à l'investissement des exploitations (environnement, diversification, arboriculture) ; contenu lisible seulement par navigateur (redirection).
- Page agriculture : https://www.valdoise.fr/144-l-agriculture.htm — stratégie agricole du Département (redirection automatique).

## Région Nouvelle-Aquitaine (code 75)

- Aides agriculture : https://les-aides.nouvelle-aquitaine.fr/agriculture — guide des aides de la Région (liste de 23 dispositifs mélangés, dont beaucoup agricoles : installation, CUMA, irrigation, fonds d'urgence élevage, réorientation viticole ; certaines aides ne concernent pas les exploitations, à filtrer). Pas de page « installation » séparée trouvée en 200 ; l'installation est dans cette même liste.

### Charente (code 16)

- Aides du Département aux agriculteurs : https://www.lacharente.fr/en-charente/les-actions-du-departement/developpement-local — soutien aux organismes agricoles, promotion de la filière élevage, aménagement foncier (AFAFE, échanges de parcelles), haies et arbres ; dépôt des demandes sur https://subventions16.lacharente.fr/ (200). Peu d'aides directes aux exploitations : aucune aide directe aux exploitations trouvée le 06/12.

### Charente-Maritime (code 17)

- Aides du Département aux agriculteurs : https://la.charente-maritime.fr/vos-demarches/agriculteurs — liste des fiches d'aides pour agriculteurs : aide à l'installation en agriculture (moins de 3 ans), restructuration parcellaire liée à l'aménagement foncier (l'aide à l'installation en aquaculture n'est pas pour les exploitations agricoles).
- Fiche détaillée : https://la.charente-maritime.fr/fiches-aides/aide-linstallation-en-agriculture — aide à l'installation en agriculture.

### Corrèze (code 19)

- Aides agricoles du Département : https://www.correze.fr/nos-missions/developpement-des-territoires/le-soutien-aux-territoires/les-aides-agricoles — aide aux investissements dans les exploitations agricoles (régime SA.50388, versée sur factures acquittées) ; l'aide à l'événementiel agricole est pour les organisateurs d'événements, pas pour les exploitations.

### Creuse (code 23)

- Aides du Département (rubrique Agriculture) : https://www.creuse.fr/Les-aides-du-Departement — soutien aux investissements des CUMA, comices agricoles et foires ; aucune aide directe aux exploitations (hors CUMA) trouvée le 06/12.
- Soutien au monde agricole : https://www.creuse.fr/Le-Departement-en-soutien-au-monde-agricole — aide santé animale aux éleveurs (analyses du cheptel via GDS Creuse, maladies bovines, vaccins).

### Dordogne (code 24)

- Aides à l'investissement agricole : https://demarches.dordogne.fr/guides-des-aides/dgatd/dde/aides-agriculture/ — guide des aides : investissement agricole (filière animale, végétale, circuits courts, projet innovant), taux 25 à 40 %, plafond 7 500 € par dossier, dépôt toute l'année.
- Catalogue général des aides : https://aides.dordogne.fr/catalogue/ — catalogue de toutes les aides du Département (dont agriculture).

### Gironde (code 33)

- Aides agriculture du Département : https://www.gironde.fr/aides-agri — redirige vers la page « alimentation saine, locale et durable » (200) : agriculture biologique et pratiques environnementales, circuits courts, foncier agricole ; les aides aux exploitations (viticulture « zéro herbicide/CMR/SDHI », investissements jusqu'à 40 %, haies, remplacement) sont détaillées sur la page https://www.gironde.fr/economie-locale/agriculture, qui répond 403 aux robots (curl) : à ne pas utiliser telle quelle.

### Landes (code 40)

- Aucune adresse vérifiable : le site www.landes.fr répond 403 à curl (accueil, /agriculture, /toutes-nos-aides, avec ou sans en-tête de navigateur). Pages connues par recherche, non vérifiées : https://www.landes.fr/agriculture et https://www.landes.fr/toutes-nos-aides (petits investissements en élevage, CUMA, transformation et vente directe). Le robot de veille ne pourra probablement pas lire ce site.

### Lot-et-Garonne (code 47)

- Subventions départementales (filtre Agriculture) : https://www.lotetgaronne.fr/vivre/trouver-une-aide/consultez-les-subventions-departementales — moteur de 70 subventions, 12 « Agriculture » : protection contre le gel en arboriculture, réserves d'eau, installations fixes d'irrigation, aide forfaitaire à l'installation (fiche PDF sur le site). Page « filières agricoles » : https://www.lotetgaronne.fr/nos-services/produits-agricoles/filieres-agricoles (bonification apiculture, promotion).

### Pyrénées-Atlantiques (code 64)

- Développement rural et agricole : https://www.le64.fr/developpement-rural-et-agricole — rubrique avec 5 pages d'aides : pastoralisme, filières fermières et circuits courts, aide aux jeunes agriculteurs (forfait 5 000 € en complément de la DJA), foncier agricole, mécanisation en zone de montagne.
- Aide aux jeunes agriculteurs : https://www.le64.fr/aide-aux-jeunes-agriculteurs — aide départementale à l'installation.

### Deux-Sèvres (code 79)

- L'agriculture au Département : https://www.deux-sevres.fr/nos-missions/lagriculture — Mission Agriculture, vente directe, bocages et vergers, maraîchage.
- Guide des aides (liste générale) : https://www.deux-sevres.fr/services-en-ligne/aides-et-subventions/guide-des-aides — liste de toutes les aides du Département ; filtre « Agriculture » existe, pas de contenu agricole visible sans filtre (page 1 sur 5). Fiches utiles : https://www.deux-sevres.fr/services-en-ligne/aides-et-subventions/guide-des-aides/cads-maraichage (investissements maraîchage, 40 %, 3 000 € HT) et https://www.deux-sevres.fr/services-en-ligne/aides-et-subventions/guide-des-aides/cads-bocages-et-vergers (haies et vergers, 60 %).

### Vienne (code 86)

- Agriculture et alimentation durable : https://www.lavienne86.fr/au-quotidien/environnement-agriculture/pour-une-agriculture-et-une-alimentation-durable — cofinancement départemental des aides PCAE (modernisation des élevages, plan végétal environnement, transformation et vente à la ferme), soutien aux prairies, aux agriculteurs en difficulté, santé animale ; page ancienne (convention 2017-2020 citée), à revérifier.

### Haute-Vienne (code 87)

- Le Département accompagne les agriculteurs : https://www.haute-vienne.fr/nos-actions/agriculture/le-departement-accompagne-les-agriculteurs — prime départementale à l'installation, diversification (maraîchage, petits fruits, arboriculture), aide aux CUMA, biosécurité tuberculose bovine, dispositif agri accompagnement (exploitants en difficulté).
- Rubrique générale : https://www.haute-vienne.fr/nos-actions/agriculture — page d'entrée de la rubrique agriculture.

## Région Occitanie (code 76)

- Aides agriculture (portail agriculteurs) : https://www.laregion.fr/Aux-cotes-des-agriculteurs — page classée par projet : installation (DJA, DNA, Revenu Écologique Jeunes), investissement (Pass petits investissements, eau agricole), pratiques durables (MAEC, Contrat Agriculture Durable), pastoralisme, agritourisme, dispositif DNC ; pointe vers la liste complète de 66 aides.
- Installation (DJA) : https://www.laregion.fr/Dotation-Jeune-Agriculteur-FEADER-23-27 — Dotation Jeune Agriculteur.
- Investissements : https://www.laregion.fr/Investissements-exploitations-agricoles-FEADER23-27 — aide globale aux investissements des exploitations (dépôt complet à partir du 03/09/2026 d'après le portail).
- Liste générale des aides et appels à projets de la Région : https://www.laregion.fr/Les-aides-et-appels-a-projets — filtrable par thème Agriculture et alimentation.

### Ariège (code 09)

- Agriculture au Département : https://ariege.fr/nos-actions/environnement/agriculture/ — subventions aux fédérations, associations et organismes agricoles, soutien au pastoralisme (cofinancement Région) ; aucune aide aux exploitations trouvée le 06/12.
- Guide des aides : https://ariege.fr/guide-des-aides/ — liste générale (6 pages), aucune aide agricole visible en page 1, pas de filtre agriculture.

### Aude (code 11)

- Pour les agriculteurs : https://www.aude.fr/pour-les-agriculteurs — la page répond 200 à curl mais renvoie une « vérification de sécurité » avec captcha au lieu du contenu (idem pour https://www.aude.fr/je-contribue-une-agriculture-durable) : lecture impossible pour un robot, contenu non vérifié (recherches : aides gel, hydraulique agricole, viticulture « Ma vigne au naturel »).

### Aveyron (code 12)

- Agriculture au Département : https://aveyron.fr/pages/agriculture — rubrique agriculture (200) ; soutien aux acteurs agricoles, transmission-installation, échanges amiables de parcelles ; aucune aide directe aux exploitations trouvée le 06/12 (pas lisible avec WebFetch : erreur de certificat).

### Gard (code 30)

- Environnement et agriculture : https://www.gard.fr/mes-demarches/pour-lenvironnement-et-lagriculture — deux fiches : https://www.gard.fr/mes-demarches/pour-lenvironnement-et-lagriculture/lhydraulique-agricole (aides à l'hydraulique agricole) et https://www.gard.fr/mes-demarches/pour-lenvironnement-et-lagriculture/sadapter-au-changement-climatique ; contenu des fiches non lu en détail ; pas de liste d'aides aux exploitations visible sur la page principale.

### Haute-Garonne (code 31)

- Aide départementale aux petits investissements agricoles : https://www.haute-garonne.fr/aide-departementale-aux-petits-investissements-agricoles — aide aux exploitations (petits investissements).
- Aide aux nouveaux installés : https://www.haute-garonne.fr/aide-departementale-aux-nouveaux-installes-agricoles — aide à l'installation.
- Page d'ensemble : https://www.haute-garonne.fr/lagriculture-en-haute-garonne — liste d'aides agricoles : haies sur parcelle agricole, hydraulique agricole, CUMA, ateliers ovins. Pas de page « liste » unique des aides agricoles trouvée. (WebFetch : erreur de certificat sur ce site, pages lues par curl.)

### Gers (code 32)

- Aides en ligne du Département (rubrique AGRICULTURE) : https://mesdemarches.gers.fr/ — liste de toutes les aides avec une section agriculture : Dotation nouvel agriculteur (forfait 1 500 €, bonus bio), Pass petit investissement (10 %), conseil pré et post-installation, parrainage CEFI. Le site gers.fr répond 500 à curl pour https://www.gers.fr/aides-infos-pratiques/agriculture (non retenu). Fiches : https://mesdemarches.gers.fr/aide-a-linstallation-dotation-nouvel-agriculteur-dna/ et https://mesdemarches.gers.fr/aide-a-linvestissement-pass-petit-investissement/ (200).

### Hérault (code 34)

- Agriculture et alimentation durables : https://herault.fr/33-agriculture-viticulture-filiere-marine.htm — circuits courts, innovation en viticulture, Hérault Irrigation 2018-2030, développement rural ; aucune aide directe aux exploitations trouvée le 06/12.
- Guide des aides et appels à projets : https://herault.fr/321-guide-des-aides-et-appels-a-projet.htm — liste générale (35 aides, 4 pages), page 1 sans aide agricole.

### Lot (code 46)

- Agriculture au Département : https://www.lot.fr/agriculture — analyses de santé animale (exonérations), accompagnement nouveaux agriculteurs, filières de qualité, produits du Lot ; aucune aide directe aux exploitations trouvée le 06/12.
- Appels à projets : https://lot.fr/appels-projets — page ancienne (appels à projets bio et circuits courts de 2020), peu fiable.

### Lozère (code 48)

- Agriculture et forêt : https://lozere.fr/solidarite-territoriale-attractivite/developpement-du-territoire/agriculture-et-foret.html — soutien aux investissements des exploitations et coopératives, cofinancement avec la Région, abattoirs, échanges amiables de parcelles, installation hors cadre familial.
- Demande de subvention : https://lozere.fr/demande-subvention — formulaire général de demande de subvention.

### Hautes-Pyrénées (code 65)

- Guide des aides 2026 : https://www.hautespyrenees.fr/publication/guide-des-aides/guides-des-aides-2026/ — guide annuel des aides du Département (livret numérique), contenu agricole non lu.
- Productions agricoles de qualité : https://www.hautespyrenees.fr/qualite-de-vie/des-productions-agricoles-de-qualite/ — page agriculture du Département ; aucune aide aux exploitations visible sur cette page le 06/12 (CUMA et améliorations pastorales cités ailleurs sur le site).

### Pyrénées-Orientales (code 66)

- Dossiers de subvention pour les agriculteurs : https://www.ledepartement66.fr/les-dossiers-de-subvention-pour-les-agriculteurs/ — plan oléicole, plan cerise, aide aux jeunes agriculteurs (PDE), raccordement eau/électricité des exploitations isolées, aide CUMA, plaquettes et signalétique ; d'autres aides « bientôt disponibles » (diversification, cultures émergentes, abreuvement).
- Rubrique agriculture : https://www.ledepartement66.fr/dossier/agriculture/ — page d'entrée.

### Tarn (code 81)

- Agriculture, viticulture et forêts : https://www.tarn.fr/votre-departement/agit-a-vos-cotes/pour-le-developpement-territorial/agriculture-viticulture-et-forets — règlements d'aide : CUMA, plantation de truffières, matériel contre la tordeuse de la grappe, échanges amiables de terres, investissements structurants.
- Page « Soutenir l'agriculture » : https://www.tarn.fr/votre-departement/agit-pour-le-territoire/pour-soutenir-lagriculture — Drive fermier, casiers connectés, Agrilocal81 ; aucune aide aux exploitations trouvée le 06/12 sur cette page.

### Tarn-et-Garonne (code 82)

- L'agriculture dans le département : https://www.tarnetgaronne.fr/services/missions/agriculture — aides citées : échanges amiables de terres (80 % des frais), assainissement des terres agricoles, CUMA, circuits courts (petits investissements), installation (moins de 50 ans), assurance grêle en arboriculture ; pas de liens directs vers des fiches.

## Région Provence-Alpes-Côte d'Azur (code 93)

- Aides agriculture : https://www.maregionsud.fr/agriculture — rubrique agriculture de la Région Sud (stratégie agricole, label 100 % Valeurs du Sud, FEADER, liens vers les aides). Répond 200 seulement avec un agent navigateur (sans, erreur de protocole HTTP/2).
- Catalogue des aides (filtre Agriculture) : https://www.maregionsud.fr/vos-aides — catalogue de toutes les aides de la Région, dont dotation jeunes agriculteurs, plan pistache, CUMA, investissements matériels. Même remarque (agent navigateur requis).

### Alpes-de-Haute-Provence (code 04)

- Aides du Département aux agriculteurs : https://www.mondepartement04.fr/economie/agriculture — politique agricole du Département (installation des jeunes, hydraulique, équipements pastoraux, circuits courts, filières de qualité) ; renvoie vers le portail des aides.
- Portail des aides et subventions : https://www.mondepartement04.fr/portail-des-aides-et-subventions — portail général des aides du Département, avec le guide des aides (dispositif « transition agro-écologique » trouvé en recherche).

### Hautes-Alpes (code 05)

- Aides du Département aux agriculteurs : https://www.hautes-alpes.fr/thematique-profil/un-agriculteur/ — guide des aides filtré « agriculteur » (rénovation du verger alpin, filière lait, desserte forestière, pastoralisme).
- Guide des aides (général) : https://www.hautes-alpes.fr/guide-des-aides/ — les 41 aides du Département, dont plusieurs agricoles.

### Alpes-Maritimes (code 06)

- Aides du Département aux agriculteurs : https://www.departement06.fr/aides-au-secteur-economique-et-touristique/agriculture-2739.html — liste des aides agricoles du Département (AIME investissement et modernisation, installation, foncier, vétérinaire, CUMA).
- Guide des aides : https://www.departement06.fr/quelles-sont-les-aides — présentation générale des aides du Département.
- Dispositif AIME : https://www.departement06.fr/guide-des-aides/aide-linvestissement-et-la-modernisation-des-exploitations-aime — aide à l'investissement des exploitations (notice en vigueur depuis le 01/03/2026).

### Bouches-du-Rhône (code 13)

- Aides du Département aux agriculteurs : https://departement13.fr/en-actions/agriculture-peche — liste des dispositifs : FDGER, investissement des installés depuis moins de 5 ans, bio, installation agro-écologique, santé animale, diversification agrotouristique, CUMA, circuits courts.
- Investissement des agriculteurs installés depuis moins de 5 ans : https://www.departement13.fr/en-actions/agriculture-peche/aide-linvestissement-pour-les-agriculteurs-installes-depuis-moins-de — fiche du dispositif 2026-2028.

### Var (code 83)

- Aides du Département aux filières agricoles : https://var.fr/fr/l-engagement-aupr%C3%A8s-des-fili%C3%A8res-agricoles-et-foresti%C3%A8res-de-niche — pastoralisme et élevage extensif, mimosa, CUMA, accompagnement à l'installation (fiches PDF par dispositif).
- Aménagement foncier agricole : https://var.fr/amenagement-foncier-agricole-et-forestier — aide aux frais d'échanges et cessions amiables de parcelles (agriculteurs professionnels).

### Vaucluse (code 84)

- Aides du Département à l'agriculture : https://www.vaucluse.fr/nos-territoires/lagriculture-vauclusienne/les-aides-a-lagriculture-568.html — agritourisme, agro-écologie et pastoralisme, investissement de modernisation, circuits courts, Graines d'avenir (jeunes agriculteurs), CUMA.

## Collectivité de Corse (code 94)

La Collectivité de Corse remplace la Région et les deux départements (2A, 2B) : ses aides ont le périmètre de la région 94.

- ODARC, aides publiques : https://www.odarc.corsica/Les-aides-publiques_r37.html — point d'entrée des aides agricoles et rurales portées par l'Office pour la Collectivité de Corse.
- ODARC, dispositifs d'aide : https://www.odarc.corsica/Les-dispositifs-d-aide_r50.html — liste stable : installation, conversion bio, aménagement rural (hydraulique, pastoral, foncier), électrification, ICHN, MAEC, modernisation des exploitations, Natura 2000, LEADER, DFCI, forêt-bois.
- ODARC, programmes : https://www.odarc.corsica/Les-programmes_r49.html — programmes d'aide auxquels les exploitations peuvent être rattachées.
- Collectivité de Corse : https://www.isula.corsica — aucune page d'aides agricoles propre trouvée ; le site renvoie vers l'ODARC (aucune aide aux exploitations hors ODARC trouvée le 06/12).

## Région Guadeloupe (code 01)

Les aides de la DAAF Guadeloupe (État) ont le périmètre de la région 01.

- FEADER 2023-2027 (Région autorité de gestion) : https://www.europe-guadeloupe.fr/les-financements-europeens/feader/ — dispositifs FEADER aux exploitations (investissement 73.01, conseil 78.01, etc.) et dépôt des demandes. Le site regionguadeloupe.fr a un certificat invalide, donc non retenu.

### Département de la Guadeloupe (code 971)

- Agriculture : https://www.cg971.fr/amenagement-cadre-de-vie/agriculture-peche/ — accès et maintien sur les terres, aide à la voirie agricole (complément FEADER), subventions aux structures agricoles.

### DAAF Guadeloupe (code 01)

- Appels à projets : https://daaf.guadeloupe.agriculture.gouv.fr/appels-a-projets-r23.html — appels à projets agricoles (investissement productif, transformation, pénibilité du travail).
- Exploitations : https://daaf.guadeloupe.agriculture.gouv.fr/exploitations-r4.html — rubrique exploitations (aides, installation, agro-écologie).

## Collectivité territoriale de Martinique (code 02)

Collectivité unique : toutes ses aides, et celles de la DAAF, ont le périmètre de la région 02.

- Collectivité territoriale de Martinique, plan agricole : https://mandature21-28.collectivitedemartinique.mq/plan-global-pour-lagriculture-et-la-peche/ — plan pour l'agriculture et la pêche (CTEA, fonds d'aide à l'installation, désenclavement des terres) ; pas une liste d'aides ouvertes.
- Collectivité territoriale de Martinique, dispositifs d'aides : https://www.collectivitedemartinique.mq/dispositifs-daides/ — aucune aide aux exploitations trouvée le 06/12 sur cette page (aides sociales, étudiants, culture, numérique) ; les aides FEADER passent par la Direction des fonds européens.
- DAAF Martinique, appels à projets : https://daaf.martinique.agriculture.gouv.fr/appels-a-projets-consultations-r23.html — appels à projets et consultations agricoles.
- DAAF Martinique, exploitations : https://daaf.martinique.agriculture.gouv.fr/exploitations-agro-ecologie-r4.html — rubrique exploitations et agro-écologie.

## Collectivité territoriale de Guyane (code 03)

Collectivité unique : toutes ses aides, et celles de la DAAF, ont le périmètre de la région 03.

- Collectivité territoriale de Guyane, fonds européens (FEADER) : https://www.europe-guyane.fr/programmes/feader/le-programme-psn-feader-23-27/ — programme FEADER 2023-2027 avec les dispositifs aux exploitations (modernisation 73.01, agroforesterie 73.02, installation DJA 75.01, DPA 75.02, DNA 75.05).
- Appels à projets en cours : https://www.europe-guyane.fr/appels-a-projets/ — appels agricoles ouverts (ex. 73.01 adaptation au changement climatique, MAEC API, LEADER).
- Le site ctguyane.fr renvoie 403 au contrôle curl standard (200 seulement avec un agent navigateur) et n'a pas de page d'aides agricoles repérée : non retenu.
- DAAF Guyane, appels à projets : https://daaf.guyane.agriculture.gouv.fr/appels-a-projets-ou-a-candidature-r23.html — appels à projets et à candidature.
- DAAF Guyane, exploitations : https://daaf.guyane.agriculture.gouv.fr/exploitations-agricoles-r4.html — rubrique exploitations agricoles.

## Région La Réunion (code 04)

- Aucune page vérifiée : regionreunion.com renvoie 403 à tout contrôle (avec ou sans agent navigateur), donc aucune adresse enregistrée. Aucune aide aux exploitations vérifiée le 06/12.

### Département de La Réunion (code 974)

- Espace agriculteur : https://www.departement974.fr/agriculteur — aides du profil agriculteur (filière ananas Victoria 2026-2028, aides agricoles en cours d'actualisation, producteurs indépendants de fruits et légumes, aides FEADER, laboratoire vétérinaire).
- Aides FEADER : https://www.departement974.fr/aide/aide-les-aides-feader-fonds-europeen-agricole-pour-developpement-rural — fiche des aides FEADER (le Département gère le FEADER à La Réunion).
- Les aides agricoles : https://www.departement974.fr/aide/aide-les-aides-agricoles-en-cours-dactualisation-2024 — fiche des aides agricoles du Département (en cours d'actualisation).

### DAAF Réunion (code 04)

- Les aides : https://daaf.reunion.agriculture.gouv.fr/les-aides-r247.html — rubrique des aides agricoles (MAEC, bio, PAC).
- Les appels à projets : https://daaf.reunion.agriculture.gouv.fr/les-appels-a-projets-r911.html — appels à projets agricoles.

## Mayotte (code 06)

Département-Région : toutes ses aides, et celles de la DAAF, ont le périmètre de la région 06.

- Département de Mayotte, soutien à l'agriculture : https://www.mayotte.fr/actualite/mwana-credits-un-nouveau-soutien-concret-pour-lagriculture-mahoraise — dispositif Mwana Crédits (subvention couplée à un prêt, petites exploitations) ; c'est une actualité, aucune page « liste des aides » trouvée sur mayotte.fr le 06/12 (la page de la direction agriculture DAPF répond 404).
- DAAF Mayotte, appels à projets : https://daaf.mayotte.agriculture.gouv.fr/appel-a-projets-r107.html — appels à projets agricoles.
- DAAF Mayotte, aides conjoncturelles : https://daaf.mayotte.agriculture.gouv.fr/aides-conjoncturelles-r222.html — aides exceptionnelles aux exploitations.
- DAAF Mayotte, FEADER 2023-2027 : https://daaf.mayotte.agriculture.gouv.fr/programmation-2023-2027-r177.html — programmation FEADER en cours.

# Agences et offices de l'eau

Une entrée par région couverte (voir `robot.md`). « En partie » : le résumé dit pour quel bassin.

## Agence de l'eau Adour-Garonne (site « Eau Grand Sud-Ouest »)

- Aides pour les agriculteurs : https://eau-grandsudouest.fr/aides-financieres/agriculture-accompagnement-filieres-agricoles — aides du 12e programme : conversion bio, paiements pour services environnementaux, filières bas intrants, conseil et animation, économies d'eau.
- Régions couvertes (périmètre du bassin, non vérifié page par page) : 75 (en partie), 76 (en partie), 84 (en partie)

## Agence de l'eau Artois-Picardie

- Aides pour les agriculteurs : https://www.eau-artois-picardie.fr/cibles/agriculteur — espace agriculteur : « quelles aides pour quelles actions », aides attribuées, PMAZH (maintien de l'agriculture en zones humides).
- Programme d'intervention 2025-2030 : https://www.eau-artois-picardie.fr/12eme-programme-dintervention-2025-2030 — règles et taux du 12e programme.
- Régions couvertes : 32 (en partie)

## Agence de l'eau Loire-Bretagne

- Aides pour les agriculteurs : https://aides-redevances.eau-loire-bretagne.fr/home/aides/acteurs-agricoles/aides-pour-les-acteurs-agricoles.html — répond 200 (adresse déjà connue, contenu non relu).
- Régions couvertes (périmètre du bassin, non vérifié page par page) : 52 (en entier), 53 (en entier), 24 (en partie), 28 (en partie), 75 (en partie), 84 (en partie), 27 (en partie), 76 (en partie)

## Agence de l'eau Rhin-Meuse

- Aides pour les agriculteurs : https://www.eau-rhin-meuse.fr/index.php/nos-aides — page « Nos aides » avec le guide des aides aux agriculteurs (PDF, mai 2025).
- Réduction des pollutions agricoles : https://www.eau-rhin-meuse.fr/accueil/nos-priorites-face-au-changement-climatique/reduction-des-pollutions-agricoles — priorités et aides agricoles.
- Plans de soutien à l'élevage à l'herbe : https://www.eau-rhin-meuse.fr/plans-de-soutien-lelevage-lherbe — soutien aux éleveurs herbagers.
- Régions couvertes : 44 (en partie)

## Agence de l'eau Rhône-Méditerranée-Corse

- Aides pour les agriculteurs : https://www.eaurmc.fr/jcms/gbr_5905/fr/agriculteurs — espace agriculteurs (12e programme : bio, MAEC, PSE, groupes d'agriculteurs, sobriété en eau).
- Aides financières : https://www.eaurmc.fr/jcms/vmr_43663/fr/aides-financieres — types d'aides de l'agence.
- Régions couvertes (périmètre du bassin, non vérifié page par page) : 93 (en entier), 94 (en entier), 84 (en partie), 27 (en partie), 44 (en partie), 76 (en partie)

## Agence de l'eau Seine-Normandie

- Aides pour les agriculteurs : https://www.eau-seine-normandie.fr/agriculteur — espace agriculteur du programme Eau, Climat et Biodiversité 2025-2030.
- Aides financières agricoles : https://www.eau-seine-normandie.fr/agriculteurs/aides-financieres-du-programme-eau-climat-biodiversite — présentation des aides aux agriculteurs, filières bas niveau d'intrants.
- Régions couvertes (périmètre du bassin, non vérifié page par page) : 11 (en entier), 28 (en partie), 32 (en partie), 44 (en partie), 27 (en partie), 24 (en partie)

## Offices de l'eau d'outre-mer

- Office de l'eau Réunion : https://www.eaureunion.fr/eau-financement/demande-de-subvention — page générale des subventions ; aucune aide aux exploitations agricoles trouvée le 06/12 (la seule mention agricole exclut le secteur agricole du de minimis).
- Office de l'eau Martinique : https://www.eaumartinique.fr/plan-du-site/ — aucune page d'aides aux agriculteurs trouvée le 06/12.
- Office de l'eau Guadeloupe : aucune adresse répondant 200 trouvée, donc aucune page enregistrée.
- Office de l'eau Guyane : aucune adresse répondant 200 trouvée, donc aucune page enregistrée.
- Mayotte : pas d'office de l'eau trouvé ; aucune page.
