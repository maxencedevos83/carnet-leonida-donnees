# Carnet de Leonida — données

Contenu de l'appli **Carnet de Leonida** (guide GTA VI). L'appli télécharge `fiches.json`
quand on touche « Mettre à jour le contenu » (et d'elle-même au plus toutes les 6 h).
Ce dépôt est public : il ne contient que du texte, aucune clé ni donnée personnelle.

## Format de `fiches.json`

- `format` : toujours `1`. `version` : entier, **+1 à chaque envoi** (sinon l'appli ignore le fichier).
- `date` (`AAAA-MM-JJ`), `label` (ex. `16 déc.`), `news` : `{title, text}` affichés dans l'onglet Nouveautés.
- `sections` : rubriques `{id, n (nom court), t (titre), p (présentation), i (fiches)}`.
- Fiche : `{id, t (titre), w (lieu), d (description), g (étiquettes), c (codes, liste)}`.
  - `id` : minuscules, chiffres, tirets. **Ne jamais changer ni supprimer un id existant** (les coches y sont liées).
    Nouvelle fiche : `<rubrique>-x-<mot-cle>` (ex. `secrets-x-bunker-freddie`).
  - `d` : texte simple ; ` · ` (espace, point médian, espace) sépare des étapes affichées en liste.
  - `g` : étiquettes séparées par des virgules : `new` (nouvelle), `maj` (complétée), `rat` (ratable),
    `com` (pas encore confirmée), `ue` (Ultimate), ou un texte libre comme `Chap. 2`.
    À chaque mise à jour, retirer les `new`/`maj` précédents puis marquer seulement les fiches du jour.
- `sources` : `{u (https://...), l (libellé)}`.

Texte en français, noms de lieux, missions et objets en VO (anglais). Pas de HTML.
Avant chaque envoi : `python3 valider.py` doit afficher OK.
