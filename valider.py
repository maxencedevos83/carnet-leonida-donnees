#!/usr/bin/env python3
"""Contrôle fiches.json avant chaque envoi. Usage : python3 valider.py [fiches.json]
Compare aussi avec la version déjà envoyée (git HEAD) : la version doit augmenter
et aucune fiche existante ne doit disparaître (sinon les coches se perdraient)."""
import json, re, subprocess, sys
f = sys.argv[1] if len(sys.argv) > 1 else "fiches.json"
ID = re.compile(r"^[a-z0-9][a-z0-9-]{0,80}$")
LIEUX = set(['vicecity', 'vicebeach', 'oceanbeach', 'rialto', 'starfish', 'vespucci', 'waxman', 'salton', 'southside', 'vcia', 'balsero', 'hamlet', 'turtlehead', 'keylento', 'abismo', 'shoeless', 'permit', 'goose', 'bobcat', 'bight', 'bigpine', 'watson', 'pelican', 'grassrivers', 'gullet', 'capri', 'belpoint', 'portgellhorn', 'gellhorn', 'manifest', 'emerald', 'ambrosia', 'lakeleonida', 'belville', 'waning', 'grayson', 'kalaga', 'moreau', 'tallaloko', 'millport', 'bonanza', 'hyde', 'frampton', 'eastlummox', 'draper'])
err = []
try:
    d = json.load(open(f, encoding="utf-8"))
except Exception as e:
    sys.exit(f"ERREUR : JSON illisible : {e}")
def need(c, m):
    if not c: err.append(m)
need(d.get("format") == 1, "format doit valoir 1")
need(isinstance(d.get("version"), int), "version doit être un entier")
need(isinstance(d.get("label"), str) and d["label"], "label manquant (ex. « 16 déc. »)")
need(isinstance(d.get("date"), str) and re.match(r"^\d{4}-\d{2}-\d{2}$", d.get("date", "")), "date au format AAAA-MM-JJ")
seen, ids, n = set(), set(), 0
for s in d.get("sections", []):
    need(ID.match(str(s.get("id", ""))) and ("s:" + s["id"]) not in seen, f"rubrique : id invalide ou en double {s.get('id')}")
    seen.add("s:" + str(s.get("id")))
    for k in ("n", "t", "p"):
        need(isinstance(s.get(k), str) and s[k], f"rubrique {s.get('id')} : champ {k} manquant")
    for o in s.get("i", []):
        i = str(o.get("id", ""))
        need(ID.match(i) and i not in ids, f"fiche : id invalide ou en double « {i} »")
        ids.add(i); n += 1
        need(isinstance(o.get("t"), str) and o["t"], f"fiche {i} : titre manquant")
        for k in ("w", "d", "g"):
            need(o.get(k) is None or isinstance(o[k], str), f"fiche {i} : {k} doit être du texte")
        need(o.get("c") is None or (isinstance(o["c"], list) and all(isinstance(c, str) for c in o["c"])), f"fiche {i} : c doit être une liste de textes")
        if o.get("p") is not None:
            pl = o["p"]
            need(isinstance(pl, str) and (pl == "-" or all(x.strip() in LIEUX for x in pl.split(","))), f"fiche {i} : lieu inconnu dans p « {pl} » (voir la liste dans LISEZMOI.md)")
        need(not set(o) - {"id", "t", "w", "d", "g", "c", "p"}, f"fiche {i} : champ inconnu {set(o) - {'id','t','w','d','g','c','p'}}")
need(n >= 100, f"seulement {n} fiches : refus par sécurité")
for x in d.get("sources", []):
    need(isinstance(x.get("u"), str) and x["u"].startswith("https://") and isinstance(x.get("l"), str), f"source invalide {x}")
try:
    old = json.loads(subprocess.run(["git", "show", "HEAD:" + f], capture_output=True, text=True, check=True).stdout)
    need(d.get("version", 0) > old.get("version", 0), f"la version doit dépasser {old.get('version')}")
    lost = {o["id"] for s in old["sections"] for o in s["i"]} - ids
    need(not lost, f"fiches supprimées (interdit, les coches se perdraient) : {sorted(lost)[:10]}")
except subprocess.CalledProcessError:
    pass  # premier envoi
if err:
    print("ERREURS :"); [print(" -", e) for e in err]; sys.exit(1)
nn = sum(1 for s in d["sections"] for o in s["i"] if re.search(r"(^|,)(new|maj)(,|$)", o.get("g") or ""))
print(f"OK : version {d['version']} ({d['label']}), {n} fiches dont {nn} nouvelles ou mises à jour.")
