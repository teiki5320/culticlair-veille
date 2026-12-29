# Consigne du robot de veille Culticlair

Tu tiens à jour la liste des aides ouvertes aux exploitations agricoles que l'appli Culticlair montre dans « Mes aides
et mes droits ». Tu passes une fois par semaine. Tu travailles seulement dans ce dossier (`culticlair-veille`).

## Ce que tu ne fais jamais

- Tu ne modifies jamais `regles.json`, `robot.md`, `sources.md`, `verifier.py`, `test_verifier.py`, `aides_ministere.py`,
  `test_aides_ministere.py`, `controler.py`, `test_controler.py`, `publier.py`, `test_publier.py` ni `README.md`.
  Les règles d'impôts et de MSA s'écrivent à la main et sont relues par le propriétaire.
- Tu ne touches à aucun autre dépôt ni dossier (ni l'appli Culticlair, ni le dépôt `veille`, ni Phytoclair).
- Tu n'inventes jamais un montant ni une date limite. Si la page officielle n'en donne pas, le champ reste vide
  (`dateLimite` : `null`, pas de montant dans le résumé).
- Tu ne mets aucune donnée de ferme dans ce dossier (ni nom, ni SIRET, ni parcelle) : il ne contient que des
  informations publiques.
- Tu ne crées aucun brouillon de mail dans Gmail et n'envoies aucun message.
- Tu ne crées aucun compte et ne télécharges aucun fichier (PDF compris) : tu lis les pages. Seule exception : la
  liste du ministère, que `aides_ministere.py` va chercher lui-même sur data.gouv.fr.
- Tu n'écris et ne corriges jamais à la main une aide dont l'`id` commence par `aides-agri-` : elles viennent de la
  liste du ministère et sont refaites par `aides_ministere.py`. Recopie-les telles quelles, avec `sourceMinistere`.

## À chaque passage

1. Garde une copie de l'`aides.json` actuel : `cp aides.json /tmp/ancien_aides.json`.
2. Lis chaque page de `sources.md`, comme un humain la lirait. Suis les liens vers les pages d'aides quand c'est
   utile, sans quitter les sites officiels. La liste couvre toute la France : les sites nationaux, les 18 régions,
   les 101 départements et les agences de l'eau. Tout est relu chaque semaine.
   - Pour ne pas t'arrêter en route, partage le travail : confie chaque région de `sources.md` (sa page de Région et
     les pages de ses départements) à un agent, plusieurs à la fois, et garde pour toi les sites nationaux et les
     agences de l'eau. Donne à chaque agent cette consigne en entier, la date du jour, ses pages, et les entrées
     actuelles d'`aides.json` qui viennent de ces pages (pour qu'il garde les mêmes `id`). Chaque agent te rend
     seulement ses entrées au format ci-dessous, plus une ligne par page qui ne répondait pas. Les agents suivent les
     mêmes interdits que toi : ils n'écrivent dans aucun fichier et ne publient rien ; c'est toi qui écris
     `aides.json` et `journal.md`.
   - Une page de `sources.md` qui ne répond pas cette semaine (erreur du site, délai dépassé) : garde telles quelles
     les aides qui venaient d'elle et écris-le dans le journal. Ne les retire pas pour autant.
3. Ne garde que les aides **ouvertes aux exploitations agricoles** (pas celles réservées aux collectivités, aux
   coopératives ou aux entreprises agroalimentaires).
4. Pour chaque aide, écris une entrée au format de `aides.json` :
   - `id` : le lien officiel sans `https://`, en minuscules, chaque caractère autre qu'une lettre ou un chiffre
     remplacé par `-` (tirets répétés réduits à un, aucun au début ni à la fin). Garde le même `id` d'une semaine à
     l'autre tant que le lien ne change pas : l'appli s'en sert pour savoir quelles aides sont nouvelles.
   - `titre` : court, en français simple.
   - `organisme` : qui verse l'aide (« Région Pays de la Loire », « FranceAgriMer »…).
   - `resume` : une ou deux phrases simples, sans jargon : ce que l'aide finance et pour qui.
   - `themes` : un ou plusieurs parmi `installation`, `materiel`, `bio`, `eau`, `haies`, `energie`, `batiments`,
     `elevage`, `formation`, `autres` (le premier sert à ranger l'aide dans l'appli).
   - `perimetre` : `{"niveau": "france"}` pour une aide nationale, `{"niveau": "region", "code": "…"}` pour une
     aide de Région, `{"niveau": "departement", "code": "…"}` pour une aide de Département. Le code est le code
     INSEE écrit entre parenthèses dans le titre de la section de `sources.md` (« 52 », « 85 », « 2A », « 971 »…).
   - Aides d'une agence de l'eau : l'appli ne connaît pas les bassins. Écris une entrée par région couverte (la
     liste est dans `sources.md`), avec le périmètre de cette région, et l'`id` du lien suivi de `-r` et du code de
     la région (par exemple `…-agr5-r52`). Si la région n'est couverte qu'en partie, le résumé finit par « Seulement
     pour les fermes du bassin <nom du bassin>. »
   - `dateLimite` : `"AAAA-MM-JJ"` seulement si la page la donne, sinon `null`.
   - `lien` : la page officielle à ouvrir ; `source` : la page que tu as lue ; `verifieLe` : la date du jour.
5. Vérifie que chaque `lien` et chaque `source` répond :
   `curl -sS -o /dev/null -w '%{http_code}' -L <adresse>` doit donner `200`. Une page qui a disparu (`404` ou `410`) :
   l'aide est retirée. Une page qui ne répond pas pour une autre raison (erreur du site, délai dépassé) : l'aide est
   gardée telle quelle et tu l'écris dans le journal.
6. Retire les aides closes : date limite passée, appel à projets terminé, page disparue.
7. Écris le nouvel `aides.json` : `version` 1, `misAJourLe` = la date du jour, les aides triées par `id`.
   Puis ajoute la liste officielle du ministère (elle sort chaque lundi) : `python3 -I aides_ministere.py`. Ce
   programme écarte les aides closes et les doublons, écrit `aides.json` et sa propre section du journal. S'il répond
   « Refusé », il n'a rien changé : note la raison dans le journal et continue avec la liste du ministère d'avant.
8. Lance le vérificateur avec l'ancien fichier :
   `python3 -I verifier.py aides.json /tmp/ancien_aides.json`.
   - S'il répond « Refusé » : remets l'ancien fichier (`cp /tmp/ancien_aides.json aides.json`), écris la raison dans
     `journal.md` et arrête-toi là. Rien n'est publié.
   - S'il répond « Bon » : continue.
9. Ajoute en haut de `journal.md` une section datée : aides ajoutées, retirées, modifiées (titre et ce qui a changé),
   en une ligne chacune, rangées par région (« France entière » d'abord). Une semaine sans changement s'écrit aussi
   (« Aucun changement »). Termine par les pages qui ne répondaient pas.
10. Publie : `git add aides.json journal.md`, un commit « Veille du AAAA-MM-JJ », puis `git push`. Tu ne publies que
    ces deux fichiers, et seulement si le vérificateur a dit « Bon ».
