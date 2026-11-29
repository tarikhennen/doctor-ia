#!/usr/bin/env python3
"""Extrait le texte intégral des documents du recensement, le découpe en passages
et calcule les embeddings avec un modèle libre local (intfloat/multilingual-e5-small, 384 dim.).

Sorties (dans ce dossier) :
- documents.jsonl : une ligne par document (métadonnées + texte intégral)
- passages.jsonl  : une ligne par passage (id document, rang, texte, embedding)

Le chargement dans Supabase (pgvector) se fait ensuite avec charger_supabase.py.
"""
import csv, html, json, os, re, subprocess, sys

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(ICI)
MODELE = "intfloat/multilingual-e5-small"
TAILLE, CHEVAUCHEMENT = 1200, 200  # caractères


def texte_pdf(chemin):
    r = subprocess.run(["pdftotext", "-q", "-layout", chemin, "-"], capture_output=True, text=True)
    return r.stdout


def texte_html(chemin):
    t = open(chemin, encoding="utf-8", errors="ignore").read()
    t = re.sub(r"(?is)<(script|style|noscript|svg|nav|footer|header)\b.*?</\1>", " ", t)
    t = re.sub(r"(?i)<br\s*/?>|</(p|div|li|h[1-6]|tr)>", "\n", t)
    t = re.sub(r"<[^>]+>", " ", t)
    return html.unescape(t)


def texte_docx(chemin):
    import docx
    d = docx.Document(chemin)
    parts = [p.text for p in d.paragraphs]
    for tab in d.tables:
        for row in tab.rows:
            parts.append(" | ".join(c.text for c in row.cells))
    return "\n".join(parts)


def nettoyer(t):
    t = t.replace("­", "").replace("\x0c", "\n")
    t = re.sub(r"-\n(?=[a-zà-ÿ])", "", t)
    t = re.sub(r"[ \t]+", " ", t)
    t = re.sub(r"\n\s*\n+", "\n\n", t)
    return t.strip()


def decouper(t):
    paras = [p.strip() for p in t.split("\n\n") if p.strip()]
    morceaux, cour = [], ""
    for p in paras:
        if len(cour) + len(p) + 2 <= TAILLE:
            cour = (cour + "\n\n" + p).strip()
            continue
        if cour:
            morceaux.append(cour)
        while len(p) > TAILLE:
            coupe = p.rfind(" ", 0, TAILLE)
            coupe = coupe if coupe > TAILLE // 2 else TAILLE
            morceaux.append(p[:coupe])
            p = p[max(0, coupe - CHEVAUCHEMENT):]
        cour = p
    if cour:
        morceaux.append(cour)
    return morceaux


def main():
    lignes = list(csv.DictReader(open(os.path.join(RACINE, "recensement.csv"), encoding="utf-8")))
    docs, passages = [], []
    for r in lignes:
        f = r["Fichier"]
        texte = ""
        if f:
            chemin = os.path.join(RACINE, f)
            ext = f.rsplit(".", 1)[-1].lower()
            try:
                texte = {"pdf": texte_pdf, "html": texte_html, "docx": texte_docx}[ext](chemin)
            except Exception as e:
                print("échec extraction", r["ID"], e, file=sys.stderr)
        texte = nettoyer(texte)
        doc = {
            "id": r["ID"], "categorie": r["Catégorie"], "etablissement": r["Etablissement"],
            "entite": r["Entité émettrice"], "titre": r["Titre"], "type": r["Type"], "public": r["Public"],
            "doctorat": r["Doctorat"], "date": r["Date"], "url": r["URL PDF"] or r["URL page"],
            "verification": r["Vérification"], "note": r["Note"], "fichier": f,
            "texte_integral": texte, "nb_caracteres": len(texte),
        }
        docs.append(doc)
        entete = f"{r['Etablissement']}. {r['Titre']}."
        for i, m in enumerate(decouper(texte)):
            passages.append({"document_id": r["ID"], "rang": i, "texte": m, "_entree": f"passage: {entete}\n{m}"})
        if not texte:  # document non téléchargé : on indexe au moins la fiche
            passages.append({"document_id": r["ID"], "rang": 0, "texte": f"{entete} {r['Note']}".strip(),
                             "_entree": f"passage: {entete} {r['Note']}"})

    from sentence_transformers import SentenceTransformer
    modele = SentenceTransformer(MODELE)
    vecs = modele.encode([p.pop("_entree") for p in passages], batch_size=32, normalize_embeddings=True,
                         show_progress_bar=False)
    for p, v in zip(passages, vecs):
        p["embedding"] = [round(float(x), 6) for x in v]

    with open(os.path.join(ICI, "documents.jsonl"), "w", encoding="utf-8") as fd:
        for d in docs:
            fd.write(json.dumps(d, ensure_ascii=False) + "\n")
    with open(os.path.join(ICI, "passages.jsonl"), "w", encoding="utf-8") as fp:
        for p in passages:
            fp.write(json.dumps(p, ensure_ascii=False) + "\n")
    avec = sum(1 for d in docs if d["texte_integral"])
    print(f"{len(docs)} documents ({avec} avec texte intégral), {len(passages)} passages, modèle {MODELE}")


if __name__ == "__main__":
    main()
