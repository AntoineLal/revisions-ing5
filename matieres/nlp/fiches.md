# NLP : fiches de révision

> **Format de l'examen** : 2 h, 50 QCM. Partie I : 20 questions à 0,25 pt ; partie II : 30 questions à 0,5 pt. Une ou plusieurs bonnes réponses, dont le nombre est indiqué. Tout ou rien, pas de points négatifs. Le DS des initiaux est en anglais ; ses questions sont traduites en français dans ce dépôt.
> Références : `L0x p.N` = leçon x, page N du PDF.
> **Méthode conseillée** : lire d'abord le glossaire, puis chaque section. Comme le barème est « tout ou rien », il faut savoir écarter **chaque** mauvaise option : les encadrés « ⚠️ Piège » listent les confusions classiques.

---

## 0. Glossaire (sigles et termes clés)

**Sigles**

| Sigle | Développé | En clair |
|---|---|---|
| **NLP** | Natural Language Processing | Traitement automatique du langage : faire comprendre et produire du texte à une machine. |
| **NLU** | Natural Language Understanding | La partie « compréhension » : classer, extraire, analyser le sentiment. |
| **NLG** | Natural Language Generation | La partie « production » : traduire, résumer, répondre. |
| **BoW** | Bag of Words | « Sac de mots » : on compte les mots, sans tenir compte de leur ordre. |
| **TF** | Term Frequency | Fréquence d'un mot dans un document. |
| **IDF** | Inverse Document Frequency | Rareté d'un mot dans le corpus : ln(N / nombre de documents qui le contiennent). |
| **TF-IDF** | TF × IDF | Poids élevé pour un mot fréquent dans ce document mais rare ailleurs. |
| **POS** | Part-Of-Speech (tagging) | Étiquetage grammatical : nom, verbe, adjectif… |
| **NER** | Named Entity Recognition | Repérer les noms de personnes, lieux, organisations… |
| **NLTK** | Natural Language ToolKit | Bibliothèque Python de NLP (tokenisation, stopwords…). |
| **LSA** | Latent Semantic Analysis | Analyse sémantique par décomposition SVD de la matrice termes × documents. |
| **SVD** | Singular Value Decomposition | Factorisation de matrice qui garde les dimensions principales. |
| **LDA** | Latent Dirichlet Allocation | Modèle de thèmes : chaque document est un mélange de thèmes. |
| **ANN** | Artificial Neural Network | Réseau de neurones artificiel (couches entrée, cachées, sortie). |
| **RNN** | Recurrent Neural Network | Réseau avec une boucle : un état caché transmis d'un mot au suivant. |
| **LSTM** | Long Short-Term Memory | RNN avec une cellule mémoire et des portes, pour retenir sur le long terme. |
| **ESN** | Echo State Network | RNN dont les poids récurrents sont fixés au hasard ; seule la sortie est apprise. |
| **ReLU** | Rectified Linear Unit | Activation max(0, z). |
| **SVM** | Support Vector Machine | Classifieur qui cherche la frontière de **marge maximale**. |
| **RBF** | Radial Basis Function | Noyau gaussien des SVM : exp(−γ‖x − l‖²). |
| **TP / FP / FN / TN** | True/False Positive/Negative | Vrais positifs, faux positifs, faux négatifs, vrais négatifs. |
| **F1** | F1-score | Moyenne harmonique de la précision et du rappel. |
| **ROC / AUC** | Receiver Operating Characteristic / Area Under Curve | Courbe taux de vrais positifs vs faux positifs ; aire sous cette courbe. |
| **k-fold** | — | Validation croisée : k découpages train/validation successifs. |
| **BERT** | Bidirectional Encoder Representations from Transformers | Transformer encodeur, lit dans les deux sens. |
| **SBERT** | Sentence-BERT | BERT adapté pour produire un vecteur par **phrase**, comparable par cosinus. |
| **MLM** | Masked Language Modeling | Pré-entraînement : masquer des mots et les deviner. |
| **NSP** | Next Sentence Prediction | Pré-entraînement : la phrase B suit-elle la phrase A ? |
| **GPT** | Generative Pre-trained Transformer | Transformer décodeur, génère token par token. |
| **T5** | Text-To-Text Transfer Transformer | Transformer encodeur–décodeur (entrée texte → sortie texte). |
| **FFN** | Feed-Forward Network | Petit réseau dense appliqué à chaque token dans un bloc Transformer. |
| **LLM** | Large Language Model | Grand modèle de langage. |
| **RAG** | Retrieval-Augmented Generation | Chercher des documents puis les donner au LLM pour répondre. |
| **QA** | Question Answering | Tâche de réponse à des questions. |
| **ReAct** | Reason + Act | Agent qui alterne raisonnement et action. |
| **BLEU / ROUGE** | Bilingual Evaluation Understudy / Recall-Oriented Understudy for Gisting Evaluation | Métriques de recouvrement de mots entre une sortie et une référence. |
| **BERTScore** | — | Similarité sémantique entre sortie et référence, calculée avec BERT. |
| **OOV** | Out-Of-Vocabulary | Mot absent du vocabulaire appris. |

**Termes clés**

| Terme | Définition |
|---|---|
| **Corpus** | Ensemble des documents étudiés. |
| **Token / tokenisation** | Unité de texte (mot, sous-mot) ; découper le texte en tokens. |
| **Stopwords** | Mots très fréquents et peu informatifs (« the », « de »…), souvent retirés. |
| **Stemming** | Couper la fin des mots par règle (« running » → « run ») ; le résultat n'est pas toujours un vrai mot. |
| **Lemmatisation** | Ramener un mot à sa forme du dictionnaire (« ran » → « run »). |
| **N-gramme** | Suite de n mots consécutifs (bigramme = 2 mots). |
| **Embedding** | Vecteur **dense** qui représente un mot ou un texte ; des sens proches donnent des vecteurs proches. |
| **Similarité cosinus** | cos(a, b) = a·b / (‖a‖‖b‖), entre −1 et 1 : mesure l'angle entre deux vecteurs. |
| **Fuite de données (data leakage)** | Information du jeu de test qui « fuit » dans l'entraînement : les scores deviennent trop optimistes. |
| **Hyperparamètre** | Réglage choisi avant l'entraînement (C, γ, nombre de couches…). |
| **Vecteurs de support** | Points d'entraînement les plus proches de la frontière d'un SVM ; eux seuls la déterminent. |
| **Chunk** | Morceau de document indexé dans un RAG. |
| **Base vectorielle** | Base qui stocke des embeddings et retrouve les plus proches (Qdrant, FAISS). |

---

## 1. Fondamentaux (L01)

**Qu'est-ce que le NLP ?** Faire **comprendre, interpréter et générer** le langage humain à une machine.
- NLP **classique** : règles + statistiques (comptages, TF-IDF…).
- NLP **assisté par l'IA** : deep learning, LLM.

**Niveaux d'analyse linguistique** (L01 p.5)

| Niveau | Étudie | Exemple |
|---|---|---|
| **Phonologie** | les sons | prononciation de « ch » |
| **Morphologie** | la structure des mots et leurs relations systématiques | « in-croy-able », pluriels |
| **Syntaxe** | la structure des phrases | sujet – verbe – complément |
| **Sémantique** | le sens **littéral** | « il pleut » = de l'eau tombe |
| **Pragmatique** | l'**usage** en contexte | « tu as l'heure ? » = demande, pas question oui/non |

> ⚠️ Piège : le sens littéral, c'est la **sémantique**, pas la phonologie ni la pragmatique.

**Données non structurées** : **80–90 %** des données mondiales (L01 p.11) : textes, e-mails, avis, images…
- Un CSV avec une colonne de texte libre est un **conteneur structuré au contenu non structuré** (L01 p.10).

**Text mining vs NLP** (L01 p.13) : **text mining = méthodologie** (la démarche pour découvrir de la connaissance dans du texte) ; **NLP = techniques** (les outils qu'elle utilise).

**NLU vs NLG**
- NLU (*compréhension*) : classification, sentiment, extraction d'entités.
- NLG (*génération*) : traduction, résumé, réponse, réponse à un e-mail.

**Voyant Tools** : Cirrus (nuage de mots, basé sur la fréquence), Trends (fréquence relative par segment). Ce sont de **simples statistiques** : ni désambiguïsation, ni « thème principal » garanti.

## 2. Pipeline et prétraitement (L02)

**Pipeline** : nettoyage → tokenisation → normalisation → vectorisation → modélisation.

| Étape | Ce qu'on fait | ⚠️ Attention |
|---|---|---|
| Nettoyage | minuscules, ponctuation, balises HTML, stopwords | retirer « not » détruit la négation ; retirer les chiffres abîme « iPhone 15 » |
| Tokenisation | par mot, en sous-mots (« un / happi / ness »), en multi-mots (« New York ») | les sous-mots gèrent les mots rares (OOV) |
| Normalisation | contractions (« don't » → « do not », la négation devient explicite), nombres, accents | — |
| Stemming / lemmatisation | « running », « ran » → « run » | le stemming peut produire des non-mots ; la lemmatisation donne la forme du dictionnaire |
| POS tagging | catégorie grammaticale de chaque mot | ne donne **aucun** sentiment |

### Vectorisation : transformer du texte en nombres (L02 p.12)

**Bag of Words (BoW)**
- Un vecteur par document, une colonne par mot du vocabulaire, la valeur = nombre d'occurrences.
- Ignore l'ordre : « dog bites man » et « man bites dog » ont le **même** vecteur (cosinus = 1). Les **bigrammes** rétablissent un ordre local.
- Vecteurs **creux** (beaucoup de 0) et de grande dimension.

**TF-IDF** (L02 p.14)
- **TF** = nombre d'occurrences / longueur du document.
- **IDF** = ln(N / df), avec N = nombre de documents et df = nombre de documents contenant le mot.
- Un mot présent dans **tous** les documents a IDF = ln(1) = **0** : il ne sert à rien pour distinguer les documents.
- Exemple : N = 4 documents, « python » apparaît dans 1 seul → IDF = ln 4 ≈ 1,39 ; « data » apparaît dans les 4 → IDF = 0.
- C'est **purement statistique** : TF-IDF ne comprend **pas** le sens des mots.

**Embeddings statiques : Word2Vec, GloVe, FastText**
- Vecteurs **denses** (≈ 100–300 dimensions) appris de sorte que les mots de sens proche soient proches.
- **Statiques** : un seul vecteur par mot, quel que soit le contexte.
- GloVe repose sur la co-occurrence **globale** ; FastText sur les **n-grammes de caractères** (il gère les mots inconnus).

**Embeddings contextuels : BERT, SBERT, GPT** : le vecteur d'un mot **dépend du contexte** (« Java » le langage ≠ « Java » l'île).

| Représentation | Dense ? | Contexte ? | Sens ? |
|---|---|---|---|
| BoW, TF-IDF | non (creux) | non | non |
| Word2Vec, GloVe, FastText | oui | non (statique) | oui |
| BERT, SBERT, GPT | oui | **oui** | oui |

### Code de TP à connaître

- `TfidfVectorizer(ngram_range=(1,2), min_df=2, max_features=3000)` : unigrammes **et** bigrammes ; on garde les termes présents dans **au moins 2** documents ; **au plus** 3000 colonnes.
- ⚠️ **Fuite de données** : appeler `fit_transform` sur **tout** le corpus avant le découpage train/test est une erreur (l'IDF « voit » le test). Il faut découper d'abord, puis `fit` sur le train et `transform` sur le test, ou utiliser un `Pipeline`.
- NLTK : `word_tokenize(text.lower())` ; `isalpha()` garde les tokens purement alphabétiques (supprime ceux qui contiennent des chiffres) ; la liste de stopwords anglaise contient « not ».

## 3. Réseaux de neurones et RNN (L03)

### 3.1 Réseau de neurones artificiel (ANN)

- Couches : **entrée** (les features) → **cachées** (transformations non linéaires) → **sortie** (la prédiction).
- Un neurone calcule z = Σ wᵢxᵢ + b, puis applique une **activation**.
- Entraînement : propagation avant, calcul de l'erreur, **rétropropagation** du gradient, mise à jour des poids.

| Activation | Formule / sortie | Usage |
|---|---|---|
| Seuil | 0 ou 1 | historique (perceptron) |
| **Sigmoïde** | 1/(1+e⁻ᶻ), entre **0 et 1** | sortie binaire (probabilité) |
| **Tanh** | entre **−1 et 1**, centrée en 0 | couches cachées, RNN |
| **ReLU** | max(0, z), **non bornée** en haut | couches cachées (converge vite) |

- Usage du cours : **ReLU dans les couches cachées, sigmoïde en sortie** pour une classification binaire (L03 p.27).
- Code Keras : `Dense(6, activation='relu', input_dim=11)` … `Dense(1, activation='sigmoid')`, `batch_size=10`, `epochs=100`.

### 3.2 RNN

**Idée** : lire une séquence mot par mot en gardant une **mémoire** : l'état caché hₜ = f(W·xₜ + U·hₜ₋₁ + b), transmis au pas suivant (boucle de rétroaction).

**Architectures**

| Type | Entrée → sortie | Exemple |
|---|---|---|
| One-to-many | une valeur → une séquence | génération de texte, légende d'image |
| **Many-to-one** | une séquence → une valeur | sentiment, thème d'un article |
| Many-to-many | séquence → séquence | traduction, POS par token |

**Déroulement dans le temps** : on « déplie » le réseau sur les T pas. **Les poids et les biais sont partagés** entre les pas : le nombre de paramètres **n'augmente pas** avec la longueur de la séquence (L03 p.111-113).

**Gradient explosif / évanescent**
- En rétropropagation, le gradient est multiplié à chaque pas par le poids récurrent.
- Poids 2 sur 4 pas : 2⁴ = 16 → **explosion**. Poids 0,5 : 0,5⁴ = 1/16 → **évanescence** (le réseau oublie le début de la phrase).
- Contre l'**explosion** : **gradient clipping** (on plafonne la norme du gradient).
- Contre l'**évanescence** : bonne **initialisation**, **Echo State Networks**, **LSTM** (idée clé : Wrec = 1, la mémoire passe sans être écrasée) (L03 p.133).

**Elman vs Jordan** (L03 p.137-139)
- **Elman** : renvoie l'**état caché** précédent (unités de contexte).
- **Jordan** : renvoie la **sortie** précédente.

**Exercice type** : h(t) = ReLU(2·x(t) + 0,5·h(t−1)), avec h(0) = 0 et x = 1, 0, 1.
- t = 1 : ReLU(2 + 0) = **2** ;
- t = 2 : ReLU(0 + 1) = **1** ;
- t = 3 : ReLU(2 + 0,5) = **2,5**.

### 3.3 LSTM

Deux mémoires : l'**état de cellule cₜ** (long terme) et l'**état caché hₜ** (sortie à chaque pas). Trois **portes** à valeurs entre 0 et 1 (sigmoïdes) :

| Porte | Rôle |
|---|---|
| **Oubli fₜ** | quelle part de cₜ₋₁ on **garde** |
| **Entrée iₜ** | quelle part du candidat gₜ (tanh) on **ajoute** |
| **Sortie oₜ** | quelle part de la mémoire on **expose** dans hₜ |

- **cₜ = fₜ · cₜ₋₁ + iₜ · gₜ** et **hₜ = oₜ · tanh(cₜ)**.
- Exemple : f = 0,5, cₜ₋₁ = 0,8, i = 0,5, g = 0,4 → cₜ = 0,4 + 0,2 = **0,6**.
- La mise à jour est **additive** : le gradient traverse le temps sans être multiplié à chaque pas, d'où la mémoire longue.

### 3.4 Keras pour les séquences

- `pad_sequences(maxlen=4, padding='post', truncating='pre')` :
  - [1, 2] → [1, 2, 0, 0] (zéros ajoutés **à la fin**) ;
  - [3, 4, 5, 6, 7] → [4, 5, 6, 7] (tronqué **au début**).
- `Embedding(10000, 128)` sur une entrée (32, 200) → sortie **(32, 200, 128)** : 32 phrases × 200 tokens × 128 dimensions.
- `LSTM(64, return_sequences=True)` → (batch, 200, 64) (une sortie par pas) ; `LSTM(32)` → (batch, 32) (seulement la dernière).
- Choix de la sortie et de la perte :

| Tâche | Couche de sortie | Perte |
|---|---|---|
| Binaire | `Dense(1, sigmoid)` | `binary_crossentropy` |
| K classes, labels entiers | `Dense(K, softmax)` | `sparse_categorical_crossentropy` |
| K classes, labels one-hot | `Dense(K, softmax)` | `categorical_crossentropy` |

## 4. Évaluation et SVM (L04)

### 4.1 Découper les données

| Jeu | Rôle |
|---|---|
| Entraînement (train) | apprendre les poids |
| **Validation** | régler les **hyperparamètres** et choisir le modèle |
| Test | évaluer **une seule fois**, à la fin |

- **Échantillonnage stratifié** : garder la même répartition des classes dans chaque sous-ensemble.
- ⚠️ Régler les hyperparamètres sur le test = **fuite de données**.
- Autres outils : courbe ROC, **k-fold**, `GridSearchCV` (sur le train, avec le vectoriseur **dans** le `Pipeline`).
- 98 % en train contre 67 % en validation : **surapprentissage** → régulariser, vérifier les distributions.

### 4.2 Métriques (matrice de confusion)

| | Prédit positif | Prédit négatif |
|---|---|---|
| **Vraiment positif** | TP | FN |
| **Vraiment négatif** | FP | TN |

- **Précision** = TP / (TP + FP) : « quand je dis positif, ai-je raison ? »
- **Rappel** = TP / (TP + FN) : « parmi les vrais positifs, combien ai-je trouvés ? »
- **Accuracy** = (TP + TN) / N.
- **F1 = 2·P·R / (P + R)** : moyenne **harmonique**. Elle n'est élevée que si P **et** R sont élevés.

**Exemples du cours**
- Cancer : P = 100 %, R = 33 % → F1 = 2 × 1 × 0,33 / 1,33 ≈ **0,50** (L04 p.16). La moyenne arithmétique (0,665) serait trompeuse : beaucoup de cancers sont manqués.
- Fake news : TP = 30, FP = 10, FN = 20, TN = 40 → P = 30/40 = **75 %**, R = 30/50 = **60 %**, Acc = 70/100 = **70 %**.

### 4.3 SVM

**Idée** : parmi toutes les droites (hyperplans) qui séparent les classes, choisir celle qui **maximise la marge**, c'est-à-dire la distance aux points les plus proches. Ces points sont les **vecteurs de support** : eux seuls fixent la frontière (L04 p.26).

**Fonction de décision** f(x) = wᵀx + b :
- f(x) = 0 : sur la frontière ; f(x) > 0 : côté positif ; f(x) = ±1 : sur les bords de la marge.
- Exemple : f(x) = 2x₁ − x₂ − 1 → f(1,1) = 0 (sur la frontière) ; f(2,1) = 2 (positif) ; f(0,1) = −2 (négatif).

**Marge souple** : on autorise quelques erreurs. **C grand** = violations fortement pénalisées (marge étroite, risque de surapprentissage) ; C petit = marge large, plus tolérante.

**Astuce du noyau** : quand les données ne sont pas linéairement séparables, un noyau calcule une similarité qui revient à travailler dans un espace de plus grande dimension.

| Noyau | Quand l'utiliser |
|---|---|
| Linéaire | données (presque) linéairement séparables ; texte avec beaucoup de features |
| Polynomial | interactions entre features |
| **RBF** (gaussien) | **quand on n'a aucune connaissance préalable** sur les données (L04 p.43) |
| Sigmoïde | proche d'un réseau de neurones |

- RBF : K(x, l) = exp(−γ‖x − l‖²), avec **γ = 1/(2σ²)** et l un point de repère (landmark).
- **γ ↑** (σ ↓) : chaque point a une influence plus **locale** → frontière plus tortueuse → risque de surapprentissage.

**Avantages / inconvénients** (L04 p.48-49)
- ✅ Efficace en **haute dimension** ; **économe en mémoire** (seuls les vecteurs de support comptent).
- ❌ **Lent** à entraîner sur de gros volumes ; ne fournit **pas directement de probabilités**.

**Pourquoi c'est bon pour le texte** : le texte vectorisé (TF-IDF) donne des vecteurs **creux de très haute dimension**, cas où les SVM excellent (L04 p.52). TP : catégories de BBC News, avec titre + contenu en entrée et la catégorie en cible (jamais dans X).

## 5. Analyse sémantique et Transformers (L05)

### 5.1 Méthodes d'analyse sémantique

| Famille | Méthodes |
|---|---|
| **Classiques** (statistiques) | BoW, TF-IDF, **LSA** (SVD de la matrice termes × documents), **LDA** (thèmes) |
| **Linguistiques** | **WordNet** (synsets = ensembles de synonymes), règles syntaxiques, **ontologies** (concepts + relations typées) |
| **Neuronales** | Word2Vec, GloVe, fastText (un vecteur par mot) → Doc2Vec → **BERT / SBERT** (contextuels) |

### 5.2 Similarité cosinus

- cos(a, b) = a·b / (‖a‖ × ‖b‖), entre −1 et 1.
- Elle compare la **direction** des vecteurs, pas leur longueur : un document long et un court sur le même sujet ont la même direction mais des normes différentes. La direction (le sens) importe plus que la magnitude (le nombre de mots).
- Exemple avec q = (1, 0) : a = (3, 0) → **1** ; b = (0, 2) → **0** ; c = (−2, 0) → **−1**.

### 5.3 Transformer (Vaswani et al., 2017 ; l'attention vient de Bahdanau, 2014)

**Trois familles**

| Famille | Exemples | Usage |
|---|---|---|
| Encodeur seul | **BERT** | comprendre (classification, NER, similarité) |
| Décodeur seul | **GPT**, LLaMA | générer |
| Encodeur–décodeur | **T5** | transformer une entrée en sortie (traduction, résumé) |

**Composants** : encodage positionnel (donne l'ordre des mots), multi-head attention, connexions résiduelles (aident le gradient à passer), LayerNorm, FFN.

**Attention = softmax(QKᵀ / √dₖ) · V**
- Chaque token produit une **requête Q**, une **clé K** et une **valeur V**.
- Q·K mesure la **compatibilité** entre deux tokens ; le softmax transforme ces scores en poids qui somment à 1 ; on fait la moyenne pondérée des **V** (l'information transmise). dₖ = dimension des clés (diviser par √dₖ évite des scores trop grands).
- Exemple : poids (0,5 ; 0,25 ; 0,25) sur v₁ = (2, 0), v₂ = (0, 2), v₃ = (2, 2) → 0,5·(2,0) + 0,25·(0,2) + 0,25·(2,2) = **(1,5 ; 1)**.
- **Multi-têtes** : plusieurs attentions en parallèle, chacune repère un type de relation. 8 têtes × 64 = 512 features par token → forme **(10, 512)** pour 10 tokens.
- ⚠️ Un fort poids d'attention ne **prouve** pas une interprétation linguistique (L05 p.36).

### 5.4 BERT et SBERT

- **BERT** : encodeur **bidirectionnel**, pré-entraîné par **MLM** (masquer des mots et les prédire) + **NSP**. Ses embeddings bruts ne sont **pas optimisés pour la similarité cosinus** (L05 p.45).
- **SBERT** : BERT adapté (réseau siamois + pooling) pour produire **un vecteur par phrase**, comparable par cosinus. Usages : recherche sémantique, clustering, recommandation.
- `all-MiniLM-L6-v2` → vecteurs de **384 dimensions**. Pour 12 textes : `encode` → (12, 384) ; `cos_sim(E, E)` → matrice **12×12**.
- ⚠️ « Access is authorized » et « Access is not authorized » ont un cosinus ≈ **0,88** : un cosinus élevé ne prouve ni l'équivalence ni l'implication ; ce n'est **pas** une probabilité. Une règle de détection de négation ou une vérification de contradiction peut aider.
- Multilingue (anglais + français) : `paraphrase-multilingual-MiniLM-L12-v2`. On ne compare **jamais** des vecteurs issus de deux modèles différents.

### 5.5 Fine-tuning vs prompting

- **Fine-tuning** : on continue l'entraînement sur sa tâche → les **poids changent**.
- **Zero-shot / few-shot** : on décrit la tâche (et on donne quelques exemples) dans le prompt → **poids inchangés**.

**Limites des Transformers** : coût de calcul, **biais** reproduits depuis les données, **hallucinations**, faible interprétabilité, fenêtre de contexte finie.

## 6. Agents, RAG et multi-LLM (L06)

### 6.1 Limites des LLM et agents

**Limites des LLM** (L06 p.4-7) : fenêtre de contexte limitée, **hallucinations**, sensibilité au prompt. Ils privilégient la **fluidité** à l'exactitude.

**Agent** : boucle percevoir → raisonner (LLM) → agir (outils) → observer → répéter (L06 p.17).

| Agent | Principe | ✅ Forces | ❌ Limites |
|---|---|---|---|
| **ReAct** | réflexion → action → observation, en boucle, jusqu'à la réponse | flexible, adaptatif | lent, boucles inutiles |
| **Plan-Execute** | plan complet d'abord, puis exécution sans replanification majeure | structuré, efficace, peu d'actions redondantes | peu flexible si ça tourne mal, dépend du plan initial |
| **Multi-outils** | choisit quel outil utiliser et quand | polyvalent | mauvais choix d'outil possible, intégration complexe |
| **Auto-correctif** | génère, évalue, corrige | plus précis, moins d'hallucinations | coût élevé, plus lent |

### 6.2 RAG : les composants (L06 p.29-37)

1. **Source de connaissances** (documents).
2. **Chunking** : découper en morceaux.
3. **Modèle d'embedding** : transformer chaque chunk en vecteur.
4. **Base vectorielle** (Qdrant, FAISS) : stocker les vecteurs.
5. **Encodeur de requête** : transformer la question en vecteur, avec le **même** modèle.
6. **Retriever** : trouver les chunks les plus proches (top-k).
7. **Augmentation du prompt** : requête + chunks récupérés = prompt augmenté.
8. **LLM générateur** : rédige la réponse.
9. *Updater* (optionnel) : nouveaux documents → extraction → chunking → embeddings → mise à jour de l'index.

> ➡️ Ajouter un document = l'indexer avec le **même** modèle d'embedding. On ne réentraîne **pas** le LLM.

### 6.3 Évaluer un RAG (L06 p.38-41)

- **Étape 1 : par composant** (tests unitaires) : le retriever ramène-t-il le bon contexte (Retrieval_Score) ? Le LLM répond-il bien quand on lui donne le bon contexte ?
- **Étape 2 : de bout en bout** (Quality_Score) : la réponse finale est-elle correcte, fondée sur les documents et pertinente ?
- L'**évaluation humaine** reste la plus fiable.
- **Top-k** plus grand : meilleure couverture, mais plus de bruit, plus de coût, risque de dépasser la fenêtre de contexte.
- Métriques de génération :
  - **BLEU / ROUGE** : recouvrement de mots → pénalisent une bonne paraphrase ;
  - **BERTScore** : similarité sémantique → ne garantit **pas** que les faits sont justes ;
  - validation par un expert, vérification de l'ancrage dans les sources.

### 6.4 LangChain vs LangGraph (L06 p.45-47)

- **LangChain** : briques (modèles, outils, mémoire), **chaînes** (étapes **séquentielles** : la sortie d'une étape devient l'entrée de la suivante) et agents.
- **LangGraph** (construit au-dessus de LangChain) : workflows sous forme de **graphes avec états**, **boucles** et coordination multi-agents. Au lieu de pipelines linéaires, des flux dynamiques et itératifs.

### 6.5 Multi-LLM, multi-agents, multimodal : trois concepts différents (L06 p.57)

| Concept | Définition |
|---|---|
| **Multi-LLM** | plusieurs modèles disponibles ; un **routeur** décide lequel utiliser |
| **Multi-agents** | plusieurs agents, chacun avec un rôle, des outils et un objectif (ils peuvent partager le **même** LLM) |
| **Multimodal** | traite plusieurs **types de données** (texte, image, audio, vidéo) |

**Routage multi-LLM** : selon la **tâche** (résumé, QA, code…), la **complexité** (tâche simple → petit modèle peu coûteux), le **domaine** ou la **performance**. Pipeline : prompt → détection d'intention → features (longueur, complexité, domaine) → décision, avec **fallback** et contraintes de coût et de latence.

### 6.6 Systèmes agentiques

- Un système **agentique** agit de manière autonome pour atteindre un objectif. Tous les systèmes multi-agents sont agentiques ; un système agentique peut n'avoir qu'**un seul** agent.
- Rôles typiques d'un workflow multi-agents : **Planner** (définit les étapes), **Executor** (réalise), **Reviewer** (évalue et valide).

| Framework | Usage principal |
|---|---|
| **CrewAI** | collaboration basée sur les **rôles** (équipe d'agents) |
| **AutoGen** | **conversation** entre agents |
| **LangGraph** | workflows **structurés** (graphes, états) |
| **LlamaIndex AgentWorkflow** | **RAG** et pipelines documentaires |
| OpenAI Agents SDK | agents avec outils et transferts entre agents |

## 7. Projet : recommandation de compétences

**Principe** : l'utilisateur remplit un questionnaire ; ses réponses sont encodées par **SBERT** et comparées par cosinus à des **blocs de compétences** de référence ; on en déduit un score et un métier recommandé.

- Questionnaire : échelle de **Likert** (« évaluez votre niveau en Python de 1 à 5 »), questions **ouvertes** (décrire ses expériences), questions guidées, QCM.
- Pour chaque bloc : on prend le **maximum** de similarité pour chaque entrée de l'utilisateur, puis la **moyenne**.
- **Score de couverture** = Σ WᵢSᵢ / Σ Wᵢ (moyenne pondérée des scores Sᵢ par bloc, de poids Wᵢ).
- Exemple, poids égaux : (0,85 + 0,78 + 0,40) / 3 = **0,68**.

| Score de couverture | Recommandation (Projet p.5) |
|---|---|
| **≥ 0,7** | Data Scientist |
| **0,5 à 0,7** | ML Engineer |
| **< 0,5** | Entry-level Analyst |

Avec 0,68 → **ML Engineer** (0,68 < 0,7).
