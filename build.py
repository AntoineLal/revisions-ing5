"""Génère, à partir de src/ :
- matieres/<matiere>/qcm.md      (énoncés sans réponses)
- matieres/<matiere>/corrige.md  (réponses, explications, citations)
- docs/data.js                   (données du site de quiz)
- le tableau des matières dans README.md (entre les balises BEGIN/END)
Usage : python build.py
"""
import json, pathlib, re, sys
from collections import OrderedDict

ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))
from sources import SOURCES
from subjects import SUBJECTS

L = "ABCDEFGHIJ"


def where(key, page):
    label = SOURCES[key][0]
    if key == "EXT" or page is None:
        return label
    unit = "slide" if "PPTX" in label else "p."
    return f"{label.replace(', n° de slide', '')}, {unit} {page}"


def n_rep(q):
    n = len(q["rep"])
    return "1 bonne réponse" if n == 1 else f"{n} bonnes réponses"


def grouped(questions):
    g = OrderedDict()
    for q in questions:
        g.setdefault(q["src"], OrderedDict()).setdefault(q["chap"], []).append(q)
    return g


def md_qcm(subj):
    out = [f"# {subj['title']} : QCM ({len(subj['questions'])} questions)\n",
           "> Les réponses, explications et citations sont dans [corrige.md](corrige.md). "
           "Version interactive : le site de quiz du dépôt (voir le README).\n"]
    for src, chaps in grouped(subj["questions"]).items():
        out.append(f"\n## {src}\n")
        for chap, qs in chaps.items():
            out.append(f"\n### {chap}\n")
            for q in qs:
                out.append(f"\n**{q['id']}** ({n_rep(q)}) : {q['q']}\n")
                for i, c in enumerate(q["choix"]):
                    out.append(f"- {L[i]}. {c}")
                out.append("")
    return "\n".join(out) + "\n"


def md_corrige(subj):
    out = [f"# {subj['title']} : corrigé commenté\n",
           "> Chaque réponse est justifiée par une ou plusieurs **citations du support de cours** "
           "(fichier et page ou slide) pour que vous puissiez vérifier vous-même. "
           "« Hors support » signale une connaissance générale qui ne figure pas dans les supports : à vérifier avec plus de prudence.\n"]
    for src, chaps in grouped(subj["questions"]).items():
        out.append(f"\n## {src}\n")
        for chap, qs in chaps.items():
            out.append(f"\n### {chap}\n")
            for q in qs:
                good = ", ".join(L[i] for i in q["rep"])
                out.append(f"\n#### {q['id']} : réponse **{good}**\n")
                out.append(f"{q['q']}\n")
                for i, c in enumerate(q["choix"]):
                    mark = "✅" if i in q["rep"] else "❌"
                    why = q["opts"][i] if i < len(q.get("opts", [])) else ""
                    out.append(f"- {mark} **{L[i]}.** {c}" + (f" ({why})" if why else ""))
                out.append(f"\n**Explication.** {q['expl']}\n")
                if q["cit"]:
                    out.append("**Sources :**")
                    for quote, key, page in q["cit"]:
                        if key == "EXT":
                            out.append(f"- *{SOURCES['EXT'][0]}*" + (f" : {quote}" if quote else ""))
                        else:
                            out.append(f"- « {quote} » : *{where(key, page)}*")
                out.append("")
    return "\n".join(out) + "\n"


def js_data():
    data = []
    for s in SUBJECTS:
        qs = []
        for q in s["questions"]:
            qs.append(dict(id=q["id"], chap=q["chap"], src=q["src"], q=q["q"], choix=q["choix"],
                           rep=q["rep"], expl=q["expl"], opts=q.get("opts", []),
                           cit=[dict(t=t, where=where(k, p), ext=(k == "EXT")) for t, k, p in q["cit"]]))
        f = ROOT / "matieres" / s["slug"] / "fiches.md"
        fiches = f.read_text(encoding="utf-8") if f.exists() else ""
        data.append(dict(slug=s["slug"], title=s["title"], fiches=fiches, questions=qs))
    return "window.QCM_DATA = " + json.dumps(data, ensure_ascii=False, indent=1) + ";\n"


def readme_table():
    rows = ["| Matière | Fiches | QCM | Corrigé | Questions | dont annales |", "|---|---|---|---|---|---|"]
    for s in SUBJECTS:
        d = f"matieres/{s['slug']}"
        n_ds = sum(1 for q in s["questions"] if q["src"].startswith("DS"))
        rows.append(f"| {s['title']} | [fiches]({d}/fiches.md) | [qcm]({d}/qcm.md) | [corrigé]({d}/corrige.md) "
                    f"| {len(s['questions'])} | {n_ds} |")
    total = sum(len(s["questions"]) for s in SUBJECTS)
    ncit = sum(1 for s in SUBJECTS for q in s["questions"] for c in q["cit"] if c[1] != "EXT")
    rows.append(f"\n**Total : {total} questions, {ncit} citations vérifiées automatiquement contre les supports.**")
    return "\n".join(rows)


def main():
    ids = [q["id"] for s in SUBJECTS for q in s["questions"]]
    assert len(ids) == len(set(ids)), "identifiants en double"
    for s in SUBJECTS:
        for q in s["questions"]:
            assert q["rep"] and all(0 <= i < len(q["choix"]) for i in q["rep"]), q["id"]
            assert len(q.get("opts", [])) in (0, len(q["choix"])), q["id"] + " : opts"
        d = ROOT / "matieres" / s["slug"]
        d.mkdir(parents=True, exist_ok=True)
        (d / "qcm.md").write_text(md_qcm(s), encoding="utf-8")
        (d / "corrige.md").write_text(md_corrige(s), encoding="utf-8")
    (ROOT / "docs").mkdir(exist_ok=True)
    (ROOT / "docs" / "data.js").write_text(js_data(), encoding="utf-8")
    rd = ROOT / "README.md"
    if rd.exists():
        txt = rd.read_text(encoding="utf-8")
        txt = re.sub(r"(<!-- BEGIN TABLE -->\n).*?(\n?<!-- END TABLE -->)",
                     lambda m: m.group(1) + readme_table() + "\n<!-- END TABLE -->", txt, flags=re.S)
        rd.write_text(txt, encoding="utf-8")
    print(f"OK : {len(ids)} questions générées.")


if __name__ == "__main__":
    main()
