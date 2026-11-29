#!/usr/bin/env python3
"""Importe le recensement dans l'Observatoire IA & Enseignement (education.lecercle.ai).

Par défaut : simulation (aucune écriture), qui produit `manifeste.json`.
Avec --envoyer : crée les fiches via l'API d'administration, joint le PDF
quand il existe, et lance l'analyse si --analyser est passé.

Le jeton est lu dans la variable OBSERVATOIRE_TOKEN (en-tête x-admin-token).
Les documents déjà présents (même URL ou doublon signalé par l'API) sont ignorés.
Le journal `journal.csv` permet de reprendre un import interrompu.
"""
import argparse, csv, json, mimetypes, os, re, sys, time, urllib.parse, urllib.request, uuid

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(ICI)
API = "https://education.lecercle.ai"

ENTITES_CENTRALES = {
    "établissement", "conseil d'administration", "présidence", "cfvu", "cfvu et ca",
    "conseil académique", "direction", "vice-présidence ia", "direction du numérique",
}


def doc_type(t):
    t = t.lower()
    if t.startswith("charte"): return "charte"
    if t.startswith("guide") or t == "ressources": return "guide"
    if t.startswith("recommandations"): return "lignes_directrices"
    if "principes" in t: return "principes"
    if t.startswith("cadre"): return "cadre"
    if "règlement" in t: return "reglement"
    if t.startswith("note (rapport)") or "étude" in t: return "rapport"
    if t.startswith("note") or t.startswith("clause"): return "note"
    return "autre"


def date_pub(d):
    if re.fullmatch(r"\d{4}-\d{2}", d): return d + "-01"
    if re.fullmatch(r"\d{4}", d): return d
    return None


def norm_url(u):
    if not u: return ""
    u = urllib.parse.unquote(u).lower().split("?")[0].rstrip("/")
    return re.sub(r"^https?://(www\.)?", "", u)


def fiche(r):
    autorite = r["Catégorie"] == "Cadre national"
    entite = r["Entité émettrice"].strip()
    central = autorite or entite.lower() in ENTITES_CENTRALES
    fichier = r["Fichier"] if r["Fichier"].endswith(".pdf") else ""
    return {
        "id_recensement": r["ID"],
        "champs": {
            "institution_name": r["Etablissement"],
            "pays": "FR",
            "titre": r["Titre"],
            "url": r["URL PDF"] or r["URL page"] or None,
            "doc_type": doc_type(r["Type"]),
            "date_publication_officielle": date_pub(r["Date"]),
            "scope": "institution" if central else "departement",
            "departement_raw": None if central else entite,
            "issuer_category": "public_authority" if autorite else "academic_institution",
            "issuer_organisation": r["Etablissement"] if autorite else None,
            "summary_short": r["Note"] or None,
            "reason": f"Import du recensement des chartes IA des universités françaises (DoctorIA), {r['ID']}",
        },
        "fichier": fichier,
        "doctorat": r["Doctorat"],
    }


def requete(methode, chemin, jeton, corps=None, multipart=None):
    entetes = {"x-admin-token": jeton, "Accept": "application/json"}
    data = None
    if multipart:
        champs, (nom, contenu, mime) = multipart
        b = uuid.uuid4().hex
        parts = []
        for k, v in champs.items():
            if v is None: continue
            parts.append(f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode())
        parts.append(f'--{b}\r\nContent-Disposition: form-data; name="document"; filename="{nom}"\r\nContent-Type: {mime}\r\n\r\n'.encode() + contenu + b"\r\n")
        parts.append(f"--{b}--\r\n".encode())
        data = b"".join(parts)
        entetes["Content-Type"] = f"multipart/form-data; boundary={b}"
    elif corps is not None:
        data = json.dumps(corps).encode()
        entetes["Content-Type"] = "application/json"
    req = urllib.request.Request(API + chemin, data=data, headers=entetes, method=methode)
    with urllib.request.urlopen(req, timeout=180) as rep:
        return json.loads(rep.read() or b"{}")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--envoyer", action="store_true", help="écrire réellement dans l'Observatoire")
    p.add_argument("--analyser", action="store_true", help="lancer l'analyse IA après création")
    p.add_argument("--limite", type=int, default=0, help="nombre maximum de fiches à créer")
    p.add_argument("--doctorat", action="store_true", help="seulement les documents doctoraux (oui ou partiel)")
    a = p.parse_args()

    lignes = list(csv.DictReader(open(os.path.join(RACINE, "recensement.csv"), encoding="utf-8")))
    lignes = [r for r in lignes if r["Fichier"]]  # périmètre : documents dont on a une copie
    if a.doctorat:
        lignes = [r for r in lignes if r["Doctorat"] in ("oui", "partiel")]

    existants = set()
    with urllib.request.urlopen(API + "/api/policies", timeout=60) as rep:
        for pol in json.loads(rep.read()):
            liens = pol.get("links") or {}
            for u in (pol.get("url"), pol.get("document_url"), liens.get("main_page"), liens.get("charter_url")):
                if u: existants.add(norm_url(u))

    fiches, ignores = [], []
    for r in lignes:
        if {norm_url(r["URL PDF"]), norm_url(r["URL page"])} - {""} & existants:
            ignores.append(r["ID"])
        else:
            fiches.append(fiche(r))
    json.dump({"a_creer": fiches, "deja_presents": ignores}, open(os.path.join(ICI, "manifeste.json"), "w"), ensure_ascii=False, indent=1)
    print(f"{len(fiches)} fiches à créer, {len(ignores)} déjà présentes (même URL) : {', '.join(ignores)}")
    if not a.envoyer:
        print("Simulation : rien n'a été envoyé. Relancer avec --envoyer.")
        return

    jeton = os.environ.get("OBSERVATOIRE_TOKEN")
    if not jeton:
        sys.exit("OBSERVATOIRE_TOKEN manquant.")
    chemin_journal = os.path.join(ICI, "journal.csv")
    faits = set()
    if os.path.exists(chemin_journal):
        faits = {l["id_recensement"] for l in csv.DictReader(open(chemin_journal)) if l["statut"] in ("cree", "doublon")}
    journal = open(chemin_journal, "a", newline="")
    w = csv.writer(journal)
    if os.path.getsize(chemin_journal) == 0:
        w.writerow(["id_recensement", "statut", "id_observatoire", "detail"])

    n = 0
    for f in fiches:
        if f["id_recensement"] in faits: continue
        if a.limite and n >= a.limite: break
        c = f["champs"]
        q = urllib.parse.urlencode({k: v for k, v in {"institution_name": c["institution_name"], "titre": c["titre"], "pays": "FR", "url": c["url"]}.items() if v})
        try:
            dup = requete("GET", "/api/admin/policies/check-duplicate?" + q, jeton)
            # L'API signale aussi l'établissement déjà présent (kind "establishment") :
            # seul un document existant (autre kind) ou un titre identique est un vrai doublon.
            dup = [d for d in dup if d.get("kind") != "establishment"
                   or (d.get("titre") or "").strip().lower() == c["titre"].strip().lower()]
            if dup:
                w.writerow([f["id_recensement"], "doublon", "", json.dumps(dup, ensure_ascii=False)[:300]]); journal.flush(); continue
            if f["fichier"]:
                chemin = os.path.join(RACINE, f["fichier"])
                mime = mimetypes.guess_type(chemin)[0] or "application/pdf"
                res = requete("POST", "/api/admin/policies", jeton, multipart=(c, (os.path.basename(chemin), open(chemin, "rb").read(), mime)))
            else:
                res = requete("POST", "/api/admin/policies", jeton, corps=c)
            pid = res.get("id") or res.get("slug") or (res.get("policy") or {}).get("id") or ""
            if a.analyser and pid:
                requete("POST", f"/api/admin/policies/{urllib.parse.quote(str(pid))}/analyze", jeton, corps={})
            w.writerow([f["id_recensement"], "cree", pid, ""]); n += 1
            print("créé", f["id_recensement"], pid)
        except urllib.error.HTTPError as e:
            w.writerow([f["id_recensement"], "erreur", "", f"HTTP {e.code} {e.read()[:200]!r}"])
            print("erreur", f["id_recensement"], e.code)
            if e.code in (401, 403): break
        journal.flush()
        time.sleep(1)
    print(f"{n} fiches créées. Journal : {chemin_journal}")


if __name__ == "__main__":
    main()
