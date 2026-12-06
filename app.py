"""Révisions ING5 : fiches + QCM sourcés. Lancer avec :  streamlit run app.py"""

import json
import random
import re
import sys
from pathlib import Path

import streamlit as st

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE / "src"))
# Streamlit garde les modules importés en mémoire d'une exécution à l'autre : on oublie ceux de
# src/ pour relire les questions à chaque fois (sinon une modif de src/ n'apparaît qu'au redémarrage).
for _name, _mod in list(sys.modules.items()):
    if Path(getattr(_mod, "__file__", None) or "").resolve().parent == BASE / "src":
        del sys.modules[_name]
from sources import SOURCES  # noqa: E402
from subjects import SUBJECTS  # noqa: E402

L = "ABCDEFGHIJ"
ICONS = {"nlp": "💬", "gen-ia": "🎨", "graph-analytics": "🕸️", "deep-learning": "🧠"}
# Sur Streamlit Community Cloud, l'appli est partagée : pas de fichier de progression commun.
ON_CLOUD = BASE.as_posix().startswith("/mount/src")
PROGRESS_FILE = BASE / "progression.json"
Q_BY_ID = {q["id"]: q for s in SUBJECTS for q in s["questions"]}

st.set_page_config(page_title="Révisions ING5", page_icon="🎓", layout="wide")


# ------------------------------------------------------------------ utilitaires
def md(text: str) -> str:
    """Échappe les caractères markdown (A*, x_t, [MASK]...) pour un affichage littéral."""
    return re.sub(r"([\\`*_\[\]<>#|~$])", r"\\\1", str(text))


def where(key, page):
    label = SOURCES[key][0]
    if key == "EXT" or page is None:
        return label
    unit = "slide" if "PPTX" in label else "p."
    return f"{label.replace(', n° de slide', '')}, {unit} {page}"


def is_ok(q, sel) -> bool:
    return sel is not None and sorted(sel) == sorted(q["rep"])


def n_rep(q) -> str:
    return "1 bonne réponse" if len(q["rep"]) == 1 else f"{len(q['rep'])} bonnes réponses"


# ------------------------------------------------------------------ progression
def load_progress() -> dict:
    if ON_CLOUD:
        return {}
    try:
        return json.loads(PROGRESS_FILE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def save_progress() -> None:
    if ON_CLOUD:
        return
    try:
        PROGRESS_FILE.write_text(json.dumps(st.session_state.progress, indent=1), encoding="utf-8")
    except OSError:
        pass


def record(qid: str, ok: bool) -> None:
    e = st.session_state.progress.setdefault(qid, {"ok": 0, "ko": 0, "last": None})
    e["ok" if ok else "ko"] += 1
    e["last"] = ok
    save_progress()


if "progress" not in st.session_state:
    st.session_state.progress = load_progress()


# ------------------------------------------------------------------ quiz
def build_quiz(ids, shuffle_choices: bool, mode: str, slug: str) -> None:
    perms = {}
    for qid in ids:
        q = Q_BY_ID[qid]
        order = list(range(len(q["choix"])))
        # « toutes les réponses ci-dessus » doit rester à sa place
        fixed = any(w in c.lower() for c in q["choix"] for w in ("ci-dessus", "above"))
        if shuffle_choices and not fixed:
            random.shuffle(order)
        perms[qid] = order
    st.session_state.quiz = dict(ids=list(ids), perms=perms, idx=0, answers={}, submitted=False,
                                 mode=mode, slug=slug)


def render_question(q, perm, key, disabled=False, answer=None):
    """Affiche l'énoncé et les choix ; renvoie la liste des indices d'origine cochés (ou None)."""
    st.markdown(f"**{md(q['q'])}**")
    st.caption(n_rep(q))
    labels = [f"**{L[i]}.** {md(q['choix'][o])}" for i, o in enumerate(perm)]
    if len(q["rep"]) == 1:
        idx = perm.index(answer[0]) if answer else None
        choice = st.radio("Ta réponse", range(len(perm)), format_func=lambda i: labels[i], index=idx,
                          key=key, disabled=disabled, label_visibility="collapsed")
        return None if choice is None else [perm[choice]]
    sel = []
    for i, o in enumerate(perm):
        if st.checkbox(labels[i], key=f"{key}_{i}", disabled=disabled, value=bool(answer and o in answer)):
            sel.append(o)
    return sel or None


def render_feedback(q, perm, sel):
    good = ", ".join(L[perm.index(o)] for o in q["rep"])
    if is_ok(q, sel):
        st.success(f"✅ Correct ({good})")
    elif not sel:
        st.warning(f"⏭️ Sans réponse : il fallait **{good}**")
    else:
        st.error(f"❌ Faux : il fallait **{good}**")
    lines = []
    for i, o in enumerate(perm):
        mark = "✅" if o in q["rep"] else ("❌" if sel and o in sel else "▫️")
        why = q["opts"][o] if o < len(q["opts"]) else ""
        lines.append(f"- {mark} **{L[i]}.** {md(q['choix'][o])}" + (f"  \n  *{md(why)}*" if why else ""))
    st.markdown("\n".join(lines))
    st.info(f"**Explication.** {md(q['expl'])}")
    cits = []
    for quote, key, page in q["cit"]:
        if key == "EXT":
            cits.append(f"- ⚠️ *Hors support de cours*" + (f" : {md(quote)}" if quote else ""))
        else:
            cits.append(f"- « {md(quote)} »  \n  📄 *{md(where(key, page))}*")
    if cits:
        with st.expander("📎 Sources dans le cours (pour vérifier)", expanded=True):
            st.markdown("\n".join(cits))


# ------------------------------------------------------------------ sidebar
st.sidebar.title("🎓 Révisions ING5")
titles = [f"{ICONS.get(s['slug'], '📘')} {s['title']}" for s in SUBJECTS]
si = st.sidebar.selectbox("Matière", range(len(SUBJECTS)), format_func=lambda i: titles[i])
subj = SUBJECTS[si]
QS = subj["questions"]

mode = st.sidebar.radio("Mode", ["📚 Fiches de révision", "🎯 Entraînement", "📝 Examen blanc",
                                 "🔁 Revoir mes erreurs", "📊 Statistiques"])

pool = []
if mode in ("🎯 Entraînement", "📝 Examen blanc", "🔁 Revoir mes erreurs"):
    sources = list(dict.fromkeys(q["src"] for q in QS))
    srcs = st.sidebar.multiselect("Sources", sources, default=sources,
                                  help="Annales (DS) ou questions construites à partir du cours")
    chaps_all = list(dict.fromkeys(q["chap"] for q in QS if q["src"] in srcs))
    chaps = st.sidebar.multiselect("Chapitres", chaps_all, default=chaps_all)
    pool = [q for q in QS if q["src"] in srcs and q["chap"] in chaps]
    if mode == "🔁 Revoir mes erreurs":
        pool = [q for q in pool if st.session_state.progress.get(q["id"], {}).get("last") is False]
    default_n = 30 if mode == "📝 Examen blanc" else len(pool)
    n = st.sidebar.number_input("Nombre de questions", min_value=1, max_value=max(1, len(pool)),
                                value=max(1, min(default_n, len(pool))), step=1)
    shuffle_q = st.sidebar.checkbox("Mélanger les questions", value=True)
    shuffle_c = st.sidebar.checkbox("Mélanger les propositions", value=False)
    st.sidebar.caption(f"{len(pool)} question(s) disponible(s)")
    if st.sidebar.button("🚀 Nouveau quiz", type="primary", use_container_width=True, disabled=not pool):
        ids = [q["id"] for q in pool]
        if shuffle_q:
            random.shuffle(ids)
        build_quiz(ids[: int(n)], shuffle_c, mode, subj["slug"])
        st.rerun()

st.sidebar.divider()
n_ds = sum(q["src"].startswith("DS") for q in QS)
st.sidebar.caption(f"{subj['title']} : {len(QS)} questions, dont {n_ds} d'annales.")
if ON_CLOUD:
    st.sidebar.caption("Progression conservée le temps de la session.")


# ------------------------------------------------------------------ pages
def page_fiches():
    path = BASE / "matieres" / subj["slug"] / "fiches.md"
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        st.error(f"Fiche introuvable : {path}")
        return
    parts = re.split(r"(?m)^(?=## )", text)
    head, sections = re.sub(r"(?m)^# .*\n", "", parts[0], count=1), parts[1:]
    names = [s.splitlines()[0][3:].strip() for s in sections]

    c1, c2 = st.columns([2, 1])
    choice = c1.selectbox("Section", ["Toute la fiche"] + names)
    query = c2.text_input("🔎 Rechercher dans la fiche", placeholder="ex. LoRA, Dijkstra, BM25…")

    if query:
        hits = [s for s in sections if query.lower() in s.lower()]
        st.caption(f"{len(hits)} section(s) contiennent « {query} »")
        for s in hits:
            with st.container(border=True):
                st.markdown(s)
        return
    if choice == "Toute la fiche":
        st.markdown(head)
        for s in sections:
            st.markdown(s)
    else:
        st.markdown(sections[names.index(choice)])
        i = names.index(choice)
        b1, _, b2 = st.columns([1, 2, 1])
        if i > 0:
            b1.caption(f"← {names[i - 1]}")
        if i < len(names) - 1:
            b2.caption(f"{names[i + 1]} →")


def page_training():
    quiz = st.session_state.quiz
    ids, idx = quiz["ids"], quiz["idx"]
    if idx >= len(ids):
        good = sum(is_ok(Q_BY_ID[i], a) for i, a in quiz["answers"].items())
        st.header("🏁 Quiz terminé")
        st.metric("Score", f"{good} / {len(ids)}", f"{20 * good / len(ids):.1f} / 20")
        wrong = [i for i, a in quiz["answers"].items() if not is_ok(Q_BY_ID[i], a)]
        c1, c2 = st.columns(2)
        if wrong and c1.button(f"🔁 Refaire mes {len(wrong)} erreur(s)", type="primary"):
            build_quiz(wrong, False, quiz["mode"], quiz["slug"])
            st.rerun()
        if c2.button("Recommencer les mêmes questions"):
            random.shuffle(ids)
            build_quiz(ids, False, quiz["mode"], quiz["slug"])
            st.rerun()
        return

    q = Q_BY_ID[ids[idx]]
    perm = quiz["perms"][q["id"]]
    answered = q["id"] in quiz["answers"]
    st.progress(idx / len(ids), text=f"Question {idx + 1} / {len(ids)}")
    st.caption(f"{q['chap']} · {q['src']} · `{q['id']}`")
    with st.container(border=True):
        sel = render_question(q, perm, key=f"tr_{q['id']}_{idx}", disabled=answered,
                              answer=quiz["answers"].get(q["id"]))
    c1, c2, c3 = st.columns(3)
    if c1.button("⬅️ Précédente", disabled=idx == 0, use_container_width=True):
        quiz["idx"] -= 1
        st.rerun()
    if not answered:
        if c2.button("Valider", type="primary", disabled=not sel, use_container_width=True):
            quiz["answers"][q["id"]] = sel
            record(q["id"], is_ok(q, sel))
            st.rerun()
        if c3.button("Passer ➡️", use_container_width=True):
            quiz["idx"] += 1
            st.rerun()
    else:
        if c2.button("Suivante ➡️", type="primary", use_container_width=True):
            quiz["idx"] += 1
            st.rerun()
        render_feedback(q, perm, quiz["answers"][q["id"]])

    good = sum(is_ok(Q_BY_ID[i], a) for i, a in quiz["answers"].items())
    st.sidebar.metric("Score en cours", f"{good} / {len(quiz['answers'])}")


def page_exam():
    quiz = st.session_state.quiz
    ids = quiz["ids"]
    st.header(f"📝 Examen blanc : {len(ids)} questions")
    st.caption("Notation tout ou rien : une question n'est juste que si toutes les bonnes réponses, "
               "et seulement elles, sont cochées. Correction à la fin.")
    for i, qid in enumerate(ids, 1):
        q = Q_BY_ID[qid]
        perm = quiz["perms"][qid]
        with st.container(border=True):
            st.caption(f"Q{i:02d} · {q['chap']} · `{qid}`")
            sel = render_question(q, perm, key=f"ex_{qid}", disabled=quiz["submitted"],
                                  answer=quiz["answers"].get(qid) if quiz["submitted"] else None)
            if not quiz["submitted"]:
                quiz["answers"][qid] = sel
            else:
                render_feedback(q, perm, quiz["answers"].get(qid))
    if not quiz["submitted"]:
        done = sum(bool(a) for a in quiz["answers"].values())
        if st.button(f"✅ Rendre la copie ({done}/{len(ids)} répondues)", type="primary"):
            quiz["submitted"] = True
            for qid in ids:
                record(qid, is_ok(Q_BY_ID[qid], quiz["answers"].get(qid)))
            st.rerun()
    else:
        good = sum(is_ok(Q_BY_ID[q], quiz["answers"].get(q)) for q in ids)
        st.sidebar.metric("Note", f"{20 * good / len(ids):.1f} / 20", f"{good}/{len(ids)} justes")
        st.success(f"Résultat : **{good} / {len(ids)}**, soit **{20 * good / len(ids):.1f} / 20**. "
                   "Le détail est au-dessus.")


def page_stats():
    st.header(f"📊 Statistiques : {subj['title']}")
    prog = st.session_state.progress
    seen_any = [q for q in QS if q["id"] in prog]
    if not seen_any:
        st.info("Aucune réponse enregistrée pour cette matière. Lance un quiz !")
        return
    rows = []
    for chap in dict.fromkeys(q["chap"] for q in QS):
        qs = [q for q in QS if q["chap"] == chap]
        seen = [q for q in qs if q["id"] in prog]
        ok = sum(prog[q["id"]]["ok"] for q in seen)
        ko = sum(prog[q["id"]]["ko"] for q in seen)
        rows.append({"Chapitre": chap, "Questions": len(qs), "Vues": len(seen),
                     "Maîtrisées": sum(1 for q in seen if prog[q["id"]]["last"]),
                     "Réussite": f"{100 * ok / (ok + ko):.0f} %" if ok + ko else "—"})
    st.dataframe(rows, use_container_width=True, hide_index=True)
    wrong = [q for q in QS if prog.get(q["id"], {}).get("last") is False]
    st.subheader(f"Questions à retravailler ({len(wrong)})")
    for q in wrong:
        with st.expander(f"{q['id']} · {q['q'][:110]}"):
            render_feedback(q, list(range(len(q["choix"]))), None)
    if st.button("🗑️ Réinitialiser ma progression sur cette matière"):
        for q in QS:
            prog.pop(q["id"], None)
        save_progress()
        st.rerun()


# ------------------------------------------------------------------ routage
if mode == "📚 Fiches de révision":
    st.title(f"{ICONS.get(subj['slug'], '📘')} {subj['title']} : fiches de révision")
    page_fiches()
elif mode == "📊 Statistiques":
    page_stats()
else:
    quiz = st.session_state.get("quiz")
    if quiz is None or quiz["mode"] != mode or quiz["slug"] != subj["slug"]:
        st.title(f"{ICONS.get(subj['slug'], '📘')} {subj['title']} : QCM")
        st.markdown(
            "Choisis tes sources et chapitres dans la barre latérale, puis clique sur **🚀 Nouveau quiz**.\n\n"
            "- **Entraînement** : correction immédiate, explication de chaque option et citations du cours\n"
            "- **Examen blanc** : 30 questions façon DS, note sur 20 à la fin\n"
            "- **Revoir mes erreurs** : uniquement les questions ratées la dernière fois\n"
        )
        if mode == "🔁 Revoir mes erreurs" and not pool:
            st.success("Aucune erreur enregistrée sur cette sélection 🎉")
    elif mode == "📝 Examen blanc":
        page_exam()
    else:
        page_training()
