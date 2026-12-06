# Révisions ING5 : fiches + QCM corrigés et sourcés

Fiches de révision et QCM d'entraînement pour les partiels d'ING5 : **NLP, Gen IA, Graph Analytics, Deep Learning**.

Chaque réponse est **expliquée** et **justifiée par des citations courtes des supports de cours**, avec le fichier et la page ou la slide. Vous pouvez donc vérifier vous-même chaque correction dans vos propres PDF.

## 🎯 Réviser en ligne (rien à installer)

👉 **https://antoinelal.github.io/revisions-ing5/**

Pour chaque matière, deux onglets :
- **📚 Fiches** : lecture section par section, avec une recherche par mot-clé (« LoRA », « Dijkstra »…) ;
- **📝 QCM** : filtres par annale ou par chapitre, mélange, notation « tout ou rien », explications et citations du cours après chaque réponse, possibilité de refaire uniquement ses erreurs.

## 🖥️ Appli Streamlit (en local)

Elle propose les mêmes fiches et QCM, avec en plus un **examen blanc noté sur 20**, le **suivi de progression** (enregistré dans `progression.json`) et un mode **« Revoir mes erreurs »**.

```bash
git clone https://github.com/AntoineLal/revisions-ing5.git
cd revisions-ing5
pip install -r requirements.txt
streamlit run app.py
```

## 📚 Contenu

<!-- BEGIN TABLE -->
| Matière | Fiches | QCM | Corrigé | Questions | dont annales |
|---|---|---|---|---|---|
| NLP | [fiches](matieres/nlp/fiches.md) | [qcm](matieres/nlp/qcm.md) | [corrigé](matieres/nlp/corrige.md) | 75 | 50 |
| Gen IA (IA générative) | [fiches](matieres/gen-ia/fiches.md) | [qcm](matieres/gen-ia/qcm.md) | [corrigé](matieres/gen-ia/corrige.md) | 74 | 40 |
| Graph Analytics | [fiches](matieres/graph-analytics/fiches.md) | [qcm](matieres/graph-analytics/qcm.md) | [corrigé](matieres/graph-analytics/corrige.md) | 68 | 36 |
| Deep Learning | [fiches](matieres/deep-learning/fiches.md) | [qcm](matieres/deep-learning/qcm.md) | [corrigé](matieres/deep-learning/corrige.md) | 40 | 0 |

**Total : 257 questions, 334 citations vérifiées automatiquement contre les supports.**
<!-- END TABLE -->

**« Annales »** désigne les questions reprises des DS des années précédentes, réécrites et corrigées (les DS NLP et Gen IA, en anglais à l'origine, sont traduits en français) :
- NLP : DS des initiaux 2026 ;
- Gen IA : DS des initiaux 2026 ;
- Graph Analytics : DS 2024 et DS déc. 2025.

Les autres questions sont construites à partir des cours, des TP et des projets.

| Matière | Format du DS |
|---|---|
| NLP | plusieurs bonnes réponses possibles (le nombre est indiqué) |
| Gen IA | une seule bonne réponse |
| Graph Analytics | une seule bonne réponse |
| Deep Learning | pas d'annale ; le nombre de bonnes réponses est indiqué |

## ⚠️ À lire avant de réviser

- **Ce n'est pas un corrigé officiel.** Les réponses aux annales ont été déduites des supports de cours ; aucune correction des enseignants n'était disponible.
- Les citations marquées **« Hors support »** relèvent de connaissances générales absentes des supports (par exemple MPM et Neo4j en Graph Analytics). Vérifiez-les avec plus de prudence.
- Les questions jugées ambiguës sont signalées par ⚠️ dans leur explication.
- Les supports de cours eux-mêmes **ne sont pas inclus** dans ce dépôt : ils appartiennent aux enseignants. Seules de courtes citations sont reproduites, pour permettre la vérification.

## 🐞 Signaler une erreur

Ouvrez une **issue** en indiquant l'identifiant de la question (par exemple `GENAI-DS17`) et, si possible, la page du cours qui contredit la réponse. Les *pull requests* sont aussi bienvenues.

## 🛠️ Pour les contributeurs

Les questions sont écrites en Python dans `src/` : un fichier par matière et par type (annale ou cours). Le reste est généré :

```bash
python build.py                                 # régénère qcm.md, corrige.md, docs/data.js et le tableau du README
python tools/verify.py <dossier_textes_extraits> # vérifie que chaque citation figure mot pour mot à la page indiquée
```

`verify.py` a besoin des textes extraits des supports (un fichier `.txt` par support, avec des marqueurs `===== PAGE n =====`). Ces textes ne sont pas publiés.
