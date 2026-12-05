# NLP : fiches de révision

> **Format de l'examen** : 2 h, 50 QCM. Partie I : 20 questions à 0,25 pt ; partie II : 30 questions à 0,5 pt. Une ou plusieurs bonnes réponses, dont le nombre est indiqué. Tout ou rien, pas de points négatifs. Le DS des initiaux est en anglais.
> Références : `L0x p.N` = leçon x, page N du PDF.

---

## 1. Fondamentaux (L01)

- **NLP** : faire comprendre, interpréter et générer le langage humain à une machine. On distingue le NLP *classique* (règles + statistiques) et le NLP *assisté par l'IA* (deep learning, LLM).
- **Niveaux d'analyse** (L01 p.5) :
  - **phonologie** : les sons ;
  - **morphologie** : la structure des mots ;
  - **syntaxe** : la structure des phrases ;
  - **sémantique** : le sens littéral ;
  - **pragmatique** : l'usage en contexte.
- **Données non structurées** : elles représentent **80–90 %** des données mondiales (L01 p.11).
  - Un CSV avec une colonne de texte libre est un **conteneur structuré au contenu non structuré** (L01 p.10).
- **Text mining = méthodologie**, **NLP = techniques** : le text mining utilise le NLP pour découvrir de la connaissance (L01 p.13).
- **NLU vs NLG** :
  - NLU (*compréhension*) : classification, sentiment, extraction d'entités ;
  - NLG (*génération*) : traduction, résumé, réponse.
- **Voyant Tools** : Cirrus (nuage de mots, basé sur la fréquence), Trends (fréquence relative par segment). Ce sont des statistiques : ni désambiguïsation, ni « thème principal » garanti.

## 2. Pipeline et prétraitement (L02)

**Pipeline** : nettoyage → tokenisation → normalisation → vectorisation → modélisation.

| Étape | À retenir |
|---|---|
| Nettoyage | minuscules, ponctuation, HTML, stopwords. ⚠️ Retirer « not » détruit la négation, et retirer les chiffres abîme les noms de modèles (« iPhone 15 »). |
| Tokenisation | par mot, en sous-mots (« un / happi / ness »), en multi-mots |
| Normalisation | expansion des contractions (« don't » → « do not », la négation devient explicite), nombres, accents |
| Stemming / lemmatisation | « running », « ran » → « run » ; la lemmatisation donne la forme du dictionnaire |
| POS tagging | catégorie grammaticale de chaque mot (aucun sentiment) |

**Vectorisation** (L02 p.12) :
- **BoW** : compte les occurrences, ignore l'ordre. « dog bites man » et « man bites dog » donnent le même vecteur, donc un cosinus de 1. Les bigrammes rétablissent un ordre local.
- **TF-IDF** : TF = count / longueur du document ; IDF = ln(N/df). Un mot présent dans **tous** les documents a un IDF de 0. C'est purement statistique, sans aucun sens (L02 p.14).
- **Word2Vec / GloVe / FastText** : vecteurs **denses et statiques** (un seul vecteur par mot). GloVe repose sur la co-occurrence globale ; fastText sur les n-grammes de caractères.
- **Contextuels** (BERT, SBERT, GPT) : le vecteur dépend du contexte (« Java » le langage ≠ « Java » l'île).

**Code TP à connaître**
- `TfidfVectorizer(ngram_range=(1,2), min_df=2, max_features=3000)` : unigrammes et bigrammes, termes présents dans au moins 2 documents, **au plus** 3000 colonnes.
- ⚠️ **Fuite de données** : appeler `fit_transform` sur tout le corpus avant le split est une erreur. Il faut découper d'abord, puis `fit` sur le train et `transform` sur le test, ou utiliser un `Pipeline`.
- NLTK : `word_tokenize(text.lower())`, `isalpha()` (supprime les tokens contenant des chiffres), stopwords (qui contiennent « not »).

## 3. Réseaux de neurones et RNN (L03)

**ANN**
- Couches entrée → cachées → sortie ; rétropropagation.
- Activations :
  - sigmoïde (0 à 1) ;
  - tanh (−1 à 1) ;
  - ReLU = max(0, z) ;
  - fonction seuil.
- Usage habituel : **ReLU dans les couches cachées, sigmoïde en sortie** pour du binaire (L03 p.27).
- Code Keras : `Dense(6, relu, input_dim=11)` … `Dense(1, sigmoid)`, `batch_size=10`, `epochs=100`.

**RNN** : boucle de rétroaction, état caché hₜ.
- Architectures :
  - one-to-many : génération ;
  - **many-to-one** : sentiment, thème d'un article ;
  - many-to-many : traduction, POS par token.
- En **déroulant** le réseau, **les poids et les biais sont partagés**, et le nombre de paramètres n'augmente jamais (L03 p.111-113).
- **Gradient explosif / évanescent** : par exemple 2⁴ = 16 (explosion) et 0,5⁴ = 1/16 (évanescence).
  - Contre l'explosion : clipping (limite maximale).
  - Contre l'évanescence : initialisation, Echo State Networks, **LSTM** (L03 p.133).
- **Elman** renvoie l'**état caché** précédent (unités de contexte) ; **Jordan** renvoie la **sortie** (L03 p.137-139).
- Exercice type : h(t) = ReLU(2x(t) + 0,5·h(t−1)) avec h(0) = 0 et x = 1, 0, 1. On obtient h = 2, puis 1, puis 2,5.

**LSTM** : état de cellule cₜ et état caché hₜ ; portes sigmoïdes.
- **Oubli** f : ce qu'on garde de cₜ₋₁.
- **Entrée** i : ce qu'on ajoute du candidat g (tanh).
- **Sortie** o : ce qu'on expose dans hₜ.
- Formule : **cₜ = f·cₜ₋₁ + i·g**. Exemple : 0,5·0,8 + 0,5·0,4 = 0,4 + 0,2 = 0,6.

**Keras séquences**
- `pad_sequences(maxlen=4, padding='post', truncating='pre')` : [1,2] → [1,2,0,0] et [3,4,5,6,7] → [4,5,6,7].
- `Embedding(10000, 128)` sur une entrée (32, 200) donne une sortie **(32, 200, 128)**.
- `LSTM(64, return_sequences=True)` donne (batch, 200, 64) ; `LSTM(32)` donne (batch, 32).
- Choix de la perte :
  - binaire : `Dense(1, sigmoid)` + `binary_crossentropy` ;
  - K classes : `Dense(K, softmax)` + `sparse_categorical_crossentropy` (labels entiers) ou `categorical_crossentropy` (one-hot).

## 4. Évaluation et SVM (L04)

**Évaluation**
- Splits : train / **validation** (hyperparamètres) / test (une seule fois, à la fin). Échantillonnage **stratifié** pour garder la répartition des classes.
- Métriques à partir de la matrice de confusion :
  - Précision = TP/(TP+FP) ;
  - Rappel = TP/(TP+FN) ;
  - Accuracy = (TP+TN)/N ;
  - **F1 = 2PR/(P+R)** (moyenne harmonique).
- Exemple cancer : P = 100 %, R = 33 %, donc F1 ≈ 50 % (L04 p.16).
- Exemple fake news : TP = 30, FP = 10, FN = 20, TN = 40. On trouve P = 75 %, R = 60 %, Acc = 70 %.
- Autres outils : ROC, k-fold, GridSearchCV (sur le train, vectoriseur dans le Pipeline).
- 98 % en train contre 67 % en validation : **surapprentissage**, donc régulariser et vérifier les distributions.

**SVM**
- Hyperplan qui **maximise la marge** ; les **vecteurs de support** fixent la frontière (L04 p.26).
- f(x) = wᵀx + b : f = 0 sur la frontière, f > 0 du côté positif, f = ±1 sur les marges.
  - Exemple : f(x) = 2x₁ − x₂ − 1 donne f(1,1) = 0 (sur la frontière).
- **Marge souple** : C grand signifie que les violations sont fortement pénalisées.
- Noyaux :
  - linéaire ;
  - polynomial ;
  - **RBF** (« quand aucune connaissance préalable », L04 p.43) : K = exp(−γ‖x−l‖²) avec γ = 1/(2σ²) ;
  - sigmoïde.
- Effet de **γ ↑** : σ ↓, influence plus locale, risque de surapprentissage.
- ✅ Avantages : économe en mémoire, efficace en haute dimension. ❌ Inconvénients : lent sur de gros volumes, pas de probabilités directes (L04 p.48-49).
- **Pourquoi c'est bon pour le texte** : vecteurs creux de haute dimension (L04 p.52). TP : catégories BBC news, avec titre + contenu en entrée et la catégorie en cible (jamais dans X).

## 5. Analyse sémantique et Transformers (L05)

**Méthodes d'analyse sémantique**
- Classiques : BoW, TF-IDF, **LSA** (SVD), **LDA**.
- Linguistiques : **WordNet** (synsets), règles syntaxiques, **ontologies** (concepts + relations typées).
- Neuronales : Word2Vec, GloVe, fastText (un vecteur par mot), puis Doc2Vec, puis BERT / SBERT (contextuels).

**Similarité cosinus** : la direction compte plus que la norme. Exemple avec q = (1,0) : a = (3,0) donne 1, b = (0,2) donne 0, c = (−2,0) donne −1.

**Transformer** (2017, Vaswani et al. ; l'attention vient de Bahdanau, 2014)
- Familles :
  - **encodeur seul** : BERT (compréhension) ;
  - **décodeur seul** : GPT, LLaMA (génération) ;
  - **encodeur–décodeur** : T5 (entrée → sortie).
- Composants : encodage positionnel (ordre), multi-head attention, connexions résiduelles (gradient), LayerNorm, FFN.
- **Attention** = softmax(QKᵀ/√dₖ)·V. Q et K donnent la compatibilité, V l'information transmise, et dₖ est la dimension des clés.
  - Exemple : poids (0,5 ; 0,25 ; 0,25) sur v₁ = (2,0), v₂ = (0,2), v₃ = (2,2). On obtient (1,5 ; 1).
- **Multi-têtes** : 8 têtes × 64 = 512 features par token, donc une forme (10, 512) pour 10 tokens.
- ⚠️ Un fort poids d'attention ne **prouve** pas une interprétation linguistique (L05 p.36).

**BERT et SBERT**
- BERT : pré-entraînement **MLM** (mots masqués) + **NSP**. Ses embeddings ne sont pas optimisés pour le cosinus (L05 p.45).
- **SBERT** : embeddings de phrases (pooling) pour la recherche sémantique, le clustering et la recommandation.
- `all-MiniLM-L6-v2` produit des vecteurs de **384 dimensions**. Pour 12 textes, `encode` donne (12, 384) et `cos_sim(E,E)` une matrice 12×12.
- ⚠️ « Access is authorized » et « … not authorized » ont un cosinus d'environ 0,88 : le cosinus n'est **pas** une probabilité d'implication.
- Multilingue (anglais + français) : `paraphrase-multilingual-MiniLM-L12-v2`. On ne compare jamais des vecteurs issus de deux modèles différents.

**Fine-tuning vs prompting**
- Fine-tuning : les poids sont modifiés.
- Zero-shot / few-shot : exemples dans le contexte, **poids inchangés**.

**Limites** : coût, **biais**, **hallucinations**, interprétabilité, fenêtre de contexte finie.

## 6. Agents, RAG et multi-LLM (L06)

**Limites des LLM** : fenêtre de contexte, hallucinations, sensibilité au prompt. Ils privilégient la fluidité à l'exactitude (L06 p.4-7).

**Agent** : percevoir → raisonner (LLM) → agir (outils) → observer → répéter (L06 p.17).

| Agent | Principe | ✅ Forces | ❌ Limites |
|---|---|---|---|
| **ReAct** | réflexion → action → observation, en boucle | flexible, adaptatif | lent, boucles inutiles |
| **Plan-Execute** | plan complet, puis exécution sans replanification | structuré, peu d'actions redondantes | peu flexible, dépend du plan initial |
| **Multi-outils** | choisit quel outil utiliser et quand | polyvalent | mauvais choix d'outil possible, intégration complexe |
| **Auto-correctif** | génère, évalue, corrige | plus précis, moins d'hallucinations | coût élevé, plus lent |

**RAG** (8 composants + 1 optionnel, L06 p.29-37) :
1. Source de connaissances.
2. Chunking.
3. Modèle d'embedding.
4. Base vectorielle (Qdrant, FAISS).
5. Encodeur de requête.
6. Retriever.
7. Augmentation du prompt (requête + chunks).
8. LLM générateur.
9. *Updater* (optionnel) : nouveaux documents → extraction → chunking → embeddings → mise à jour de l'index.

> ➡️ Ajouter un document = l'indexer avec le **même** modèle d'embedding. On ne réentraîne **pas** le LLM.

**Évaluer un RAG**
- **Par composant** (Retrieval_Score), puis **de bout en bout** (Quality_Score) ; l'évaluation humaine reste la plus fiable (L06 p.38-41).
- Top-k plus grand : meilleure couverture, mais plus de bruit et de coût, et le risque de dépasser la fenêtre de contexte.
- Évaluation de la génération :
  - BLEU / ROUGE = recouvrement lexical (pénalisent la paraphrase) ;
  - BERTScore = similarité sémantique, ce qui ne garantit **pas** les faits ;
  - validation par un expert ou vérification de l'ancrage dans les sources.

**LangChain vs LangGraph**
- LangChain : modèles, outils, **chaînes** (séquentielles), agents (dynamiques), mémoire.
- **LangGraph** : graphes avec états, boucles et coordination multi-agents (L06 p.45-47).

**Multi-LLM vs multi-agents vs multimodal** : trois concepts différents (L06 p.57).
- **Routage** par tâche, par complexité (tâche simple → petit modèle), par domaine ou par performance.
- Pipeline de routage : intention → features → décision, avec fallback et contraintes de coût et de latence.

**Système agentique** : il agit de manière autonome pour atteindre un objectif. Tous les systèmes multi-agents sont agentiques, l'inverse est faux.
- Rôles : **Planner / Executor / Reviewer**.
- Frameworks :
  - CrewAI : rôles ;
  - AutoGen : conversation ;
  - LangGraph : graphes ;
  - LlamaIndex : RAG ;
  - OpenAI Agents SDK.

## 7. Projet : recommandation de compétences

- Questionnaire : Likert, questions ouvertes, questions guidées, QCM. Encodage SBERT, puis similarité avec les blocs de compétences de référence.
- **Score de couverture** = ΣWᵢSᵢ / ΣWᵢ. Exemple : (0,85 + 0,78 + 0,40)/3 = **0,68**.
- Seuils : **≥ 0,7** Data Scientist ; **0,5–0,7** ML Engineer ; **< 0,5** Entry-level Analyst (Projet p.5).
- Pour chaque bloc : maximum de similarité par entrée de l'utilisateur, puis moyenne.
