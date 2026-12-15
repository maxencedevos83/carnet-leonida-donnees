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
  - `p` (facultatif) : lieu(x) de la fiche sur la carte de l'appli, ids séparés par des virgules (max 6), ou `-` pour « aucun lieu ».
    Sans `p`, l'appli devine le lieu d'après les noms cités dans `w` puis `d` : mets `p` quand le lieu est connu mais que ces noms ne suffisent pas.
    Ids possibles : `vicecity` (Vice City, G7), `vicebeach` (Vice Beach, G8), `oceanbeach` (Ocean Beach, H8), `rialto` (Rialto Islands, G8), `starfish` (Starfish Island, G8), `vespucci` (Vespucci Island, G8), `waxman` (Waxman Island, H8), `salton` (Salton, H7), `southside` (Southside, I6), `vcia` (VCIA, H6), `balsero` (Balsero, G6), `hamlet` (Hamlet, I6), `turtlehead` (Centrale T.H., I7), `keylento` (Key Lento, K6), `abismo` (Abismo Key, L5), `shoeless` (Shoeless Keys, K5), `permit` (Permit Keys, L4), `goose` (Mile Zero (Goose Key), L3), `bobcat` (Bobcat Key, I3), `bight` (Bobcat Bight, H3), `bigpine` (Big Pine, I4), `watson` (Watson Bay, J4), `pelican` (Pelican Valley, J5), `grassrivers` (Grassrivers, I5), `gullet` (Gullet Marsh, J6), `capri` (Capri, G3), `belpoint` (Belpoint, G2), `portgellhorn` (Port Gellhorn, E3), `gellhorn` (Gellhorn, E4), `manifest` (Manifest Canyon, D4), `emerald` (Emerald Springs, F5), `ambrosia` (Ambrosia, E6), `lakeleonida` (Lac Leonida, E6), `belville` (Belville, F7), `waning` (Waning Sands, E7), `grayson` (Grayson, C4), `kalaga` (Mount Kalaga, C5), `moreau` (Moreau, D5), `tallaloko` (Lac Tallaloko, C6), `millport` (Millport, C7), `bonanza` (Bonanza, B5), `hyde` (Hyde Island, A5), `frampton` (Frampton Islands, B8), `eastlummox` (East Lummox, C8), `draper` (Draper Island, D3).
- `sources` : `{u (https://...), l (libellé)}`.

Texte en français, noms de lieux, missions et objets en VO (anglais). Pas de HTML.
Avant chaque envoi : `python3 valider.py` doit afficher OK.
