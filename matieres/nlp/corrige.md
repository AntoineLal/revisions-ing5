# NLP : corrigé commenté

> Chaque réponse est justifiée par une ou plusieurs **citations du support de cours** (fichier et page ou slide) pour que vous puissiez vérifier vous-même. « Hors support » signale une connaissance générale qui ne figure pas dans les supports : à vérifier avec plus de prudence.


## DS initiaux 2026


### Fondamentaux & text mining


#### NLP-DS01 : réponse **A, B**

A CSV contains article IDs, categories and free-text reviews. Which statements are correct? (2 answers)

- ✅ **A.** The CSV has a structured container. (Vrai : lignes + colonnes = structure fixe.)
- ✅ **B.** The reviews can still be unstructured text. (Vrai : la colonne de texte libre reste du texte non structuré.)
- ❌ **C.** Every review has a fixed semantic structure. (Faux : le texte libre n'a pas de schéma sémantique fixe.)
- ❌ **D.** The category must be extracted with tokenization. (Faux : la catégorie est déjà une colonne, rien à extraire.)

**Explication.** Un CSV = conteneur structuré (lignes/colonnes) qui peut contenir du texte libre non structuré : « données structurées avec du contenu non structuré ».

**Sources :**
- « Ce sont des données structurées avec du contenu non structuré » : *NLP — Leçon 01 : Intro au NLP (PDF), p. 10*


#### NLP-DS02 : réponse **D**

Which tasks primarily involve natural language understanding rather than generation? (1 answer)

- ❌ **A.** Generating a translated paragraph. (Faux : produire une traduction = génération.)
- ❌ **B.** Generating a reply to a customer email. (Faux : rédiger une réponse = génération.)
- ❌ **C.** Writing a new product description. (Faux : écrire une description = génération.)
- ✅ **D.** Assigning sentiment labels to reviews. (Vrai : on interprète un texte et on lui attribue une étiquette.)

**Explication.** NLU = comprendre/interpréter un texte existant (classification, sentiment, extraction). NLG = produire du texte nouveau (traduction générée, réponse, description).

**Sources :**
- « C’est un algorithme probabiliste simple, couramment utilisé pour les tâches de classification de texte telles que l’analyse de sentiments » : *NLP — Leçon 02 : Processus du NLP (PDF), p. 16*


#### NLP-DS03 : réponse **B, C**

In Voyant Tools, a term appears prominently in Cirrus and peaks in Trends. What can be concluded? (2 answers)

- ❌ **A.** Its meaning has been disambiguated automatically. (Faux : Voyant compte, il ne désambiguïse pas le sens.)
- ✅ **B.** Its relative frequency can vary across documents or segments. (Vrai : Trends montre justement la variation de fréquence relative.)
- ✅ **C.** It occurs frequently under the current settings. (Vrai : grand dans Cirrus = fréquent avec les paramètres actuels.)
- ❌ **D.** It is necessarily the main topic of the corpus. (Faux : fréquent ≠ thème principal (« necessarily » est trop fort).)

**Explication.** Cirrus = nuage de mots (fréquence), Trends = fréquence relative par document/segment. Ce sont des mesures statistiques : elles ne disent rien du sens ni du thème principal (et dépendent des réglages, ex. liste de stopwords).

**Sources :**
- « Voyant is une plateforme web intégrant des méthodes de text mining et de visualisation basées sur le NLP. » : *NLP — Leçon 01 : Intro au NLP (PDF), p. 14*
- « TF-IDF does NOT understand or calculate the meaning of words. » : *NLP — Leçon 02 : Processus du NLP (PDF), p. 14*


### Prétraitement & vectorisation


#### NLP-DS04 : réponse **B, C**

Which statements about tokenization and normalization are correct? (2 answers)

- ❌ **A.** Subword tokenization requires every token to be a complete word. (Faux : la tokenisation en sous-mots découpe justement les mots (« un », « happi », « ness »).)
- ✅ **B.** Expanding contractions can preserve explicit negation. (Vrai : l'expansion des contractions fait apparaître « not ».)
- ✅ **C.** Lemmatization can map inflected forms to a dictionary form. (Vrai : running/ran → run.)
- ❌ **D.** POS tagging assigns a sentiment score to every token. (Faux : le POS tagging donne la catégorie grammaticale, pas un sentiment.)

**Explication.** « don't » → « do not » rend la négation explicite ; la lemmatisation ramène à la forme du dictionnaire.

**Sources :**
- « Expansion des contractions → ex. “don’t” → “do not” » : *NLP — Leçon 02 : Processus du NLP (PDF), p. 11*
- « Tokens: [“un”, “happi”, “ness”] » : *NLP — Leçon 02 : Processus du NLP (PDF), p. 9*
- « l’étiquetage POS associe à chaque mot son rôle (nom, verbe, adjectif, etc.) » : *NLP — Leçon 02 : Processus du NLP (PDF), p. 10*


#### NLP-DS05 : réponse **A, D**

Which preprocessing choices may remove useful information from sentiment or technical texts? (2 answers)

- ✅ **A.** Removing 'not' as a stopword. (Vrai : la négation est cruciale en analyse de sentiments.)
- ❌ **B.** Removing all punctuation always improves sentiment classification. (Faux : « always » — la ponctuation (« ! ») peut porter du sentiment.)
- ❌ **C.** Removing redundant HTML markup that contains no information. (Faux : retirer du balisage sans information ne perd rien d'utile.)
- ✅ **D.** Removing all digits from product model names. (Vrai : les chiffres font partie de l'identifiant technique.)

**Explication.** Supprimer « not » inverse le sentiment ; supprimer les chiffres détruit des noms de modèles (iPhone 15 → iPhone). Le HTML redondant, lui, ne porte pas d'information.

**Sources :**
- « Supprimer les mots vides (stop words comme “le”, “et”, “un”) qui sont peu susceptibles d’être informatifs » : *NLP — Leçon 02 : Processus du NLP (PDF), p. 7*


#### NLP-DS06 : réponse **A, B**

Which statements about word representations are correct? (2 answers)

- ✅ **A.** fastText uses character subword information. (Vrai.)
- ✅ **B.** GloVe uses global co-occurrence statistics. (Vrai.)
- ❌ **C.** TF-IDF directly learns synonym relationships. (Faux : TF-IDF ne capte aucun sens ni synonymie.)
- ❌ **D.** Word2Vec provides a distinct contextual vector for every occurrence of a word. (Faux : c'est BERT/SBERT qui sont contextuels ; Word2Vec = vecteur statique.)

**Explication.** fastText = n-grammes de caractères ; GloVe = statistiques globales de co-occurrence. Word2Vec donne UN vecteur fixe par mot (pas contextuel) ; TF-IDF est purement statistique.

**Sources :**
- « Extension de Word2Vec qui prend en compte les sous-mots (n-grams de caractères). » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 10*
- « Capture les statistiques globales de co-occurrence des mots dans un corpus » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 10*
- « Limite : un mot a toujours le même vecteur, quel que soit le contexte » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 10*


#### NLP-DS21 : réponse **B, C**

Consider CountVectorizer with unigram features and vocabulary [dog, bites, man]. What holds for 'dog bites man' and 'man bites dog'? (2 answers)

- ❌ **A.** Their unigram cosine similarity is 0. (Faux : cosinus = 1 (vecteurs identiques).)
- ✅ **B.** Their grammatical roles differ despite identical vectors. (Vrai.)
- ✅ **C.** Both produce [1, 1, 1]. (Vrai.)
- ❌ **D.** Adding bigrams cannot preserve any local order. (Faux : les bigrammes capturent l'ordre local.)

**Explication.** Le sac de mots ignore l'ordre : mêmes comptes → vecteurs identiques → cosinus = 1, alors que le sens diffère. Les bigrammes (« dog bites » vs « man bites ») réintroduisent un ordre local.

**Sources :**
- « Représente le texte par le nombre d’occurrences des mots – ignore l’ordre et le contexte. » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 5*


#### NLP-DS22 : réponse **B, C, D**

Using TF = count / document length and IDF = ln(N/df), a corpus has 8 documents. Terms x and y each occur twice in a 10-token document; df(x)=2 and df(y)=8. Which statements are correct? (3 answers)

- ❌ **A.** Both terms have the same TF-IDF weight. (Faux : y est présent partout → poids nul.)
- ✅ **B.** IDF(y) = 0. (Vrai.)
- ✅ **C.** TF(x) = 0.2. (Vrai.)
- ✅ **D.** TF-IDF(x) = 0.2 × ln(4). (Vrai.)

**Explication.** TF(x)=TF(y)=2/10=0,2. IDF(x)=ln(8/2)=ln 4 ; IDF(y)=ln(8/8)=0. Donc TF-IDF(x)=0,2·ln4 ≈ 0,277 et TF-IDF(y)=0.

**Sources :**
- « Common words across many documents (like “the”, “and”, “is”) get lower IDF, reducing their overall weight. » : *NLP — Leçon 02 : Processus du NLP (PDF), p. 14*


### Analyse sémantique & SBERT


#### NLP-DS07 : réponse **B, D**

Which statements describe linguistic approaches to semantic analysis? (2 answers)

- ❌ **A.** Syntactic rules require training a Transformer. (Faux : les règles syntaxiques reposent sur la grammaire, pas sur l'apprentissage.)
- ✅ **B.** Ontologies explicitly represent typed domain relationships. (Vrai : relations nommées et porteuses de sens métier.)
- ❌ **C.** POS tags are sentence-level dense embeddings. (Faux : un POS tag est une étiquette par mot, pas un embedding dense.)
- ✅ **D.** WordNet organizes words into synsets. (Vrai.)

**Explication.** Méthodes linguistiques (sans DL) : WordNet (synsets), règles syntaxiques, ontologies (concepts + relations typées).

**Sources :**
- « Les mots y sont organisés en ensembles de synonymes appelés synsets » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 6*
- « C’est une approche basée sur la grammaire plutôt que sur l’apprentissage automatique. » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 6*
- « Une ontologie est une représentation structurée des connaissances d’un domaine sous forme de concepts et de relations entre eux. » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 7*


#### NLP-DS17 : réponse **A, C**

Which applications can use SBERT embeddings as their input representation? (2 answers)

- ✅ **A.** Semantic clustering. (Vrai.)
- ❌ **B.** Autoregressive text generation directly from SBERT without a generator. (Faux : SBERT est un encodeur.)
- ✅ **C.** Similarity-based recommendation. (Vrai.)
- ❌ **D.** SBERT assigns supervised class labels without any classifier. (Faux : il faut un classifieur par-dessus.)

**Explication.** SBERT produit des vecteurs de phrases : recherche sémantique, clustering, recommandation par similarité. Il ne génère pas de texte et ne classe pas seul.

**Sources :**
- « Clustering sémantique » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 46*
- « Systèmes de recommandation » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 46*


#### NLP-DS40 : réponse **C**

For q=(1,0), a=(3,0), b=(0,2), c=(−2,0), which cosine similarities are correct? (1 answer)

- ❌ **A.** cos(q,a)=1, cos(q,b)=1, cos(q,c)=0. (Faux.)
- ❌ **B.** cos(q,a)=3, cos(q,b)=0, cos(q,c)=−2. (Faux : ce sont des produits scalaires, pas des cosinus.)
- ✅ **C.** cos(q,a)=1, cos(q,b)=0, cos(q,c)=−1. (Vrai.)
- ❌ **D.** cos(q,a)=−1, cos(q,b)=0, cos(q,c)=1. (Faux.)

**Explication.** Le cosinus ne dépend que de la direction : a même direction (1), b orthogonal (0), c opposé (−1). Il est toujours dans [−1, 1].

**Sources :**
- « la direction (le sens) importe davantage que la magnitude (le nombre de mots). » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 15*


#### NLP-DS41 : réponse **A, B, C**

Consider model = SentenceTransformer('all-MiniLM-L6-v2'). Which descriptions are correct? (3 answers)

- ✅ **A.** It can encode texts for similarity search without task-specific retraining. (Vrai.)
- ✅ **B.** Its sentence embeddings have 384 dimensions. (Vrai.)
- ✅ **C.** It loads a pretrained lightweight Transformer-based sentence embedding model. (Vrai.)
- ❌ **D.** It initializes a complete RAG architecture with an LLM generator. (Faux.)

**Explication.** all-MiniLM-L6-v2 : modèle SBERT léger, pré-entraîné, vecteurs de 384 dimensions. Ce n'est qu'un encodeur.

**Sources :**
- « It encodes sentences and short paragraphs into embedding of 384-dimensions. » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 48*


#### NLP-DS42 : réponse **B, C**

Consider E = model.encode(texts, convert_to_tensor=True) for 12 short texts using all-MiniLM-L6-v2. Which statements are correct? (2 answers)

- ❌ **A.** The call automatically trains a classifier on the 12 texts. (Faux.)
- ✅ **B.** The argument requests a tensor output. (Vrai.)
- ✅ **C.** E has shape (12, 384). (Vrai.)
- ❌ **D.** util.cos_sim(E, E) returns only 12 scalar scores. (Faux : matrice 12×12.)

**Explication.** encode() = inférence seule. 12 textes × 384 dims. cos_sim(E,E) = matrice 12×12 (144 scores).

**Sources :**
- « embeddings = model.encode(sentences, convert_to_tensor=True) » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 48*


#### NLP-DS43 : réponse **A, D**

A semantic search system assigns cosine 0.88 to 'Access is authorized' and 'Access is not authorized'. Which conclusions are valid? (2 answers)

- ✅ **A.** Negation-sensitive rules or a contradiction check may improve decisions. (Vrai.)
- ❌ **B.** Cosine similarity is a calibrated probability of entailment. (Faux.)
- ❌ **C.** High similarity proves logical equivalence. (Faux.)
- ✅ **D.** Shared context can produce high similarity despite contradiction. (Vrai.)

**Explication.** Les embeddings capturent la proximité thématique : deux phrases contradictoires mais lexicalement proches restent proches. Le cosinus n'est ni une probabilité ni une preuve d'équivalence.

**Sources :**
- « Elle indique à quel point deux textes sont proches en termes de sens, indépendamment de leur longueur. » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 15*


### RNN & LSTM


#### NLP-DS08 : réponse **B, C**

Which tasks are compatible with a many-to-one recurrent architecture? (2 answers)

- ❌ **A.** Generating a variable-length translation as the output sequence. (Faux : séquence → séquence = many-to-many.)
- ✅ **B.** Assigning a topic to a news article. (Vrai.)
- ✅ **C.** Predicting one sentiment label for an entire review. (Vrai (exemple du cours).)
- ❌ **D.** Assigning a POS tag to each input token. (Faux : une sortie par token = many-to-many.)

**Explication.** Many-to-one : une séquence en entrée → une seule sortie (classification de document, sentiment).

**Sources :**
- « Plusieurs Inputs – Un Output Exemple : Analyse de sentiments » : *NLP — Leçon 03 : Réseaux de neurones récurrents (PDF), p. 59*


#### NLP-DS09 : réponse **B, C**

When a standard RNN is unrolled over additional time steps, which statements hold? (2 answers)

- ❌ **A.** Longer sequences eliminate vanishing gradients. (Faux : c'est l'inverse, plus long = plus de risque de vanishing.)
- ✅ **B.** The recurrent parameters are shared across time. (Vrai.)
- ✅ **C.** The hidden state can change at each step. (Vrai.)
- ❌ **D.** The number of trainable recurrent weights increases with every step. (Faux : le nombre de paramètres n'augmente jamais.)

**Explication.** Dérouler un RNN = copier le même réseau à chaque pas : mêmes poids/biais partagés, l'état caché évolue. Plus on déroule, plus le gradient risque de disparaître/exploser.

**Sources :**
- « les poids et les biais sont partagés entre toutes les entrées. » : *NLP — Leçon 03 : Réseaux de neurones récurrents (PDF), p. 111*
- « nous n’augmentons jamais le nombre de poids et de biais à entraîner. » : *NLP — Leçon 03 : Réseaux de neurones récurrents (PDF), p. 113*


#### NLP-DS10 : réponse **A**

Which statement correctly distinguishes Elman and Jordan networks? (1 answer)

- ✅ **A.** Elman feeds back the previous hidden state; Jordan feeds back output information. (Vrai.)
- ❌ **B.** Both are encoder-only Transformers. (Faux : ce sont des RNN simples.)
- ❌ **C.** Neither uses a recurrent memory mechanism. (Faux : tous deux ont une mémoire.)
- ❌ **D.** Elman feeds back output information; Jordan feeds back only the hidden state. (Faux : c'est inversé.)

**Explication.** Elman : unités de contexte = copie de l'état caché h(t-1). Jordan : unité de mémoire alimentée par la sortie ŷ.

**Sources :**
- « utilise la sortie précédente comme entrée pour le calcul courant. » : *NLP — Leçon 03 : Réseaux de neurones récurrents (PDF), p. 137*
- « recevant comme entrée l’état caché précédent. » : *NLP — Leçon 03 : Réseaux de neurones récurrents (PDF), p. 138*


#### NLP-DS11 : réponse **A, C**

Which statements about LSTM gates are correct? (2 answers)

- ✅ **A.** The forget gate controls retained cell-state information. (Vrai.)
- ❌ **B.** The output gate directly sets the next input token. (Faux : la porte de sortie filtre h(t), elle ne choisit pas l'entrée suivante.)
- ✅ **C.** The input gate controls addition of candidate information. (Vrai.)
- ❌ **D.** The gates are implemented as TF-IDF weights. (Faux : ce sont des couches sigmoïdes apprises.)

**Explication.** Portes = sigmoïdes (0 à 1) : oubli (ce qu'on garde de c(t-1)), entrée (ce qu'on ajoute du candidat tanh), sortie (ce qu'on expose dans h(t)).

**Sources :**
- « il est décidé si la valve d’oubli doit être ouverte, fermée, ou partiellement ouverte. » : *NLP — Leçon 03 : Réseaux de neurones récurrents (PDF), p. 148*
- « où il est décidé si cette valeur sera effectivement transmise à la mémoire et dans quelle mesure. » : *NLP — Leçon 03 : Réseaux de neurones récurrents (PDF), p. 148*


#### NLP-DS32 : réponse **A, B, C**

For a scalar RNN h(t)=ReLU(2x(t)+0.5h(t−1)), with h(0)=0 and inputs x(1)=1, x(2)=0, x(3)=1, which results are correct? (3 answers)

- ✅ **A.** h(3)=2.5. (Vrai.)
- ✅ **B.** h(1)=2. (Vrai.)
- ✅ **C.** h(2)=1. (Vrai.)
- ❌ **D.** h(2)=0. (Faux : la mémoire h(1)=2 donne h(2)=1.)

**Explication.** h(1)=ReLU(2·1+0)=2 ; h(2)=ReLU(0+0,5·2)=1 ; h(3)=ReLU(2+0,5·1)=2,5.

**Sources :**
- « Elle transforme les valeurs d'entrée de manière linéaire si elles sont positives, et les réduit à zéro si elles sont négatives. » : *NLP — Leçon 03 : Réseaux de neurones récurrents (PDF), p. 25*


#### NLP-DS33 : réponse **B, C**

In a simplified recurrent gradient chain, each local derivative equals 0.5 across four transitions. Which statements hold? (2 answers)

- ❌ **A.** Replacing each derivative by 2 gives a product of 8. (Faux : 2⁴ = 16.)
- ✅ **B.** Increasing the number of such transitions attenuates the gradient. (Vrai.)
- ✅ **C.** The product of the four derivatives equals 1/16. (Vrai.)
- ❌ **D.** Gradient clipping alone guarantees recovery of vanished gradients. (Faux : clipping = solution à l'explosion.)

**Explication.** 0,5⁴ = 1/16 ; plus de transitions → produit encore plus petit (vanishing). 2⁴ = 16 (pas 8). Le clipping limite les gradients qui EXPLOSENT, il ne répare pas ceux qui disparaissent.

**Sources :**
- « lorsqu’on multiplie un nombre par une petite valeur, la valeur décroît très vite. » : *NLP — Leçon 03 : Réseaux de neurones récurrents (PDF), p. 130*
- « imposer une limite maximale au gradient. » : *NLP — Leçon 03 : Réseaux de neurones récurrents (PDF), p. 133*


#### NLP-DS34 : réponse **A, C, D**

For one scalar component of an LSTM cell, c(t)=f·c(t−1)+i·g. Suppose c(t−1)=0.8, f=0.5, i=0.5, g=0.4. Which statements are correct? (3 answers)

- ✅ **A.** The new contribution is 0.2. (Vrai.)
- ❌ **B.** The output gate must equal 0.6. (Faux : aucune information sur o(t).)
- ✅ **C.** The updated cell state is 0.6. (Vrai.)
- ✅ **D.** The retained old memory is 0.4. (Vrai.)

**Explication.** Mémoire conservée f·c = 0,5·0,8 = 0,4 ; contribution nouvelle i·g = 0,5·0,4 = 0,2 ; c(t) = 0,6. La porte de sortie n'intervient pas dans c(t).

**Sources :**
- « Si la valve est ouverte, la mémoire circule librement de ct-1 à ct. » : *NLP — Leçon 03 : Réseaux de neurones récurrents (PDF), p. 145*


### SVM


#### NLP-DS12 : réponse **B, C**

For an SVM trained on labeled text vectors, which statements are correct? (2 answers)

- ❌ **A.** A linear kernel requires the original documents to be linearly ordered by length. (Faux : « linéaire » concerne la frontière dans l'espace des features, pas la longueur des documents.)
- ✅ **B.** Support vectors influence the decision boundary. (Vrai.)
- ✅ **C.** A soft-margin SVM can tolerate margin violations. (Vrai (C règle la pénalité des violations).)
- ❌ **D.** The classifier must use dense embeddings rather than sparse features. (Faux : le SVM marche très bien sur des vecteurs épars (BoW, TF-IDF).)

**Explication.** Les vecteurs de support fixent la position de l'hyperplan. La marge souple (paramètre C) autorise des erreurs/violations.

**Sources :**
- « Les vecteurs de support sont les points de données les plus proches de l’hyperplan dans chacune des classes et qui influencent la position ainsi que l’orientation de cet hyperplan. » : *NLP — Leçon 04 : SVM pour le NLP (PDF), p. 26*


#### NLP-DS13 : réponse **C, D**

Which properties explain why linear SVMs are useful for text classification? (2 answers)

- ❌ **A.** They inherently resolve word-sense ambiguity. (Faux.)
- ❌ **B.** They automatically generate natural-language explanations. (Faux : un SVM ne génère pas de texte.)
- ✅ **C.** They can operate on high-dimensional sparse vectors. (Vrai.)
- ✅ **D.** They learn a discriminative decision boundary. (Vrai.)

**Explication.** Le texte vectorisé (BoW/TF-IDF) est de très grande dimension et épars : cas idéal pour un SVM, qui apprend une frontière discriminante (hyperplan).

**Sources :**
- « ils sont conçus pour gérer efficacement les données à haute dimension et éparses. » : *NLP — Leçon 04 : SVM pour le NLP (PDF), p. 52*


#### NLP-DS35 : réponse **A**

For a linear SVM with f(x)=2x₁−x₂−1, classify by the sign of f(x). Which statement holds? (1 answer)

- ✅ **A.** The point (1,1) lies on the decision boundary. (Vrai.)
- ❌ **B.** The point (2,1) is classified negative. (Faux : f=2 → positif.)
- ❌ **C.** The point (0,1) is classified positive. (Faux : f=−2 → négatif.)
- ❌ **D.** The decision boundary is f(x)=1. (Faux : f(x)=±1 sont les hyperplans des vecteurs de support.)

**Explication.** f(1,1)=2−1−1=0 → frontière. f(2,1)=2>0 → positif. f(0,1)=−2<0 → négatif. Frontière : f(x)=0 (±1 = marges).

**Sources :**
- « f(x)=0, nous sommes sur la frontière de décision » : *NLP — Leçon 04 : SVM pour le NLP (PDF), p. 32*


#### NLP-DS36 : réponse **A, B, D**

Consider SVC(kernel='rbf', C=10, gamma=0.5). Which statements are correct? (3 answers)

- ✅ **A.** C controls the penalty for margin violations. (Vrai.)
- ✅ **B.** The RBF kernel permits nonlinear boundaries in the original feature space. (Vrai.)
- ❌ **C.** Increasing gamma increases the Gaussian width sigma. (Faux : γ ↑ ⇒ σ ↓.)
- ✅ **D.** gamma controls the spatial influence of training points. (Vrai.)

**Explication.** RBF : K(x,x')=exp(−γ‖x−x'‖²), γ = 1/(2σ²). γ ↑ ⇒ σ ↓ (cloche plus étroite, influence plus locale). C ↑ = violations plus pénalisées (marge plus dure).

**Sources :**
- « La circonférence augmente lorsque σ augmente et diminue lorsque σ diminue. » : *NLP — Leçon 04 : SVM pour le NLP (PDF), p. 46*


#### NLP-DS37 : réponse **A, C, D**

Two RBF kernels use gamma=0.01 and gamma=10. For the same distinct pair of vectors, which statements are correct? (3 answers)

- ✅ **A.** Very large gamma can increase overfitting risk. (Vrai.)
- ❌ **B.** The larger gamma necessarily improves test accuracy. (Faux : « necessarily ».)
- ✅ **C.** The kernel with gamma=10 has a narrower influence region. (Vrai.)
- ✅ **D.** The kernel with gamma=10 assigns lower similarity. (Vrai.)

**Explication.** exp(−10·d²) < exp(−0,01·d²) pour d>0 : similarité plus faible, influence plus locale, frontière plus « collante » → surapprentissage.

**Sources :**
- « Lorsque le point est proche du point de repère, le noyau converge vers la valeur 1 » : *NLP — Leçon 04 : SVM pour le NLP (PDF), p. 45*


### Transformers


#### NLP-DS14 : réponse **A, C, D**

Which model–architecture associations are correct? (3 answers)

- ✅ **A.** T5 — encoder–decoder. (Vrai.)
- ❌ **B.** SBERT — recurrent decoder-only model. (Faux : SBERT est un encodeur Transformer, ni récurrent ni décodeur.)
- ✅ **C.** GPT — decoder-only. (Vrai.)
- ✅ **D.** BERT — encoder-only. (Vrai.)

**Explication.** BERT = encoder-only (compréhension), GPT = decoder-only (génération), T5 = encoder-decoder (texte→texte). SBERT = BERT (encodeur) affiné pour les embeddings de phrases.

**Sources :**
- « Adapté aux tâches d’entrée/sortie, telles que la traduction » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 25*
- « SBERT adapte les encodeurs basés sur les Transformers pour produire des embeddings de phrases » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 46*


#### NLP-DS15 : réponse **A, B, D**

Which statements about Transformer components are correct? (3 answers)

- ✅ **A.** Residual connections can facilitate gradient flow. (Vrai.)
- ✅ **B.** Multi-head attention uses multiple learned attention projections. (Vrai : chaque tête a ses propres projections Q, K, V.)
- ❌ **C.** Layer normalization is a document retrieval algorithm. (Faux : la LayerNorm stabilise l'entraînement.)
- ✅ **D.** Positional information helps represent sequence order. (Vrai : l'attention seule n'encode pas l'ordre.)

**Explication.** Couche Transformer : encodage positionnel, multi-head attention, connexions résiduelles, layer norm, FFN.

**Sources :**
- « Aident à préserver les informations et à améliorer la propagation des gradients pendant l’entraînement. » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 30*
- « Permettent au modèle de prendre en compte l’ordre des tokens » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 30*


#### NLP-DS16 : réponse **A**

Which statements about standard BERT pretraining are correct? (1 answer)

- ✅ **A.** Masked language modeling uses surrounding context to predict masked tokens. (Vrai.)
- ❌ **B.** BERT directly produces sentence embeddings optimized for cosine similarity without any adaptation. (Faux : c'est la raison d'être de SBERT.)
- ❌ **C.** The original BERT was pretrained only on labeled sentiment data. (Faux : corpus non étiquetés (BooksCorpus, Wikipedia).)
- ❌ **D.** BERT is trained exclusively to predict the next token autoregressively. (Faux : ça c'est GPT.)

**Explication.** BERT : pré-entraînement non supervisé, bidirectionnel, par MLM (+ NSP). Pour la similarité cosinus il faut SBERT.

**Sources :**
- « Masquer des mots et les prédire » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 45*
- « Les embeddings de BERT standard ne sont pas nécessairement optimisés pour la similarité sémantique basée sur le cosinus. » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 45*


#### NLP-DS45 : réponse **A, B**

In scaled dot-product attention, A = softmax(QKᵀ/√d_k) and output = AV. Which statements are correct? (2 answers)

- ✅ **A.** Queries and keys determine compatibility scores. (Vrai.)
- ✅ **B.** Values supply information aggregated in the output. (Vrai.)
- ❌ **C.** The scaling factor equals the number of documents. (Faux : √d_k = racine de la dimension des Keys.)
- ❌ **D.** Softmax is applied to V to determine compatibility scores. (Faux : softmax sur QKᵀ/√d_k.)

**Explication.** Scores = QKᵀ (compatibilité), divisés par √d_k (dimension des clés), softmax sur les scores, puis moyenne pondérée des V.

**Sources :**
- « Valeur (Value): contient l’information à transmettre. » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 33*
- « the dimension (number of features) of each Key vector (K) » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 36*


#### NLP-DS46 : réponse **A, B**

A token attends to three value vectors v₁=(2,0), v₂=(0,2), v₃=(2,2), with weights (0.5, 0.25, 0.25). Which statements are correct? (2 answers)

- ✅ **A.** The weights sum to 1. (Vrai (softmax).)
- ✅ **B.** The output vector is (1.5, 1). (Vrai.)
- ❌ **C.** The output is the unweighted arithmetic mean of the values. (Faux.)
- ❌ **D.** The largest attention weight alone proves a correct linguistic interpretation. (Faux : le cours le dit explicitement.)

**Explication.** 0,5·(2,0) + 0,25·(0,2) + 0,25·(2,2) = (1,0)+(0,0,5)+(0,5,0,5) = (1,5 ; 1). Moyenne PONDÉRÉE (non pondérée = (4/3, 4/3)).

**Sources :**
- « Un poids d’attention élevé ne prouve pas, à lui seul, que le modèle a correctement identifié le référent d’un pronom. » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 36*


#### NLP-DS47 : réponse **A, C**

A Transformer processes 10 tokens using 8 attention heads, each returning 64 features per token. Before output projection, which statements are correct? (2 answers)

- ✅ **A.** Heads may learn different contextual relationships. (Vrai.)
- ❌ **B.** Each head must be manually assigned one grammatical relation. (Faux : appris automatiquement.)
- ✅ **C.** Concatenation produces 512 features per token. (Vrai.)
- ❌ **D.** The concatenated representation has shape (512, 10). (Faux : (10, 512).)

**Explication.** 8 × 64 = 512 features par token → forme (10, 512) (tokens en lignes). Les têtes apprennent seules leurs relations.

**Sources :**
- « Final context dimension = number of heads × dimension per head » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 40*
- « Chaque tête d’attention apprend une représentation différente » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 38*


### IA générative & LLM


#### NLP-DS18 : réponse **A, B**

Which statements distinguish prompting from fine-tuning? (2 answers)

- ✅ **A.** Fine-tuning adapts pretrained parameters through further training. (Vrai.)
- ✅ **B.** Few-shot prompting provides examples in the input context. (Vrai.)
- ❌ **C.** Few-shot prompting permanently stores examples in the model weights. (Faux : rien n'est stocké dans les poids.)
- ❌ **D.** Zero-shot prompting necessarily updates model weights. (Faux : aucun poids n'est modifié.)

**Explication.** Fine-tuning = on réentraîne (poids modifiés). Prompting (zero/few-shot) = exemples dans le contexte, poids inchangés.

**Sources :**
- « Adapting a pretrained model to perform a specific task using labelled examples. » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 21*
- « Performs new language tasks from the prompt without task- specific fine-tuning. » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 21*


#### NLP-DS19 : réponse **A, B, D**

Which are genuine limitations of generative NLP models? (3 answers)

- ✅ **A.** Finite context windows. (Vrai.)
- ✅ **B.** Possible hallucinations. (Vrai.)
- ❌ **C.** Guaranteed factual accuracy on unseen documents. (Faux : c'est justement ce qui n'est PAS garanti.)
- ✅ **D.** Potential bias and privacy risks. (Vrai.)

**Explication.** Limites citées en cours : fenêtre de contexte, hallucinations, biais, sensibilité au prompt, coût.

**Sources :**
- « Peut halluciner des informations incorrectes. » : *NLP — Leçon 06 : Agents IA, RAG, routage multi-LLM (PDF), p. 4*
- « Mémoire limitée (fenêtre de contexte). » : *NLP — Leçon 06 : Agents IA, RAG, routage multi-LLM (PDF), p. 4*
- « les Transformers reproduisent les biais » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 42*


#### NLP-DS50 : réponse **B, C, D**

A generated competency summary paraphrases the reference correctly but invents an additional skill. Which evaluation conclusions are valid? (3 answers)

- ❌ **A.** A high BERTScore guarantees factual correctness of every extracted skill. (Faux : similarité ≠ exactitude factuelle.)
- ✅ **B.** BLEU or ROUGE may penalize paraphrasing due to lexical overlap. (Vrai.)
- ✅ **C.** BERTScore can help measure contextual semantic similarity. (Vrai.)
- ✅ **D.** Expert validation or source-grounding checks can detect unsupported skills. (Vrai.)

**Explication.** BLEU/ROUGE = recouvrement de n-grammes (pénalisent la paraphrase). BERTScore = similarité sémantique contextuelle (mais ne vérifie pas les faits). Une compétence inventée = hallucination → vérification humaine / ancrage dans les sources.

**Sources :**
- « Ils privilégient la fluidité plutôt que l'exactitude factuelle. » : *NLP — Leçon 06 : Agents IA, RAG, routage multi-LLM (PDF), p. 7*


### RAG


#### NLP-DS20 : réponse **A, D**

Which components can be used in a RAG system? (2 answers)

- ✅ **A.** FAISS as a dense-vector search engine. (Vrai.)
- ❌ **B.** The generator must be an encoder-only embedding model. (Faux : le générateur génère, donc décodeur.)
- ❌ **C.** A mandatory retraining of the generator for every new document. (Faux : on met à jour l'index, pas le modèle.)
- ✅ **D.** BM25 as a sparse retriever. (Vrai.)

**Explication.** Recherche dense (FAISS, Qdrant…) et/ou lexicale (BM25) ; le générateur est un LLM (souvent decoder-only) et n'est pas réentraîné.

**Sources :**
- « FAISS (library); pgvector and vector databases add updates and metadata filters. » : *Gen IA — Lecture 5 : RAG (PDF), p. 7*
- « A chunk scores high if it contains the question’s words, above all rare ones. » : *Gen IA — Lecture 5 : RAG (PDF), p. 8*


#### NLP-DS48 : réponse **A, B, C**

A RAG system uses a document index built with SBERT and a generator. Which steps are appropriate when a new document is added? (3 answers)

- ✅ **A.** Retrieve relevant chunks for the query and supply them to the generator. (Vrai.)
- ✅ **B.** Update the searchable index and associated metadata. (Vrai.)
- ✅ **C.** Split and encode the new document using the compatible embedding model. (Vrai.)
- ❌ **D.** Retrain the generator from scratch before the document can be retrieved. (Faux.)

**Explication.** Nouveau document → chunking → embeddings (MÊME modèle que l'index) → mise à jour de la base vectorielle ; ensuite le pipeline normal récupère les chunks. Le LLM n'est jamais réentraîné.

**Sources :**
- « Le module de mise à jour réexécute périodiquement ce pipeline » : *NLP — Leçon 06 : Agents IA, RAG, routage multi-LLM (PDF), p. 37*
- « Changing the index updates the answers without retraining the model. » : *Gen IA — Lecture 5 : RAG (PDF), p. 5*


#### NLP-DS49 : réponse **C, D**

A RAG application increases top-k from 3 to 50 retrieved chunks while the generator context window remains fixed. Which statements are valid? (2 answers)

- ❌ **A.** Retrieval evaluation is unnecessary if the generator is fluent. (Faux.)
- ❌ **B.** All 50 chunks are guaranteed to fit in the context window. (Faux : fenêtre fixe.)
- ✅ **C.** Irrelevant chunks can introduce noise and increase processing cost. (Vrai.)
- ✅ **D.** More retrieved chunks may improve evidence coverage. (Vrai.)

**Explication.** Compromis : plus de chunks = meilleur rappel possible, mais plus de bruit, de coût, et risque de dépasser la fenêtre.

**Sources :**
- « More passages is not always better: each extra passage is a possible distractor. » : *Gen IA — Lecture 5 : RAG (PDF), p. 10*


### Code Python (TP)


#### NLP-DS23 : réponse **C, D**

tokens = word_tokenize(text.lower()); clean = [w for w in tokens if w.isalpha() and w not in stops]. Which statements are correct? (2 answers)

- ❌ **A.** The code always preserves negation. (Faux : « not » est un stopword NLTK (et « n't » n'est pas alphabétique).)
- ❌ **B.** It performs contextual lemmatization. (Faux : aucun lemmatiseur.)
- ✅ **C.** It removes tokens containing digits. (Vrai : 'model3'.isalpha() == False.)
- ✅ **D.** It performs lowercasing and word tokenization. (Vrai.)

**Explication.** lower() + word_tokenize = minuscules + tokenisation. isalpha() élimine tout token contenant chiffres/ponctuation. La liste de stopwords NLTK contient « not » → la négation peut disparaître. Aucune lemmatisation.

**Sources :**
- « Convertir tout le texte en minuscules » : *NLP — Leçon 02 : Processus du NLP (PDF), p. 7*


#### NLP-DS25 : réponse **A, C**

Consider TfidfVectorizer(ngram_range=(1, 2), min_df=2, max_features=3000). Which statements are correct? (2 answers)

- ✅ **A.** Features appearing in fewer than two documents are excluded. (Vrai.)
- ❌ **B.** Terms occurring only once in the entire corpus are always retained. (Faux : un terme vu une seule fois est dans 1 document → exclu.)
- ✅ **C.** Unigrams and bigrams are eligible features. (Vrai.)
- ❌ **D.** The output always has exactly 3000 feature columns. (Faux : au plus 3000.)

**Explication.** min_df=2 : un terme doit apparaître dans ≥ 2 documents. ngram_range=(1,2) : unigrammes + bigrammes. max_features=3000 est un MAXIMUM (moins de colonnes si le vocabulaire est plus petit).

**Sources :**
- *Hors support de cours (connaissance générale / documentation officielle)* : Documentation scikit-learn (TfidfVectorizer : min_df, ngram_range, max_features)


#### NLP-DS28 : réponse **A, B, C**

Given pad_sequences(seqs, maxlen=4, padding='post', truncating='pre') with seqs=[[1,2],[3,4,5,6,7]], which statements are correct? (3 answers)

- ✅ **A.** The second sequence becomes [4,5,6,7]. (Vrai.)
- ✅ **B.** The resulting array has shape (2,4). (Vrai.)
- ✅ **C.** The first sequence becomes [1,2,0,0]. (Vrai.)
- ❌ **D.** The second sequence becomes [3,4,5,6]. (Faux : ce serait truncating='post'.)

**Explication.** padding='post' : zéros ajoutés à la fin → [1,2,0,0]. truncating='pre' : on coupe le début → [4,5,6,7]. 2 séquences × 4.

**Sources :**
- « Padding (uniformisation des séquences) » : *NLP — Leçon 03 : Réseaux de neurones récurrents (PDF), p. 150*


#### NLP-DS29 : réponse **A, B**

Embedding(input_dim=10000, output_dim=128) is applied to integer sequences of shape (32, 200). Which statements are correct? (2 answers)

- ✅ **A.** 10000 specifies the size of the token-index vocabulary. (Vrai.)
- ✅ **B.** 128 specifies the embedding vector dimension. (Vrai.)
- ❌ **C.** It returns pretrained SBERT embeddings by default. (Faux : poids initialisés aléatoirement puis appris.)
- ❌ **D.** The output shape is (32, 128). (Faux : (32, 200, 128).)

**Explication.** Couche Embedding = table apprise 10000×128. Chaque token → vecteur de 128 : sortie (32, 200, 128).

**Sources :**
- « Embedding (conversion en vecteurs denses) » : *NLP — Leçon 03 : Réseaux de neurones récurrents (PDF), p. 151*


#### NLP-DS30 : réponse **B, C, D**

Keras model with input (batch, 200, 128): LSTM(64, return_sequences=True) → Dropout(0.2) → LSTM(32) → Dense(1, activation='sigmoid'). Which statements are correct? (3 answers)

- ❌ **A.** Dropout permanently deletes 20% of the model parameters. (Faux : temporaire, à l'entraînement, et sur les activations.)
- ✅ **B.** The final layer is compatible with binary classification. (Vrai.)
- ✅ **C.** The second LSTM returns 32 features per sample. (Vrai.)
- ✅ **D.** The first LSTM returns a vector of 64 features per time step. (Vrai.)

**Explication.** return_sequences=True → (batch, 200, 64). Le 2e LSTM (sans return_sequences) → (batch, 32). Dense(1, sigmoid) = probabilité binaire. Le dropout désactive aléatoirement des activations pendant l'entraînement seulement.

**Sources :**
- « units=1, # 1 neurone car classification binaire » : *NLP — Leçon 03 : Réseaux de neurones récurrents (PDF), p. 43*


#### NLP-DS31 : réponse **A, B, D**

A classifier has five mutually exclusive classes, integer labels 0–4 and an LSTM encoder. Which output/loss choices are appropriate? (3 answers)

- ✅ **A.** Sparse categorical cross-entropy with the stated integer labels. (Vrai.)
- ✅ **B.** Categorical cross-entropy if labels are first converted to one-hot vectors and a five-unit softmax is used. (Vrai.)
- ❌ **C.** Dense(1, activation='sigmoid') with binary cross-entropy for all five classes. (Faux : une sigmoïde unique = 2 classes.)
- ✅ **D.** Dense(5, activation='softmax'). (Vrai.)

**Explication.** Multiclasse exclusive → Dense(5, softmax). Labels entiers → sparse_categorical_crossentropy ; one-hot → categorical_crossentropy.

**Sources :**
- « Dense avec activation softmax pour la prédiction du mot suivant » : *NLP — Leçon 03 : Réseaux de neurones récurrents (PDF), p. 151*
- « Fonction de perte : categorical_crossentropy » : *NLP — Leçon 03 : Réseaux de neurones récurrents (PDF), p. 151*


### Évaluation & data leakage


#### NLP-DS24 : réponse **A, B, D**

v = TfidfVectorizer(); X = v.fit_transform(all_texts); Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2). Which statements are correct? (3 answers)

- ✅ **A.** The vocabulary and IDF can incorporate test-set information. (Vrai.)
- ✅ **B.** Splitting raw texts before fitting v avoids this leakage. (Vrai.)
- ❌ **C.** Using v.fit_transform on the test set is the correct fix. (Faux : sur le test on fait seulement transform().)
- ✅ **D.** A Pipeline fitted only on training data can avoid this leakage. (Vrai.)

**Explication.** Fit du vectoriseur sur TOUT le corpus = fuite de données (vocabulaire + IDF calculés avec le test). Correct : split d'abord, fit sur le train, transform sur le test (ou Pipeline).

**Sources :**
- « Cela évite de "fuir" des informations de test dans le processus d'entraînement » : *NLP — Leçon 04 : SVM pour le NLP (PDF), p. 10*


#### NLP-DS26 : réponse **A, C, D**

In the BBC news lab, a classifier uses title, content, filename and category. Which design decisions are appropriate? (3 answers)

- ✅ **A.** Concatenate title and content as the text input. (Vrai.)
- ❌ **B.** Include the true category in the predictor text to improve generalization. (Faux : data leakage (on donne la réponse au modèle).)
- ✅ **C.** Exclude filename as an identifier unless its predictive relevance is justified without leakage. (Vrai.)
- ✅ **D.** Use category as the target variable. (Vrai.)

**Explication.** La catégorie est la cible : la mettre dans X = fuite totale. Le nom de fichier est un identifiant (risque de fuite).

**Sources :**
- « Utilisez le SVM pour prédire la catégorie des actualités BBC. » : *NLP — Leçon 04 : SVM pour le NLP (PDF), p. 53*


#### NLP-DS27 : réponse **A, C**

A fake-news classifier evaluated on 100 articles yields TP=30, FP=10, FN=20, TN=40, where fake is positive. Which statements are correct? (2 answers)

- ✅ **A.** Precision is 75%. (Vrai.)
- ❌ **B.** Recall is 75%. (Faux : 60 %.)
- ✅ **C.** Accuracy is 70%. (Vrai.)
- ❌ **D.** False negatives are real articles predicted as fake. (Faux : ça décrit les faux positifs.)

**Explication.** Précision = 30/(30+10) = 75 %. Rappel = 30/(30+20) = 60 %. Accuracy = (30+40)/100 = 70 %. FN = vrais faux articles (fake) prédits comme réels.

**Sources :**
- « Le taux de précision est le pourcentage de prédictions correctes pour un ensemble de données donné. » : *NLP — Leçon 04 : SVM pour le NLP (PDF), p. 14*
- « La précision est la proportion de prédictions correctes parmi les prédictions positives » : *NLP — Leçon 04 : SVM pour le NLP (PDF), p. 15*


#### NLP-DS38 : réponse **A, C**

A BBC classifier is tuned using GridSearchCV over C and gamma. Which procedure is sound? (2 answers)

- ✅ **A.** Fit the vectorizer within each training fold using a Pipeline. (Vrai.)
- ❌ **B.** Use the final test set in every training fold. (Faux : fuite.)
- ✅ **C.** Select parameters using cross-validation on the training set. (Vrai.)
- ❌ **D.** Choose hyperparameters by repeatedly inspecting final test scores. (Faux : on sur-ajuste au test.)

**Explication.** Le jeu de test ne sert qu'une fois, à la fin. Le réglage se fait par validation croisée sur le train, vectoriseur inclus dans le Pipeline.

**Sources :**
- « Jeu de validation : Employé pour ajuster les hyperparamètres et sélectionner le meilleur modèle » : *NLP — Leçon 04 : SVM pour le NLP (PDF), p. 11*


#### NLP-DS39 : réponse **A, C, D**

A text classifier obtains 98% training accuracy and 67% validation accuracy. Which actions are reasonable? (3 answers)

- ✅ **A.** Investigate overfitting and data distribution differences. (Vrai.)
- ❌ **B.** Increase model complexity without checking validation performance. (Faux : aggraverait le surapprentissage.)
- ✅ **C.** Compare models using identical splits and appropriate metrics. (Vrai.)
- ✅ **D.** Tune regularization using validation or cross-validation. (Vrai.)

**Explication.** Gros écart train/validation = surapprentissage (ou distributions différentes). On régularise, on compare proprement.

**Sources :**
- « il y a un risque de surajustement (overfitting) du modèle aux données d'entraînement » : *NLP — Leçon 04 : SVM pour le NLP (PDF), p. 9*


### Système de recommandation (projet)


#### NLP-DS44 : réponse **A, B, D**

A multilingual CV matching system uses English and French texts. Which design choices are reasonable? (3 answers)

- ✅ **A.** Use SBERT embeddings with a separate nearest-neighbor search method. (Vrai : encodage SBERT + recherche des plus proches voisins.)
- ✅ **B.** Validate matches against human relevance judgments. (Vrai.)
- ❌ **C.** Compare embeddings from unrelated models directly because both are vectors. (Faux : espaces vectoriels non alignés.)
- ✅ **D.** Evaluate a multilingual sentence embedding model such as paraphrase-multilingual-MiniLM-L12-v2. (Vrai.)

**Explication.** Des vecteurs issus de deux modèles différents vivent dans des espaces différents : incomparables. Pour EN+FR, un modèle multilingue aligne les deux langues ; on valide avec des jugements humains.

**Sources :**
- « Les humains évaluent la pertinence, l'exactitude factuelle et l'alignement avec les sources. » : *NLP — Leçon 06 : Agents IA, RAG, routage multi-LLM (PDF), p. 39*


## Cours


### Fondamentaux & text mining


#### NLP-C01 : réponse **A, B, C**

Associez correctement les niveaux d'analyse linguistique. (3 réponses)

- ✅ **A.** Morphologie : structure des mots et relations systématiques entre eux (Vrai.)
- ✅ **B.** Syntaxe : structure des phrases (Vrai.)
- ✅ **C.** Pragmatique : différents usages du langage (Vrai.)
- ❌ **D.** Phonologie : sens littéral des phrases (Faux : le sens littéral relève de la sémantique.)

**Explication.** Phonologie = sons ; morphologie = structure des mots ; syntaxe = structure des phrases ; sémantique = sens littéral ; pragmatique = usage en contexte.

**Sources :**
- « Morphologie : analyse la structure des mots et les relations systématiques entre eux. » : *NLP — Leçon 01 : Intro au NLP (PDF), p. 5*
- « Pragmatique : étudie les différents usages du langage. » : *NLP — Leçon 01 : Intro au NLP (PDF), p. 5*


#### NLP-C02 : réponse **A, B**

Quelles affirmations sur le text mining et le NLP sont correctes ? (2 réponses)

- ✅ **A.** Le text mining est une méthodologie, le NLP fournit les techniques (Vrai.)
- ✅ **B.** Le text mining utilise le NLP pour découvrir de la connaissance (Vrai.)
- ❌ **C.** Le NLP est un sous-ensemble du text mining qui ne traite que des tableaux (Faux.)
- ❌ **D.** Text mining et NLP sont strictement synonymes (Faux.)

**Explication.** Le text mining est la démarche d'analyse (knowledge discovery) ; le NLP fournit les techniques nécessaires.

**Sources :**
- « Text mining = méthodologie » : *NLP — Leçon 01 : Intro au NLP (PDF), p. 13*
- « NLP = techniques nécessaires pour le Text mining » : *NLP — Leçon 01 : Intro au NLP (PDF), p. 13*


### Prétraitement & vectorisation


#### NLP-C03 : réponse **A, B, C**

Quelles affirmations sur les représentations vectorielles du texte sont correctes ? (3 réponses)

- ✅ **A.** Le Bag of Words compte les occurrences des mots (Vrai.)
- ✅ **B.** Word2Vec, GloVe et FastText apprennent des vecteurs denses où les mots similaires sont proches (Vrai.)
- ✅ **C.** Les embeddings contextuels représentent un mot différemment selon le contexte (« Java » langage ≠ « Java » île) (Vrai.)
- ❌ **D.** TF-IDF comprend le sens des mots (Faux : TF-IDF est purement statistique.)

**Explication.** BoW et TF-IDF sont statistiques et creux ; Word2Vec, GloVe et FastText sont denses et statiques ; BERT, SBERT et GPT sont contextuels.

**Sources :**
- « Word2Vec, GloVe, FastText: apprennent des vecteurs denses où les mots similaires sont proches dans l’espace. » : *NLP — Leçon 02 : Processus du NLP (PDF), p. 12*
- « Example: “Java” (le langage de programmation) ≠ “Java” (l’île indonésienne). » : *NLP — Leçon 02 : Processus du NLP (PDF), p. 12*
- « TF-IDF does NOT understand or calculate the meaning of words. » : *NLP — Leçon 02 : Processus du NLP (PDF), p. 14*


### RNN & LSTM


#### NLP-C04 : réponse **A, B**

Dans le réseau de neurones artificiel du cours (classification binaire), quelles activations utilise-t-on ? (2 réponses)

- ✅ **A.** ReLU dans la couche cachée (Vrai.)
- ✅ **B.** Sigmoïde dans la couche de sortie (Vrai.)
- ❌ **C.** Softmax à 10 sorties dans la couche cachée (Faux.)
- ❌ **D.** Aucune activation (Faux.)

**Explication.** ReLU dans les couches cachées (convergence rapide) ; sigmoïde en sortie (probabilité de la classe positive). Le code Keras utilise Dense(6, relu, input_dim=11), puis une sortie Dense(1, sigmoid).

**Sources :**
- « Dans la couche cachée, nous appliquons la fonction Rectifier (ReLU). » : *NLP — Leçon 03 : Réseaux de neurones récurrents (PDF), p. 27*
- « Dans la couche de sortie, nous appliquons la fonction Sigmoïde. » : *NLP — Leçon 03 : Réseaux de neurones récurrents (PDF), p. 27*


#### NLP-C05 : réponse **A, B**

Quelles fonctions d'activation sont bornées ? (2 réponses)

- ✅ **A.** Sigmoïde (entre 0 et 1) (Vrai.)
- ✅ **B.** Tanh (entre −1 et 1) (Vrai.)
- ❌ **C.** ReLU (Faux.)
- ❌ **D.** Identité (Faux.)

**Explication.** ReLU vaut max(0, z) et n'a pas de borne supérieure.

**Sources :**
- « Elle ressemble à la sigmoïde mais comprime les valeurs entre -1 et 1. » : *NLP — Leçon 03 : Réseaux de neurones récurrents (PDF), p. 26*


#### NLP-C06 : réponse **A, B, C**

Quelles solutions le cours propose-t-il contre le gradient évanescent (vanishing gradient) ? (3 réponses)

- ✅ **A.** Une bonne initialisation des poids (Vrai.)
- ✅ **B.** Les Echo State Networks (Vrai.)
- ✅ **C.** Les LSTM (Vrai.)
- ❌ **D.** Augmenter le nombre de pas de temps (Faux : cela aggrave le problème.)

**Explication.** Contre l'explosion du gradient, on utilise le clipping (une limite maximale). Contre l'évanescence : l'initialisation, les ESN et les LSTM (idée clé : Wrec = 1).

**Sources :**
- « Echo State Networks » : *NLP — Leçon 03 : Réseaux de neurones récurrents (PDF), p. 133*


### SVM


#### NLP-C07 : réponse **A, B**

Quelles affirmations sur le découpage des données sont correctes ? (2 réponses)

- ✅ **A.** Le jeu de validation sert à ajuster les hyperparamètres et sélectionner le modèle (Vrai.)
- ✅ **B.** L'échantillonnage stratifié préserve la répartition des classes dans chaque sous-ensemble (Vrai.)
- ❌ **C.** On peut régler les hyperparamètres sur le jeu de test (Faux : c'est une fuite de données.)
- ❌ **D.** Le jeu de test sert à entraîner le modèle (Faux.)

**Explication.** Train = apprendre ; validation = régler ; test = évaluer une seule fois, à la fin.

**Sources :**
- « Jeu de validation : Employé pour ajuster les hyperparamètres et sélectionner le meilleur modèle » : *NLP — Leçon 04 : SVM pour le NLP (PDF), p. 11*
- « L'échantillonnage stratifié garantit que la répartition des classes dans les ensembles » : *NLP — Leçon 04 : SVM pour le NLP (PDF), p. 12*


#### NLP-C09 : réponse **A**

Quand choisir un noyau RBF (gaussien) pour un SVM ? (1 réponse)

- ✅ **A.** Quand on n'a aucune connaissance préalable sur les données (Vrai.)
- ❌ **B.** Uniquement quand les données sont linéairement séparables (Faux : dans ce cas, un noyau linéaire suffit.)
- ❌ **C.** Jamais pour du texte (Faux.)
- ❌ **D.** Quand on veut des probabilités calibrées directement (Faux.)

**Explication.** RBF : K(x, l) = exp(−‖x − l‖²/(2σ²)), avec des points de repère (landmarks). C'est un choix par défaut polyvalent. Un SVM ne donne pas directement de probabilités.

**Sources :**
- « Il est employé lorsqu’il n’existe aucune connaissance préalable sur le jeu de données considéré. » : *NLP — Leçon 04 : SVM pour le NLP (PDF), p. 43*


#### NLP-C10 : réponse **A, B**

Quels sont des inconvénients des SVM cités dans le cours ? (2 réponses)

- ✅ **A.** Lents à entraîner sur de très grands jeux de données (Vrai.)
- ✅ **B.** Ne fournissent pas directement d'estimations de probabilité (Vrai.)
- ❌ **C.** Inefficaces en haute dimension (Faux : c'est un avantage.)
- ❌ **D.** Consomment énormément de mémoire car ils stockent tout le jeu d'entraînement (Faux : seuls les vecteurs de support sont utilisés.)

**Explication.** Avantages : efficaces en haute dimension et économes en mémoire, car seuls les vecteurs de support comptent. Inconvénients : lenteur sur les gros volumes, pas de probabilités directes.

**Sources :**
- « fonctionne mieux sur de petits jeux de données, en raison de son temps d’entraînement élevé. » : *NLP — Leçon 04 : SVM pour le NLP (PDF), p. 49*
- « Le SVM ne fournit pas directement d’estimations de probabilité » : *NLP — Leçon 04 : SVM pour le NLP (PDF), p. 49*
- « ce qui la rend plus économe en mémoire. » : *NLP — Leçon 04 : SVM pour le NLP (PDF), p. 48*


### Évaluation & data leakage


#### NLP-C08 : réponse **A, B**

Exemple du cours (dépistage du cancer) : précision 100 %, rappel 33 %. Quelles affirmations sont correctes ? (2 réponses)

- ✅ **A.** F1 = 2 × (1,00 × 0,33)/(1,00 + 0,33) ≈ 0,50 (Vrai.)
- ✅ **B.** Le F1 est la moyenne harmonique de la précision et du rappel (Vrai.)
- ❌ **C.** Un F1 élevé est possible avec un seul des deux élevé (Faux.)
- ❌ **D.** F1 = (précision + rappel)/2 ≈ 0,665 (Faux : ce serait la moyenne arithmétique.)

**Explication.** La moyenne harmonique pénalise le déséquilibre : il faut une précision ET un rappel élevés. Ici, le faible rappel signifie que de nombreux cancers sont manqués.

**Sources :**
- « F1 Score = 2 * (Precision * Recall) / (Precision + Recall) = 2 * (1.00* 0.33) / (1.00+ 0.33) ≈ 0.50 or 50% » : *NLP — Leçon 04 : SVM pour le NLP (PDF), p. 16*
- « Un classifieur obtiendra un bon score F1 uniquement si son rappel et sa précision sont élevés. » : *NLP — Leçon 04 : SVM pour le NLP (PDF), p. 15*


### Analyse sémantique & SBERT


#### NLP-C11 : réponse **A**

Pourquoi préférer la similarité cosinus à la distance euclidienne pour comparer des textes ? (1 réponse)

- ✅ **A.** La direction (le sens) importe davantage que la magnitude (le nombre de mots) (Vrai.)
- ❌ **B.** Le cosinus est toujours positif (Faux : il est compris entre −1 et 1.)
- ❌ **C.** La distance euclidienne ne fonctionne qu'en 2D (Faux.)
- ❌ **D.** Le cosinus est une probabilité (Faux.)

**Explication.** Un document long et un document court sur le même sujet ont des vecteurs de même direction mais de normes différentes.

**Sources :**
- « la direction (le sens) importe davantage que la magnitude (le nombre de mots). » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 15*


#### NLP-C12 : réponse **A, B, C**

Quelles sont des méthodes CLASSIQUES (statistiques) d'analyse sémantique ? (3 réponses)

- ✅ **A.** LSA (décomposition SVD) (Vrai.)
- ✅ **B.** LDA (modèle de thèmes) (Vrai.)
- ✅ **C.** TF-IDF (Vrai.)
- ❌ **D.** BERT (Faux : c'est une méthode neuronale contextuelle.)

**Explication.** Classiques : BoW, TF-IDF, LSA, LDA. Linguistiques : WordNet, règles syntaxiques, ontologies. Neuronales : Word2Vec, GloVe, fastText, puis BERT et SBERT (contextuels).

**Sources :**
- « Représente le texte par le nombre d’occurrences des mots – ignore l’ordre et le contexte. » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 5*


### Transformers


#### NLP-C13 : réponse **A, B**

Quelles affirmations sur BERT et SBERT sont correctes ? (2 réponses)

- ✅ **A.** BERT est pré-entraîné en masquant des mots puis en les prédisant (Vrai.)
- ✅ **B.** Les embeddings BERT standard ne sont pas nécessairement optimisés pour la similarité cosinus (Vrai.)
- ❌ **C.** SBERT est un modèle décodeur qui génère des phrases (Faux.)
- ❌ **D.** BERT lit le texte uniquement de gauche à droite (Faux : BERT est bidirectionnel.)

**Explication.** SBERT adapte BERT (pooling, entraînement siamois) pour produire des embeddings de phrases comparables par cosinus.

**Sources :**
- « Masquer des mots et les prédire » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 45*
- « Les embeddings de BERT standard ne sont pas nécessairement optimisés pour la similarité sémantique basée sur le cosinus. » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 45*


#### NLP-C14 : réponse **A, B**

Quelles sont des limites des Transformers citées dans le cours ? (2 réponses)

- ✅ **A.** Ils reproduisent les biais de leurs données (Vrai.)
- ✅ **B.** Ils peuvent halluciner (Vrai.)
- ❌ **C.** Ils ne peuvent pas traiter de texte (Faux.)
- ❌ **D.** Ils n'ont aucun coût de calcul (Faux.)

**Explication.** Autres limites : coût de calcul, interprétabilité.

**Sources :**
- « les Transformers reproduisent les biais » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 42*
- « Peut halluciner des informations incorrectes. » : *NLP — Leçon 06 : Agents IA, RAG, routage multi-LLM (PDF), p. 4*


### Agents, RAG & multi-LLM


#### NLP-C15 : réponse **A, B**

Comment fonctionne un agent ReAct ? (2 réponses)

- ✅ **A.** Il alterne réflexion (raisonnement) et action (appel d'outil), puis observe le résultat (Vrai.)
- ✅ **B.** Il répète le cycle jusqu'à la réponse finale (Vrai.)
- ❌ **C.** Il crée d'abord un plan complet sans jamais le modifier (Faux : c'est Plan-Execute.)
- ❌ **D.** Il n'utilise aucun outil (Faux.)

**Explication.** ReAct est flexible et adaptatif, mais peut être lent et boucler inutilement. Plan-Execute (planifier d'abord, sans replanification majeure) est structuré mais moins flexible.

**Sources :**
- « Un agent ReAct combine le raisonnement et l'action dans une boucle itérative. » : *NLP — Leçon 06 : Agents IA, RAG, routage multi-LLM (PDF), p. 18*


#### NLP-C16 : réponse **A, B**

Quelles sont les limites d'un agent Plan-Execute ? (2 réponses)

- ✅ **A.** Moins flexible si quelque chose se passe mal (Vrai.)
- ✅ **B.** Nécessite une bonne planification initiale (Vrai.)
- ❌ **C.** Effectue beaucoup d'actions redondantes (Faux : c'est au contraire un point fort (moins d'actions redondantes).)
- ❌ **D.** Ne peut pas exécuter d'étapes (Faux.)

**Explication.** Ses points forts : il est structuré, efficace pour les tâches bien définies, et fait moins d'actions redondantes.

**Sources :**
- « Moins flexible si quelque chose se passe mal. » : *NLP — Leçon 06 : Agents IA, RAG, routage multi-LLM (PDF), p. 21*
- « Nécessite une bonne planification initiale. » : *NLP — Leçon 06 : Agents IA, RAG, routage multi-LLM (PDF), p. 21*


#### NLP-C17 : réponse **A, B, C**

Quels éléments font partie des composants principaux d'un RAG selon le cours ? (3 réponses)

- ✅ **A.** Un encodeur de requête qui transforme la requête en vecteur (Vrai.)
- ✅ **B.** Une couche d'augmentation du prompt (requête + segments récupérés) (Vrai.)
- ✅ **C.** Un module de mise à jour (optionnel) qui recalcule les embeddings (Vrai.)
- ❌ **D.** Un réentraînement du LLM à chaque requête (Faux.)

**Explication.** Les composants : source de connaissances, chunking, modèle d'embedding, base vectorielle (Qdrant), encodeur de requête, retriever, augmentation du prompt, LLM générateur, module de mise à jour (optionnel).

**Sources :**
- « Transforme la requête de l'utilisateur en un vecteur afin de le comparer aux embeddings stockés. » : *NLP — Leçon 06 : Agents IA, RAG, routage multi-LLM (PDF), p. 33*
- « Requête de l'utilisateur + Segments récupérés (contexte) = Prompt augmenté » : *NLP — Leçon 06 : Agents IA, RAG, routage multi-LLM (PDF), p. 35*


#### NLP-C18 : réponse **A, B, C**

Comment le cours propose-t-il d'évaluer un système RAG ? (3 réponses)

- ✅ **A.** Étape 1 : évaluation par composant (retrieval, puis LLM avec le bon contexte) (Vrai.)
- ✅ **B.** Étape 2 : évaluation de bout en bout (Quality Score) (Vrai.)
- ✅ **C.** L'évaluation humaine reste la méthode la plus fiable (Vrai.)
- ❌ **D.** Seule la fluidité de la réponse compte (Faux.)

**Explication.** Retrieval_Score : a-t-on récupéré le bon contexte ? Quality_Score : la réponse finale est-elle correcte, fondée sur les documents et pertinente ?

**Sources :**
- « ÉTAPE 1 : Évaluation par composant (tests unitaires) » : *NLP — Leçon 06 : Agents IA, RAG, routage multi-LLM (PDF), p. 40*
- « Il s'agit toujours de la méthode la plus fiable. » : *NLP — Leçon 06 : Agents IA, RAG, routage multi-LLM (PDF), p. 39*


#### NLP-C19 : réponse **A, B**

Quelle est la différence entre une chaîne LangChain et LangGraph ? (2 réponses)

- ✅ **A.** Une chaîne exécute des étapes de manière séquentielle, la sortie d'une étape devenant l'entrée de la suivante (Vrai.)
- ✅ **B.** LangGraph définit des workflows sous forme de graphes avec états, boucles et coordination multi-agents (Vrai.)
- ❌ **C.** LangGraph est un modèle de langage (Faux : c'est un framework.)
- ❌ **D.** Une chaîne LangChain gère nativement des boucles itératives complexes (Faux : c'est justement l'apport de LangGraph.)

**Explication.** LangGraph est construit au-dessus de LangChain : au lieu de pipelines linéaires, il offre des flux dynamiques et itératifs.

**Sources :**
- « Exécutées de manière séquentielle. » : *NLP — Leçon 06 : Agents IA, RAG, routage multi-LLM (PDF), p. 45*
- « Au lieu de pipelines linéaires, LangGraph permet des flux d'exécution dynamiques et itératifs. » : *NLP — Leçon 06 : Agents IA, RAG, routage multi-LLM (PDF), p. 46*


#### NLP-C20 : réponse **A, B**

Distinguez multi-LLM, multi-agent et multimodal. (2 réponses)

- ✅ **A.** Multi-LLM : plusieurs modèles disponibles, un routeur décide lequel utiliser (Vrai.)
- ✅ **B.** Multimodal : traite plusieurs types de données (texte, image, audio, vidéo) (Vrai.)
- ❌ **C.** Ces trois termes sont synonymes (Faux.)
- ❌ **D.** Un système multi-agents utilise forcément plusieurs LLM différents (Faux : plusieurs agents peuvent partager un même LLM.)

**Explication.** Ces trois concepts sont différents, même si les systèmes réels les combinent. En multi-agents, chaque agent a un rôle, des outils et un objectif.

**Sources :**
- « Plusieurs modèles disponibles. Le routeur décide lequel utiliser. » : *NLP — Leçon 06 : Agents IA, RAG, routage multi-LLM (PDF), p. 57*
- « Ces trois concepts sont différents. » : *NLP — Leçon 06 : Agents IA, RAG, routage multi-LLM (PDF), p. 57*


#### NLP-C21 : réponse **A, B, C**

Quelles stratégies de routage multi-LLM le cours présente-t-il ? (3 réponses)

- ✅ **A.** Routage selon la tâche (résumé, QA, code…) (Vrai.)
- ✅ **B.** Routage selon la complexité (tâche simple → petit modèle peu coûteux) (Vrai.)
- ✅ **C.** Routage selon le domaine ou la performance (Vrai.)
- ❌ **D.** Routage aléatoire sans analyse de la requête (Faux.)

**Explication.** Pipeline de routage : prompt → détection d'intention → extraction de features (longueur, complexité, domaine) → décision, avec fallback et contraintes de coût et de latence.

**Sources :**
- « Routage basé sur la tâche (Task-based routing) » : *NLP — Leçon 06 : Agents IA, RAG, routage multi-LLM (PDF), p. 59*
- « Routage basé sur la complexité (Complexity-based routing) » : *NLP — Leçon 06 : Agents IA, RAG, routage multi-LLM (PDF), p. 59*


#### NLP-C22 : réponse **A, B, C**

Dans un workflow multi-agents typique, quels rôles trouve-t-on ? (3 réponses)

- ✅ **A.** Planner : définit les étapes (Vrai.)
- ✅ **B.** Executor : réalise la tâche (Vrai.)
- ✅ **C.** Reviewer : évalue et valide le résultat (Vrai.)
- ❌ **D.** Tokenizer : découpe le texte en sous-mots (Faux : ce n'est pas un rôle d'agent.)

**Explication.** Tous les systèmes multi-agents sont agentiques, mais un système agentique peut ne comporter qu'un seul agent.

**Sources :**
- « Un agent planificateur (Planner) définit les étapes nécessaires pour résoudre la tâche. » : *NLP — Leçon 06 : Agents IA, RAG, routage multi-LLM (PDF), p. 67*
- « Un agent évaluateur (Reviewer) évalue et valide le résultat afin de garantir sa qualité. » : *NLP — Leçon 06 : Agents IA, RAG, routage multi-LLM (PDF), p. 67*


#### NLP-C23 : réponse **A, B, C**

Associez chaque framework à son usage principal selon le cours. (3 réponses)

- ✅ **A.** CrewAI : collaboration basée sur les rôles (Vrai.)
- ✅ **B.** AutoGen : communication entre agents (conversation) (Vrai.)
- ✅ **C.** LangGraph : workflows structurés (graphes, états) (Vrai.)
- ❌ **D.** LlamaIndex AgentWorkflow : génération d'images (Faux.)

**Explication.** AgentWorkflow (LlamaIndex) sert au RAG et aux pipelines documentaires.

**Sources :**
- « CrewAI pour la collaboration basée sur les rôles (équipe d'agents). » : *NLP — Leçon 06 : Agents IA, RAG, routage multi-LLM (PDF), p. 69*
- « LangGraph pour les workflows structurés (contrôle des graphes et des états). » : *NLP — Leçon 06 : Agents IA, RAG, routage multi-LLM (PDF), p. 69*


### Système de recommandation (projet)


#### NLP-C24 : réponse **A, B**

Projet : les scores de similarité par bloc sont 0,85, 0,78 et 0,40, avec des poids égaux. Quelles affirmations sont correctes ? (2 réponses)

- ✅ **A.** Score de couverture = (0,85 + 0,78 + 0,40)/3 ≈ 0,68 (Vrai.)
- ✅ **B.** La recommandation est « ML Engineer » (0,5 ≤ score < 0,7) (Vrai.)
- ❌ **C.** La recommandation est « Data Scientist » (Faux : 0,68 < 0,7.)
- ❌ **D.** Le score est le maximum des trois, soit 0,85 (Faux : c'est une moyenne pondérée.)

**Explication.** Couverture = ΣWᵢSᵢ / ΣWᵢ. Seuils : ≥ 0,7 → Data Scientist ; entre 0,5 et 0,7 → ML Engineer ; < 0,5 → Entry-level Analyst.

**Sources :**
- « Si Coverage Score between 0.5 and 0.7 → “ML Engineer” » : *NLP — Énoncé du projet (PDF), p. 5*
- « Si Coverage Score ≥ 0.7 → “Data Scientist” » : *NLP — Énoncé du projet (PDF), p. 5*


#### NLP-C25 : réponse **A, B**

Quels formats de questions le questionnaire du projet peut-il contenir ? (2 réponses)

- ✅ **A.** Échelle de Likert (« évaluez votre niveau en Python de 1 à 5 ») (Vrai.)
- ✅ **B.** Questions ouvertes décrivant ses expériences (Vrai.)
- ❌ **C.** Uniquement des images (Faux.)
- ❌ **D.** Des enregistrements audio obligatoires (Faux.)

**Explication.** Le questionnaire mélange échelles de Likert, questions ouvertes ou guidées et QCM. Les réponses libres sont encodées par SBERT puis comparées aux référentiels de compétences.

**Sources :**
- « Échelle de Likert (ex. : “Évaluez votre niveau en Python de 1 à 5”). » : *NLP — Énoncé du projet (PDF), p. 3*

