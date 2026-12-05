# Consigne du robot de veille Culticlair

Tu tiens à jour la liste des aides ouvertes aux exploitations agricoles que l'appli Culticlair montre dans « Mes aides
et mes droits ». Tu passes une fois par semaine. Tu travailles seulement dans ce dossier (`culticlair-veille`).

## Ce que tu ne fais jamais

- Tu ne modifies jamais `regles.json`, `robot.md`, `sources.md`, `verifier.py`, `test_verifier.py` ni `README.md`.
  Les règles d'impôts et de MSA s'écrivent à la main et sont relues par Jean.
- Tu ne touches à aucun autre dépôt ni dossier (ni l'appli Culticlair, ni le dépôt `veille`, ni Phytoclair).
- Tu n'inventes jamais un montant ni une date limite. Si la page officielle n'en donne pas, le champ reste vide
  (`dateLimite` : `null`, pas de montant dans le résumé).
- Tu ne mets aucune donnée de ferme dans ce dossier (ni nom, ni SIRET, ni parcelle) : il ne contient que des
  informations publiques.
- Tu ne crées aucun brouillon de mail dans Gmail et n'envoies aucun message.
- Tu ne crées aucun compte et ne télécharges aucun fichier (PDF compris) : tu lis les pages.

## À chaque passage

1. Garde une copie de l'`aides.json` actuel : `cp aides.json /tmp/ancien_aides.json`.
2. Lis chaque page de `sources.md`, comme un humain la lirait. Suis les liens vers les pages d'aides quand c'est
   utile, sans quitter les sites officiels.
3. Ne garde que les aides **ouvertes aux exploitations agricoles** (pas celles réservées aux collectivités, aux
   coopératives ou aux entreprises agroalimentaires), pour la France entière, la Région Pays de la Loire (code
   `52`) et la Vendée (code `85`).
4. Pour chaque aide, écris une entrée au format de `aides.json` :
   - `id` : le lien officiel sans `https://`, en minuscules, chaque caractère autre qu'une lettre ou un chiffre
     remplacé par `-` (tirets répétés réduits à un, aucun au début ni à la fin). Garde le même `id` d'une semaine à
     l'autre tant que le lien ne change pas : l'appli s'en sert pour savoir quelles aides sont nouvelles.
   - `titre` : court, en français simple.
   - `organisme` : qui verse l'aide (« Région Pays de la Loire », « FranceAgriMer »…).
   - `resume` : une ou deux phrases simples, sans jargon : ce que l'aide finance et pour qui.
   - `themes` : un ou plusieurs parmi `installation`, `materiel`, `bio`, `eau`, `haies`, `energie`, `batiments`,
     `elevage`, `formation`, `autres` (le premier sert à ranger l'aide dans l'appli).
   - `perimetre` : `{"niveau": "france"}`, `{"niveau": "region", "code": "52"}` ou
     `{"niveau": "departement", "code": "85"}`.
   - `dateLimite` : `"AAAA-MM-JJ"` seulement si la page la donne, sinon `null`.
   - `lien` : la page officielle à ouvrir ; `source` : la page que tu as lue ; `verifieLe` : la date du jour.
5. Vérifie que chaque `lien` et chaque `source` répond :
   `curl -sS -o /dev/null -w '%{http_code}' -L <adresse>` doit donner `200`. Une page qui ne répond plus : l'aide est
   retirée.
6. Retire les aides closes : date limite passée, appel à projets terminé, page disparue.
7. Écris le nouvel `aides.json` : `version` 1, `misAJourLe` = la date du jour, les aides triées par `id`.
8. Lance le vérificateur avec l'ancien fichier :
   `python3 -I verifier.py aides.json /tmp/ancien_aides.json`.
   - S'il répond « Refusé » : remets l'ancien fichier (`cp /tmp/ancien_aides.json aides.json`), écris la raison dans
     `journal.md` et arrête-toi là. Rien n'est publié.
   - S'il répond « Bon » : continue.
9. Ajoute en haut de `journal.md` une section datée : aides ajoutées, retirées, modifiées (titre et ce qui a changé),
   en une ligne chacune. Une semaine sans changement s'écrit aussi (« Aucun changement »).
10. Publie : `git add aides.json journal.md`, un commit « Veille du AAAA-MM-JJ », puis `git push`. Tu ne publies que
    ces deux fichiers, et seulement si le vérificateur a dit « Bon ».
