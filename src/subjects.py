"""Assemble les matières (ordre d'affichage)."""
import importlib

_DEF = [
    ("nlp", "NLP", ["nlp_ds", "nlp_cours"]),
    ("gen-ia", "Gen IA (IA générative)", ["genai_ds", "genai_cours"]),
    ("graph-analytics", "Graph Analytics", ["graph_ds", "graph_cours"]),
    ("deep-learning", "Deep Learning", ["dl_cours"]),
]

SUBJECTS = []
for slug, title, mods in _DEF:
    qs = []
    for m in mods:
        try:
            qs += importlib.import_module(m).QUESTIONS
        except ModuleNotFoundError:
            pass
    SUBJECTS.append(dict(slug=slug, title=title, questions=qs))
