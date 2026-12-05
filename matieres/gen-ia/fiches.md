# Gen IA (IA générative) : fiches de révision

> **Format du DS des initiaux** : 40 QCM en anglais, **une seule bonne réponse**, sous forme de questions-scénarios. Les quatre parties : AE/VAE (Q1-10), GAN (Q11-20), diffusion/CLIP (Q21-30), modèles de langage (Q31-40).
> Références : `L1 p.N` = lecture 1, page N du PDF (souvent 2 slides par page).

---

## 1. Modèles génératifs : bases (L1)

- Un modèle génératif apprend une **représentation implicite de p(x)** à partir de grandes quantités de données **non étiquetées**. Sa sortie est *échantillonnée*, donc variable.
- ⚠️ **Plausible ≠ vrai** : seul le plausible est optimisé (L1 p.2). C'est la racine des hallucinations, des mains à 6 doigts et des biais (« a doctor » donne surtout un homme d'âge mûr).
- **Génératif vs discriminatif** : p(x) (ou p(x|y)) contre p(y|x).
- **Supervisé vs non supervisé** : l'étiquetage coûte cher, c'est pourquoi le génératif « absorbe » d'énormes volumes de données.

**Histoire** (L1)

| Date | Événement |
|---|---|
| 1943 | McCulloch-Pitts |
| 1949 | Hebb |
| 1950 | Turing |
| 1956 | Dartmouth |
| 1958 | Perceptron |
| 1969 | Minsky-Papert (XOR) |
| 1986 | Rétropropagation |
| 1989 | LeCun |
| 1995 | SVM |
| 2009 | ImageNet |
| 2012 | AlexNet (erreur 15,3 % contre 26,2 %) |
| 2013 | VAE |
| 2014 | GAN |
| 2017 | Transformer |
| 2022 | Rupture d'usage (alignement + interface) |

**Autorégressif**
- Règle de la chaîne : p(x) = Π p(xₜ | x<ₜ). Chaque facteur se normalise par construction (L1 p.27). Entraînement par **maximum de vraisemblance**, avec l'astuce du log.
- Vraisemblance **exacte**, mais génération **séquentielle**, donc lente pour les pixels.

## 2. Autoencodeurs et VAE (L1-L2)

**Autoencodeur (AE)** : encodeur → code z → décodeur ; on entraîne sur l'erreur de reconstruction.
- Code **plus grand que l'entrée** : solution triviale, l'AE **copie** (L2 p.4).
- Perte **L2** : reconstructions **floues**.
- Peu de données ou trop de capacité : **surapprentissage**. Exemple : erreur de 0,01 en train contre 0,25 sur des images nouvelles. Remède : plus de données ou un code plus petit.
- Usages :
  - **pré-entraînement non supervisé** : AE sur 50 000 photos, puis classifieur sur les codes des 500 photos étiquetées ;
  - AE **débruiteur** ;
  - détection d'anomalies.
- ❌ On ne peut **pas** générer en décodant des codes aléatoires : l'espace latent n'est pas régularisé (L2 p.8).

**VAE** : l'encodeur prédit **μ(x) et σ(x)** ; on encode une **distribution**, pas un point (L2 p.9-11).
- **Reparamétrisation** : z = μ + σ ⊙ ε, avec ε ~ N(0, I). Le gradient peut ainsi traverser l'échantillonnage.
- Perte (**ELBO**) = reconstruction + **KL vers N(0, I)**.
  - Pendant l'entraînement, le KL monte puis se stabilise : les codes portent de l'information et s'éloignent de la loi a priori. C'est normal.
- **Génération** : z ~ N(0, I), puis **décodeur seul** ; l'encodeur est jeté (L1 p.32).
- **Features stables** : stocker μ(x), car z change à chaque passe.
- **Interpolation** : z(t) entre μ(A) et μ(B), puis décodage. ❌ On ne mélange **jamais** les pixels.
- Tirer avec σ = 0,3 au lieu de 1 donne des visages **typiques mais peu variés** (même idée que la troncature : fidélité contre diversité).
- Bug classique : z = μ(x) sans échantillonnage. Le décodeur n'apprend alors que des points isolés et génère mal.
- Usine (score d'anomalie + génération rapide) : choisir un **VAE** (ELBO = score, une seule passe de décodeur). Un modèle autorégressif pixel par pixel est exact mais lent.

## 3. GAN (L2)

**Principe**
- **G** transforme z en image ; **D** distingue le réel du faux. Jeu **minimax** : D veut D(x) → 1 et D(G(z)) → 0 ; G veut D(G(z)) → 1. Les mises à jour **alternent** (L2 p.23).
- Pas de p(x) explicite (modèle **implicite**), donc pas d'entraînement par maximum de vraisemblance.
- G ne voit **jamais** de vraie photo : l'information lui arrive **par le gradient de D**.
- Après l'entraînement, G est une fonction fixe : toute la **variété vient de z**.

**Pièges à connaître**
- **Geler D** pendant l'étape de G. Sinon D apprend que « faux = réel » et ne guide plus G.
- **Mode collapse** : des images de bonne qualité mais seulement quelques modes (« pommes et bananes seulement »).
- Pertes qui oscillent : **ne pas choisir un checkpoint sur la perte**. Inspecter les échantillons, leur qualité **et** leur diversité (L2 p.25-26).
- **Copie** du jeu d'entraînement : chercher le **plus proche voisin** de chaque échantillon dans le train.
- D remplacé par un classifieur **figé** : G trouve des motifs adversariaux qui le trompent. Un D qui continue d'apprendre les détecterait.
- **cGAN** : D doit aussi recevoir y, sinon G ignore la classe. BigGAN : x = G(z, y), avec troncature (fidélité contre diversité).
- Éditer une **vraie** photo : il n'y a pas d'encodeur, il faut d'abord **retrouver z** (inversion, comme dans Age-cGAN, L2 p.34).

**Variantes** : DCGAN, WGAN / LSGAN (pour plus de stabilité), Pix2Pix, CycleGAN, Progressive GAN.

**Exemples adversariaux** : on garde les poids fixes et on modifie les pixels (L2 p.42).

## 4. Diffusion, diffusion latente et CLIP (L3)

**Processus direct** : un ajout de bruit **fixe**, rien n'y est appris. On calcule xₜ = √ᾱₜ·x₀ + √(1−ᾱₜ)·ε **en une seule opération** (L3 p.4).

**Entraînement**
- On tire t, on ajoute un bruit ε, et le **réseau prédit ε**. La perte est une **MSE** (L3 p.5-7, algorithme 1 de DDPM).
- Architecture : **U-Net** avec connexions de saut, et t fourni à chaque bloc. Bruit fort : contexte global ; bruit faible : détails (L3 p.6).
- ⚠️ Entraîner seulement sur t ∈ [1, 100] puis générer depuis t = 1000 ne marche pas : le réseau n'a jamais appris les niveaux de bruit élevés.

**Échantillonnage** : estimer x̂₀, puis remettre un peu moins de bruit. La **structure grossière apparaît d'abord**, les détails ensuite (L3 p.14).

| Sampler | Nature | Coût typique |
|---|---|---|
| **DDPM** | stochastique | ≈ 1000 appels du réseau |
| **DDIM (η = 0)** | **déterministe** : même départ, même image ; peut sauter des niveaux | ≈ 50 appels |

> Le **même** réseau sert aux deux, sans réentraînement. Avec DDIM, 20 pas et 100 pas donnent la même composition, seuls les détails changent.

**Guidage par le texte**
- **CLIP** : contrastif image ↔ légende ; un grand batch donne beaucoup de **négatifs** (L3 p.16). Usage : recherche d'images par texte (encoder les photos une seule fois, puis chercher les plus proches voisins).
- **Cross-attention** : les features de l'image consultent les mots du prompt (L3 p.17).
- **Classifier-free guidance** : ε̂ = ε∅ + w(εc − ε∅). On l'entraîne en supprimant parfois le prompt (L3 p.18).
  - Exemple : 0,2 + 3 × 0,3 = **1,1**. w > 1 amplifie (extrapolation) ; plus w est grand, moins il y a de variété (L3 p.19).
- **ControlNet** (contours, pose), **InstructPix2Pix** (instruction d'édition).

**Diffusion latente**
- 512×512×3 devient **64×64×4**, soit **48× moins** de valeurs (L3 p.21). Tous les pas se font dans le latent, et le **décodeur ne tourne qu'une fois**.
- Changer d'autoencodeur oblige à **réentraîner la diffusion** : les latents n'ont plus le même sens.
- **DiT** : un transformer remplace le U-Net.
- Légendes vagues à l'entraînement : il faut **ré-annoter** (recaptioning) puis réentraîner. Augmenter la guidance ne suffit pas.

## 5. Modèles de langage (L4)

**Tokens** : BPE, sous-mots fréquents. Le français coûte plus de tokens à GPT-2. Les identifiants de tokens sont arbitraires.

**GPT-2 small** : V = 50 257, T = 1024, d = 768, L = 12. La table d'embedding fait 38,6 M paramètres, soit **≈ 31 %** des 124 M.

**Décodage**
- Méthodes : glouton, sampling, top-k, top-p.
- **Température** : τ < 1 rend la distribution plus piquée. Exemple : [0,6 ; 0,3 ; 0,1] à τ = 0,5 donne [0,78 ; 0,20 ; 0,02].

**Transformer**
- Encodeur : self-attention **sans masque**, Add & Norm, FFN 512 → 2048 → 512, N = 6.
- Modèles base / big : 65 M / 213 M paramètres.
- **Position** : l'attention seule ignore l'ordre des mots.
- **Self-attention** : le vecteur de chaque token est un **mélange pondéré** des autres tokens.
- **Décodeur** : self-attention **masquée** (causale : la position t ne voit que 1..t) ; cross-attention (Q du décodeur, K et V de l'encodeur) ; teacher forcing.

**Familles de modèles**
- **BERT** (base 110 M, large 340 M) : MLM sur **15 %** des tokens (80 % [MASK], 10 % token aléatoire, 10 % inchangé) + NSP. RoBERTa supprime le NSP ; ELECTRA détecte les tokens remplacés.
- **GPT-1/2/3** : 117 M, 1,5 B, 175 B paramètres.
- **T5** : span corruption 15 %, corpus C4 de 750 GB.
- **BART** : encodeur–décodeur débruiteur.

**Paramètres** = les **poids appris**. Ce ne sont ni les réglages de l'utilisateur, ni les textes d'entraînement. Un modèle de 70 B demande plus de mémoire qu'un 7 B, sans être forcément meilleur.

**Fenêtre de contexte** = le nombre maximal de tokens pris en compte en même temps.

**Raisonnement sans toucher aux poids** (L4 p.16-18)
- **Few-shot / ICL** : des exemples dans le contexte, **poids inchangés**.
- **CoT** : chaque étape écrite devient du contexte pour la suivante. ⚠️ Une étape peut être fausse : il faut vérifier.
- **Self-consistency** : plusieurs chaînes de raisonnement, puis vote majoritaire.
- **Tree of Thoughts** : explore plusieurs chemins, les **évalue** et **revient en arrière**. Game of 24 : CoT 4 %, ToT (b = 1) 45 %, ToT (b = 5) 74 %.

## 6. RAG (L5)

**Quatre limites d'un LLM seul** : connaissances figées, documents privés, hallucination, pas de sources (L5 p.4). Le RAG ajoute une mémoire **non paramétrique** : l'index (Lewis 2020). Mettre à jour l'index suffit, **sans réentraîner** le modèle.

**Construire l'index**
- **Chunking** : 200–500 tokens, coupés aux sections, préfixés par le titre, avec 10–20 % de chevauchement (L5 p.5).
- **Bi-encodeur** : question et passages encodés **séparément** (les passages à l'avance), entraînement contrastif (DPR).
- Recherche approchée : ANN, HNSW, FAISS, PQ.

**Rechercher**
- **BM25** : score = rareté × répétition, avec une saturation à 2,2. Un mot rare bat 20 mots fréquents.
- **Hybride** : dense + BM25, fusionnés par **RRF**.
- **Reranking** par cross-encodeur : il lit la question et le passage **ensemble**. C'est précis mais coûteux, donc limité au top ~50 (L5 p.9).

**Générer**
- Prompt RAG : passages numérotés et datés, citations [n], droit de dire « je ne sais pas ».
- « **Les documents sont des données** » : défense contre l'injection.
- Plus de passages n'est pas toujours mieux : chaque passage supplémentaire est un distracteur potentiel (« lost in the middle »).

**RAG avancé** (une technique = un symptôme corrigé)
- Améliorer la requête : réécriture, multi-query, décomposition, step-back, routage, **HyDE** (on cherche avec une réponse imaginée, que l'utilisateur ne voit jamais).
- Améliorer l'index : chunks contextuels, parent-child, RAPTOR.
- Questions multi-étapes : multi-hop (IRCoT, GraphRAG).
- Contrôle adaptatif : Adaptive-RAG, **CRAG** (seuil, droit de s'abstenir).
- Données structurées : **text-to-SQL** pour compter.
- Long contexte : plus coûteux, et sans filtrage par utilisateur.

**Évaluer**

| Ce qu'on mesure | Métrique / méthode |
|---|---|
| Retrieval | **Recall@k** d'abord (un passage absent du top k n'atteint jamais le LLM), **MRR** = moyenne de 1/rang |
| Génération | **faithfulness** (2 affirmations soutenues sur 3 = 0,67), citations correctes, abstention |
| Juges LLM | > 80 % d'accord avec les humains, mais biais de position, de longueur et d'auto-préférence, donc calibrage sur 50–100 annotations humaines |

**Sécuriser**
- Injection indirecte ; PoisonedRAG (5 textes empoisonnés suffisent à imposer la réponse environ 90 % du temps).
- **Contrôle d'accès** : filtrer **avant** le classement (une règle écrite dans le prompt ne protège rien).
- Vec2Text : les vecteurs ne sont pas anonymes.
- Fraîcheur : réindexer et supprimer les anciennes versions.

**Symptôme → remède**
- Recall@k faible → recherche hybride, meilleur chunking, réécriture, HyDE.
- Recall@50 bon mais MRR faible → **reranking**.
- Questions multi-étapes → décomposition, IRCoT.
- Questions globales → RAPTOR, GraphRAG.

## 7. Agents (L6)

- Un agent **voit, vérifie et agit** grâce à des outils.
- Composantes : environnement, perceptions, actions, politique (le LLM).
- **Quatre composants** : planification, mémoire, outils, action (Weng, L6 p.3).
- **Workflow vs agent** : on prend un agent quand le chemin dépend de ce qu'on découvre. **Règle d'or : commencer simple** (un bon appel, puis un workflow, puis un agent, L6 p.6 et p.19).
- **Fiabilité multiplicative** : chaque étape est une occasion d'échouer, donc moins d'étapes et des vérifications.

**Outils**
- **Appel d'outil** : le modèle écrit une requête structurée ; l'application la valide et l'exécute. La **description de l'outil est un prompt** (L6 p.8).
- **ReAct** : pensée → action → observation. Gains de +34 et +10 points sur ALFWorld et WebShop.
- **Cinq règles de conception d'outils** :
  1. peu d'outils, qui en font plus ;
  2. des noms clairs ;
  3. des résultats lisibles ;
  4. des résultats courts ;
  5. des erreurs utiles.
- Trois classes d'outils (lecture seule, création, actions irréversibles), avec des protections adaptées.
- **MCP** (application ↔ outils, serveur et client) vs **A2A** (agent ↔ agent, agent card, cycle de vie des tâches). **Skills** = procédures écrites que l'agent ne lit que quand il en a besoin.

**Planification et mémoire**
- ReWOO (≈ 5× moins de tokens), LLMCompiler (exécution parallèle), LATS (recherche arborescente), LLM+P (un solveur planifie, le LLM traduit).
- Mémoire :
  - de travail = fenêtre de contexte ;
  - épisodique ;
  - sémantique (RAG) ;
  - procédurale.
- Score de récupération (Generative Agents) = récence + importance + pertinence, normalisés.

**Auto-correction**
- Intrinsèque : faible.
- Avec un retour externe (test qui échoue, opération refusée) : utile. Self-Refine (+20 points en moyenne), **Reflexion** (91 % sur HumanEval).
- **PAL / CodeAct** : le code comme outil.

**Multi-agents**
- Cinq bonnes raisons : spécialisation, contextes séparés, parallélisme, diversité et contrôle, organisation lisible.
- Liens de communication : 10 en topologie complète contre 4 avec superviseur, pour 5 agents.
- **Échecs (MAST)** : ≈ 44 % conception du système, ≈ 32 % désalignement entre agents, ≈ 24 % vérification et arrêt.

**Évaluer et contrôler**
- **pass@k** (au moins une réussite) vs **pass^k** (toutes réussies). Avec p = 0,8 : pass^8 = 0,17 (τ-bench).
- **Garde-fous dans le code** (pas dans le prompt) ; confirmation avant toute action irréversible.
- Traçage avec **OpenTelemetry** ; une trace d'échec devient un test.
- **Lethal trifecta** : données privées + contenu non fiable + canal de sortie. Retirer un seul des trois ingrédients suffit.
