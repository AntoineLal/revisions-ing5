# Révisions ING5 : fiches + QCM corrigés et sourcés

Fiches de révision et QCM d'entraînement pour les partiels d'ING5 : **NLP, Gen IA, Graph Analytics, Deep Learning**.

Chaque réponse est **expliquée** et **justifiée par des citations courtes des supports de cours**, avec le fichier et la page ou la slide. Vous pouvez donc vérifier vous-même chaque correction dans vos propres PDF.

## 🎯 Quiz interactif

👉 **https://antoinelal.github.io/revisions-ing5/**

Le quiz propose :
- un choix de la matière ;
- des filtres par source (annale ou cours) et par chapitre ;
- le mélange des questions ;
- une notation « tout ou rien » ;
- l'affichage des explications et des citations après chaque réponse ;
- la possibilité de refaire uniquement ses erreurs.

Sans connexion : ouvrez `docs/index.html` dans un navigateur.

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

**« Annales »** désigne les questions reprises des DS des années précédentes, réécrites et corrigées :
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
