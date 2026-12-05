# NLP : QCM (75 questions)

> Les réponses, explications et citations sont dans [corrige.md](corrige.md). Version interactive : le site de quiz du dépôt (voir le README).


## DS initiaux 2026


### Fondamentaux & text mining


**NLP-DS01** (2 bonnes réponses) : A CSV contains article IDs, categories and free-text reviews. Which statements are correct? (2 answers)

- A. The CSV has a structured container.
- B. The reviews can still be unstructured text.
- C. Every review has a fixed semantic structure.
- D. The category must be extracted with tokenization.


**NLP-DS02** (1 bonne réponse) : Which tasks primarily involve natural language understanding rather than generation? (1 answer)

- A. Generating a translated paragraph.
- B. Generating a reply to a customer email.
- C. Writing a new product description.
- D. Assigning sentiment labels to reviews.


**NLP-DS03** (2 bonnes réponses) : In Voyant Tools, a term appears prominently in Cirrus and peaks in Trends. What can be concluded? (2 answers)

- A. Its meaning has been disambiguated automatically.
- B. Its relative frequency can vary across documents or segments.
- C. It occurs frequently under the current settings.
- D. It is necessarily the main topic of the corpus.


### Prétraitement & vectorisation


**NLP-DS04** (2 bonnes réponses) : Which statements about tokenization and normalization are correct? (2 answers)

- A. Subword tokenization requires every token to be a complete word.
- B. Expanding contractions can preserve explicit negation.
- C. Lemmatization can map inflected forms to a dictionary form.
- D. POS tagging assigns a sentiment score to every token.


**NLP-DS05** (2 bonnes réponses) : Which preprocessing choices may remove useful information from sentiment or technical texts? (2 answers)

- A. Removing 'not' as a stopword.
- B. Removing all punctuation always improves sentiment classification.
- C. Removing redundant HTML markup that contains no information.
- D. Removing all digits from product model names.


**NLP-DS06** (2 bonnes réponses) : Which statements about word representations are correct? (2 answers)

- A. fastText uses character subword information.
- B. GloVe uses global co-occurrence statistics.
- C. TF-IDF directly learns synonym relationships.
- D. Word2Vec provides a distinct contextual vector for every occurrence of a word.


**NLP-DS21** (2 bonnes réponses) : Consider CountVectorizer with unigram features and vocabulary [dog, bites, man]. What holds for 'dog bites man' and 'man bites dog'? (2 answers)

- A. Their unigram cosine similarity is 0.
- B. Their grammatical roles differ despite identical vectors.
- C. Both produce [1, 1, 1].
- D. Adding bigrams cannot preserve any local order.


**NLP-DS22** (3 bonnes réponses) : Using TF = count / document length and IDF = ln(N/df), a corpus has 8 documents. Terms x and y each occur twice in a 10-token document; df(x)=2 and df(y)=8. Which statements are correct? (3 answers)

- A. Both terms have the same TF-IDF weight.
- B. IDF(y) = 0.
- C. TF(x) = 0.2.
- D. TF-IDF(x) = 0.2 × ln(4).


### Analyse sémantique & SBERT


**NLP-DS07** (2 bonnes réponses) : Which statements describe linguistic approaches to semantic analysis? (2 answers)

- A. Syntactic rules require training a Transformer.
- B. Ontologies explicitly represent typed domain relationships.
- C. POS tags are sentence-level dense embeddings.
- D. WordNet organizes words into synsets.


**NLP-DS17** (2 bonnes réponses) : Which applications can use SBERT embeddings as their input representation? (2 answers)

- A. Semantic clustering.
- B. Autoregressive text generation directly from SBERT without a generator.
- C. Similarity-based recommendation.
- D. SBERT assigns supervised class labels without any classifier.


**NLP-DS40** (1 bonne réponse) : For q=(1,0), a=(3,0), b=(0,2), c=(−2,0), which cosine similarities are correct? (1 answer)

- A. cos(q,a)=1, cos(q,b)=1, cos(q,c)=0.
- B. cos(q,a)=3, cos(q,b)=0, cos(q,c)=−2.
- C. cos(q,a)=1, cos(q,b)=0, cos(q,c)=−1.
- D. cos(q,a)=−1, cos(q,b)=0, cos(q,c)=1.


**NLP-DS41** (3 bonnes réponses) : Consider model = SentenceTransformer('all-MiniLM-L6-v2'). Which descriptions are correct? (3 answers)

- A. It can encode texts for similarity search without task-specific retraining.
- B. Its sentence embeddings have 384 dimensions.
- C. It loads a pretrained lightweight Transformer-based sentence embedding model.
- D. It initializes a complete RAG architecture with an LLM generator.


**NLP-DS42** (2 bonnes réponses) : Consider E = model.encode(texts, convert_to_tensor=True) for 12 short texts using all-MiniLM-L6-v2. Which statements are correct? (2 answers)

- A. The call automatically trains a classifier on the 12 texts.
- B. The argument requests a tensor output.
- C. E has shape (12, 384).
- D. util.cos_sim(E, E) returns only 12 scalar scores.


**NLP-DS43** (2 bonnes réponses) : A semantic search system assigns cosine 0.88 to 'Access is authorized' and 'Access is not authorized'. Which conclusions are valid? (2 answers)

- A. Negation-sensitive rules or a contradiction check may improve decisions.
- B. Cosine similarity is a calibrated probability of entailment.
- C. High similarity proves logical equivalence.
- D. Shared context can produce high similarity despite contradiction.


### RNN & LSTM


**NLP-DS08** (2 bonnes réponses) : Which tasks are compatible with a many-to-one recurrent architecture? (2 answers)

- A. Generating a variable-length translation as the output sequence.
- B. Assigning a topic to a news article.
- C. Predicting one sentiment label for an entire review.
- D. Assigning a POS tag to each input token.


**NLP-DS09** (2 bonnes réponses) : When a standard RNN is unrolled over additional time steps, which statements hold? (2 answers)

- A. Longer sequences eliminate vanishing gradients.
- B. The recurrent parameters are shared across time.
- C. The hidden state can change at each step.
- D. The number of trainable recurrent weights increases with every step.


**NLP-DS10** (1 bonne réponse) : Which statement correctly distinguishes Elman and Jordan networks? (1 answer)

- A. Elman feeds back the previous hidden state; Jordan feeds back output information.
- B. Both are encoder-only Transformers.
- C. Neither uses a recurrent memory mechanism.
- D. Elman feeds back output information; Jordan feeds back only the hidden state.


**NLP-DS11** (2 bonnes réponses) : Which statements about LSTM gates are correct? (2 answers)

- A. The forget gate controls retained cell-state information.
- B. The output gate directly sets the next input token.
- C. The input gate controls addition of candidate information.
- D. The gates are implemented as TF-IDF weights.


**NLP-DS32** (3 bonnes réponses) : For a scalar RNN h(t)=ReLU(2x(t)+0.5h(t−1)), with h(0)=0 and inputs x(1)=1, x(2)=0, x(3)=1, which results are correct? (3 answers)

- A. h(3)=2.5.
- B. h(1)=2.
- C. h(2)=1.
- D. h(2)=0.


**NLP-DS33** (2 bonnes réponses) : In a simplified recurrent gradient chain, each local derivative equals 0.5 across four transitions. Which statements hold? (2 answers)

- A. Replacing each derivative by 2 gives a product of 8.
- B. Increasing the number of such transitions attenuates the gradient.
- C. The product of the four derivatives equals 1/16.
- D. Gradient clipping alone guarantees recovery of vanished gradients.


**NLP-DS34** (3 bonnes réponses) : For one scalar component of an LSTM cell, c(t)=f·c(t−1)+i·g. Suppose c(t−1)=0.8, f=0.5, i=0.5, g=0.4. Which statements are correct? (3 answers)

- A. The new contribution is 0.2.
- B. The output gate must equal 0.6.
- C. The updated cell state is 0.6.
- D. The retained old memory is 0.4.


### SVM


**NLP-DS12** (2 bonnes réponses) : For an SVM trained on labeled text vectors, which statements are correct? (2 answers)

- A. A linear kernel requires the original documents to be linearly ordered by length.
- B. Support vectors influence the decision boundary.
- C. A soft-margin SVM can tolerate margin violations.
- D. The classifier must use dense embeddings rather than sparse features.


**NLP-DS13** (2 bonnes réponses) : Which properties explain why linear SVMs are useful for text classification? (2 answers)

- A. They inherently resolve word-sense ambiguity.
- B. They automatically generate natural-language explanations.
- C. They can operate on high-dimensional sparse vectors.
- D. They learn a discriminative decision boundary.


**NLP-DS35** (1 bonne réponse) : For a linear SVM with f(x)=2x₁−x₂−1, classify by the sign of f(x). Which statement holds? (1 answer)

- A. The point (1,1) lies on the decision boundary.
- B. The point (2,1) is classified negative.
- C. The point (0,1) is classified positive.
- D. The decision boundary is f(x)=1.


**NLP-DS36** (3 bonnes réponses) : Consider SVC(kernel='rbf', C=10, gamma=0.5). Which statements are correct? (3 answers)

- A. C controls the penalty for margin violations.
- B. The RBF kernel permits nonlinear boundaries in the original feature space.
- C. Increasing gamma increases the Gaussian width sigma.
- D. gamma controls the spatial influence of training points.


**NLP-DS37** (3 bonnes réponses) : Two RBF kernels use gamma=0.01 and gamma=10. For the same distinct pair of vectors, which statements are correct? (3 answers)

- A. Very large gamma can increase overfitting risk.
- B. The larger gamma necessarily improves test accuracy.
- C. The kernel with gamma=10 has a narrower influence region.
- D. The kernel with gamma=10 assigns lower similarity.


### Transformers


**NLP-DS14** (3 bonnes réponses) : Which model–architecture associations are correct? (3 answers)

- A. T5 — encoder–decoder.
- B. SBERT — recurrent decoder-only model.
- C. GPT — decoder-only.
- D. BERT — encoder-only.


**NLP-DS15** (3 bonnes réponses) : Which statements about Transformer components are correct? (3 answers)

- A. Residual connections can facilitate gradient flow.
- B. Multi-head attention uses multiple learned attention projections.
- C. Layer normalization is a document retrieval algorithm.
- D. Positional information helps represent sequence order.


**NLP-DS16** (1 bonne réponse) : Which statements about standard BERT pretraining are correct? (1 answer)

- A. Masked language modeling uses surrounding context to predict masked tokens.
- B. BERT directly produces sentence embeddings optimized for cosine similarity without any adaptation.
- C. The original BERT was pretrained only on labeled sentiment data.
- D. BERT is trained exclusively to predict the next token autoregressively.


**NLP-DS45** (2 bonnes réponses) : In scaled dot-product attention, A = softmax(QKᵀ/√d_k) and output = AV. Which statements are correct? (2 answers)

- A. Queries and keys determine compatibility scores.
- B. Values supply information aggregated in the output.
- C. The scaling factor equals the number of documents.
- D. Softmax is applied to V to determine compatibility scores.


**NLP-DS46** (2 bonnes réponses) : A token attends to three value vectors v₁=(2,0), v₂=(0,2), v₃=(2,2), with weights (0.5, 0.25, 0.25). Which statements are correct? (2 answers)

- A. The weights sum to 1.
- B. The output vector is (1.5, 1).
- C. The output is the unweighted arithmetic mean of the values.
- D. The largest attention weight alone proves a correct linguistic interpretation.


**NLP-DS47** (2 bonnes réponses) : A Transformer processes 10 tokens using 8 attention heads, each returning 64 features per token. Before output projection, which statements are correct? (2 answers)

- A. Heads may learn different contextual relationships.
- B. Each head must be manually assigned one grammatical relation.
- C. Concatenation produces 512 features per token.
- D. The concatenated representation has shape (512, 10).


### IA générative & LLM


**NLP-DS18** (2 bonnes réponses) : Which statements distinguish prompting from fine-tuning? (2 answers)

- A. Fine-tuning adapts pretrained parameters through further training.
- B. Few-shot prompting provides examples in the input context.
- C. Few-shot prompting permanently stores examples in the model weights.
- D. Zero-shot prompting necessarily updates model weights.


**NLP-DS19** (3 bonnes réponses) : Which are genuine limitations of generative NLP models? (3 answers)

- A. Finite context windows.
- B. Possible hallucinations.
- C. Guaranteed factual accuracy on unseen documents.
- D. Potential bias and privacy risks.


**NLP-DS50** (3 bonnes réponses) : A generated competency summary paraphrases the reference correctly but invents an additional skill. Which evaluation conclusions are valid? (3 answers)

- A. A high BERTScore guarantees factual correctness of every extracted skill.
- B. BLEU or ROUGE may penalize paraphrasing due to lexical overlap.
- C. BERTScore can help measure contextual semantic similarity.
- D. Expert validation or source-grounding checks can detect unsupported skills.


### RAG


**NLP-DS20** (2 bonnes réponses) : Which components can be used in a RAG system? (2 answers)

- A. FAISS as a dense-vector search engine.
- B. The generator must be an encoder-only embedding model.
- C. A mandatory retraining of the generator for every new document.
- D. BM25 as a sparse retriever.


**NLP-DS48** (3 bonnes réponses) : A RAG system uses a document index built with SBERT and a generator. Which steps are appropriate when a new document is added? (3 answers)

- A. Retrieve relevant chunks for the query and supply them to the generator.
- B. Update the searchable index and associated metadata.
- C. Split and encode the new document using the compatible embedding model.
- D. Retrain the generator from scratch before the document can be retrieved.


**NLP-DS49** (2 bonnes réponses) : A RAG application increases top-k from 3 to 50 retrieved chunks while the generator context window remains fixed. Which statements are valid? (2 answers)

- A. Retrieval evaluation is unnecessary if the generator is fluent.
- B. All 50 chunks are guaranteed to fit in the context window.
- C. Irrelevant chunks can introduce noise and increase processing cost.
- D. More retrieved chunks may improve evidence coverage.


### Code Python (TP)


**NLP-DS23** (2 bonnes réponses) : tokens = word_tokenize(text.lower()); clean = [w for w in tokens if w.isalpha() and w not in stops]. Which statements are correct? (2 answers)

- A. The code always preserves negation.
- B. It performs contextual lemmatization.
- C. It removes tokens containing digits.
- D. It performs lowercasing and word tokenization.


**NLP-DS25** (2 bonnes réponses) : Consider TfidfVectorizer(ngram_range=(1, 2), min_df=2, max_features=3000). Which statements are correct? (2 answers)

- A. Features appearing in fewer than two documents are excluded.
- B. Terms occurring only once in the entire corpus are always retained.
- C. Unigrams and bigrams are eligible features.
- D. The output always has exactly 3000 feature columns.


**NLP-DS28** (3 bonnes réponses) : Given pad_sequences(seqs, maxlen=4, padding='post', truncating='pre') with seqs=[[1,2],[3,4,5,6,7]], which statements are correct? (3 answers)

- A. The second sequence becomes [4,5,6,7].
- B. The resulting array has shape (2,4).
- C. The first sequence becomes [1,2,0,0].
- D. The second sequence becomes [3,4,5,6].


**NLP-DS29** (2 bonnes réponses) : Embedding(input_dim=10000, output_dim=128) is applied to integer sequences of shape (32, 200). Which statements are correct? (2 answers)

- A. 10000 specifies the size of the token-index vocabulary.
- B. 128 specifies the embedding vector dimension.
- C. It returns pretrained SBERT embeddings by default.
- D. The output shape is (32, 128).


**NLP-DS30** (3 bonnes réponses) : Keras model with input (batch, 200, 128): LSTM(64, return_sequences=True) → Dropout(0.2) → LSTM(32) → Dense(1, activation='sigmoid'). Which statements are correct? (3 answers)

- A. Dropout permanently deletes 20% of the model parameters.
- B. The final layer is compatible with binary classification.
- C. The second LSTM returns 32 features per sample.
- D. The first LSTM returns a vector of 64 features per time step.


**NLP-DS31** (3 bonnes réponses) : A classifier has five mutually exclusive classes, integer labels 0–4 and an LSTM encoder. Which output/loss choices are appropriate? (3 answers)

- A. Sparse categorical cross-entropy with the stated integer labels.
- B. Categorical cross-entropy if labels are first converted to one-hot vectors and a five-unit softmax is used.
- C. Dense(1, activation='sigmoid') with binary cross-entropy for all five classes.
- D. Dense(5, activation='softmax').


### Évaluation & data leakage


**NLP-DS24** (3 bonnes réponses) : v = TfidfVectorizer(); X = v.fit_transform(all_texts); Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2). Which statements are correct? (3 answers)

- A. The vocabulary and IDF can incorporate test-set information.
- B. Splitting raw texts before fitting v avoids this leakage.
- C. Using v.fit_transform on the test set is the correct fix.
- D. A Pipeline fitted only on training data can avoid this leakage.


**NLP-DS26** (3 bonnes réponses) : In the BBC news lab, a classifier uses title, content, filename and category. Which design decisions are appropriate? (3 answers)

- A. Concatenate title and content as the text input.
- B. Include the true category in the predictor text to improve generalization.
- C. Exclude filename as an identifier unless its predictive relevance is justified without leakage.
- D. Use category as the target variable.


**NLP-DS27** (2 bonnes réponses) : A fake-news classifier evaluated on 100 articles yields TP=30, FP=10, FN=20, TN=40, where fake is positive. Which statements are correct? (2 answers)

- A. Precision is 75%.
- B. Recall is 75%.
- C. Accuracy is 70%.
- D. False negatives are real articles predicted as fake.


**NLP-DS38** (2 bonnes réponses) : A BBC classifier is tuned using GridSearchCV over C and gamma. Which procedure is sound? (2 answers)

- A. Fit the vectorizer within each training fold using a Pipeline.
- B. Use the final test set in every training fold.
- C. Select parameters using cross-validation on the training set.
- D. Choose hyperparameters by repeatedly inspecting final test scores.


**NLP-DS39** (3 bonnes réponses) : A text classifier obtains 98% training accuracy and 67% validation accuracy. Which actions are reasonable? (3 answers)

- A. Investigate overfitting and data distribution differences.
- B. Increase model complexity without checking validation performance.
- C. Compare models using identical splits and appropriate metrics.
- D. Tune regularization using validation or cross-validation.


### Système de recommandation (projet)


**NLP-DS44** (3 bonnes réponses) : A multilingual CV matching system uses English and French texts. Which design choices are reasonable? (3 answers)

- A. Use SBERT embeddings with a separate nearest-neighbor search method.
- B. Validate matches against human relevance judgments.
- C. Compare embeddings from unrelated models directly because both are vectors.
- D. Evaluate a multilingual sentence embedding model such as paraphrase-multilingual-MiniLM-L12-v2.


## Cours


### Fondamentaux & text mining


**NLP-C01** (3 bonnes réponses) : Associez correctement les niveaux d'analyse linguistique. (3 réponses)

- A. Morphologie : structure des mots et relations systématiques entre eux
- B. Syntaxe : structure des phrases
- C. Pragmatique : différents usages du langage
- D. Phonologie : sens littéral des phrases


**NLP-C02** (2 bonnes réponses) : Quelles affirmations sur le text mining et le NLP sont correctes ? (2 réponses)

- A. Le text mining est une méthodologie, le NLP fournit les techniques
- B. Le text mining utilise le NLP pour découvrir de la connaissance
- C. Le NLP est un sous-ensemble du text mining qui ne traite que des tableaux
- D. Text mining et NLP sont strictement synonymes


### Prétraitement & vectorisation


**NLP-C03** (3 bonnes réponses) : Quelles affirmations sur les représentations vectorielles du texte sont correctes ? (3 réponses)

- A. Le Bag of Words compte les occurrences des mots
- B. Word2Vec, GloVe et FastText apprennent des vecteurs denses où les mots similaires sont proches
- C. Les embeddings contextuels représentent un mot différemment selon le contexte (« Java » langage ≠ « Java » île)
- D. TF-IDF comprend le sens des mots


### RNN & LSTM


**NLP-C04** (2 bonnes réponses) : Dans le réseau de neurones artificiel du cours (classification binaire), quelles activations utilise-t-on ? (2 réponses)

- A. ReLU dans la couche cachée
- B. Sigmoïde dans la couche de sortie
- C. Softmax à 10 sorties dans la couche cachée
- D. Aucune activation


**NLP-C05** (2 bonnes réponses) : Quelles fonctions d'activation sont bornées ? (2 réponses)

- A. Sigmoïde (entre 0 et 1)
- B. Tanh (entre −1 et 1)
- C. ReLU
- D. Identité


**NLP-C06** (3 bonnes réponses) : Quelles solutions le cours propose-t-il contre le gradient évanescent (vanishing gradient) ? (3 réponses)

- A. Une bonne initialisation des poids
- B. Les Echo State Networks
- C. Les LSTM
- D. Augmenter le nombre de pas de temps


### SVM


**NLP-C07** (2 bonnes réponses) : Quelles affirmations sur le découpage des données sont correctes ? (2 réponses)

- A. Le jeu de validation sert à ajuster les hyperparamètres et sélectionner le modèle
- B. L'échantillonnage stratifié préserve la répartition des classes dans chaque sous-ensemble
- C. On peut régler les hyperparamètres sur le jeu de test
- D. Le jeu de test sert à entraîner le modèle


**NLP-C09** (1 bonne réponse) : Quand choisir un noyau RBF (gaussien) pour un SVM ? (1 réponse)

- A. Quand on n'a aucune connaissance préalable sur les données
- B. Uniquement quand les données sont linéairement séparables
- C. Jamais pour du texte
- D. Quand on veut des probabilités calibrées directement


**NLP-C10** (2 bonnes réponses) : Quels sont des inconvénients des SVM cités dans le cours ? (2 réponses)

- A. Lents à entraîner sur de très grands jeux de données
- B. Ne fournissent pas directement d'estimations de probabilité
- C. Inefficaces en haute dimension
- D. Consomment énormément de mémoire car ils stockent tout le jeu d'entraînement


### Évaluation & data leakage


**NLP-C08** (2 bonnes réponses) : Exemple du cours (dépistage du cancer) : précision 100 %, rappel 33 %. Quelles affirmations sont correctes ? (2 réponses)

- A. F1 = 2 × (1,00 × 0,33)/(1,00 + 0,33) ≈ 0,50
- B. Le F1 est la moyenne harmonique de la précision et du rappel
- C. Un F1 élevé est possible avec un seul des deux élevé
- D. F1 = (précision + rappel)/2 ≈ 0,665


### Analyse sémantique & SBERT


**NLP-C11** (1 bonne réponse) : Pourquoi préférer la similarité cosinus à la distance euclidienne pour comparer des textes ? (1 réponse)

- A. La direction (le sens) importe davantage que la magnitude (le nombre de mots)
- B. Le cosinus est toujours positif
- C. La distance euclidienne ne fonctionne qu'en 2D
- D. Le cosinus est une probabilité


**NLP-C12** (3 bonnes réponses) : Quelles sont des méthodes CLASSIQUES (statistiques) d'analyse sémantique ? (3 réponses)

- A. LSA (décomposition SVD)
- B. LDA (modèle de thèmes)
- C. TF-IDF
- D. BERT


### Transformers


**NLP-C13** (2 bonnes réponses) : Quelles affirmations sur BERT et SBERT sont correctes ? (2 réponses)

- A. BERT est pré-entraîné en masquant des mots puis en les prédisant
- B. Les embeddings BERT standard ne sont pas nécessairement optimisés pour la similarité cosinus
- C. SBERT est un modèle décodeur qui génère des phrases
- D. BERT lit le texte uniquement de gauche à droite


**NLP-C14** (2 bonnes réponses) : Quelles sont des limites des Transformers citées dans le cours ? (2 réponses)

- A. Ils reproduisent les biais de leurs données
- B. Ils peuvent halluciner
- C. Ils ne peuvent pas traiter de texte
- D. Ils n'ont aucun coût de calcul


### Agents, RAG & multi-LLM


**NLP-C15** (2 bonnes réponses) : Comment fonctionne un agent ReAct ? (2 réponses)

- A. Il alterne réflexion (raisonnement) et action (appel d'outil), puis observe le résultat
- B. Il répète le cycle jusqu'à la réponse finale
- C. Il crée d'abord un plan complet sans jamais le modifier
- D. Il n'utilise aucun outil


**NLP-C16** (2 bonnes réponses) : Quelles sont les limites d'un agent Plan-Execute ? (2 réponses)

- A. Moins flexible si quelque chose se passe mal
- B. Nécessite une bonne planification initiale
- C. Effectue beaucoup d'actions redondantes
- D. Ne peut pas exécuter d'étapes


**NLP-C17** (3 bonnes réponses) : Quels éléments font partie des composants principaux d'un RAG selon le cours ? (3 réponses)

- A. Un encodeur de requête qui transforme la requête en vecteur
- B. Une couche d'augmentation du prompt (requête + segments récupérés)
- C. Un module de mise à jour (optionnel) qui recalcule les embeddings
- D. Un réentraînement du LLM à chaque requête


**NLP-C18** (3 bonnes réponses) : Comment le cours propose-t-il d'évaluer un système RAG ? (3 réponses)

- A. Étape 1 : évaluation par composant (retrieval, puis LLM avec le bon contexte)
- B. Étape 2 : évaluation de bout en bout (Quality Score)
- C. L'évaluation humaine reste la méthode la plus fiable
- D. Seule la fluidité de la réponse compte


**NLP-C19** (2 bonnes réponses) : Quelle est la différence entre une chaîne LangChain et LangGraph ? (2 réponses)

- A. Une chaîne exécute des étapes de manière séquentielle, la sortie d'une étape devenant l'entrée de la suivante
- B. LangGraph définit des workflows sous forme de graphes avec états, boucles et coordination multi-agents
- C. LangGraph est un modèle de langage
- D. Une chaîne LangChain gère nativement des boucles itératives complexes


**NLP-C20** (2 bonnes réponses) : Distinguez multi-LLM, multi-agent et multimodal. (2 réponses)

- A. Multi-LLM : plusieurs modèles disponibles, un routeur décide lequel utiliser
- B. Multimodal : traite plusieurs types de données (texte, image, audio, vidéo)
- C. Ces trois termes sont synonymes
- D. Un système multi-agents utilise forcément plusieurs LLM différents


**NLP-C21** (3 bonnes réponses) : Quelles stratégies de routage multi-LLM le cours présente-t-il ? (3 réponses)

- A. Routage selon la tâche (résumé, QA, code…)
- B. Routage selon la complexité (tâche simple → petit modèle peu coûteux)
- C. Routage selon le domaine ou la performance
- D. Routage aléatoire sans analyse de la requête


**NLP-C22** (3 bonnes réponses) : Dans un workflow multi-agents typique, quels rôles trouve-t-on ? (3 réponses)

- A. Planner : définit les étapes
- B. Executor : réalise la tâche
- C. Reviewer : évalue et valide le résultat
- D. Tokenizer : découpe le texte en sous-mots


**NLP-C23** (3 bonnes réponses) : Associez chaque framework à son usage principal selon le cours. (3 réponses)

- A. CrewAI : collaboration basée sur les rôles
- B. AutoGen : communication entre agents (conversation)
- C. LangGraph : workflows structurés (graphes, états)
- D. LlamaIndex AgentWorkflow : génération d'images


### Système de recommandation (projet)


**NLP-C24** (2 bonnes réponses) : Projet : les scores de similarité par bloc sont 0,85, 0,78 et 0,40, avec des poids égaux. Quelles affirmations sont correctes ? (2 réponses)

- A. Score de couverture = (0,85 + 0,78 + 0,40)/3 ≈ 0,68
- B. La recommandation est « ML Engineer » (0,5 ≤ score < 0,7)
- C. La recommandation est « Data Scientist »
- D. Le score est le maximum des trois, soit 0,85


**NLP-C25** (2 bonnes réponses) : Quels formats de questions le questionnaire du projet peut-il contenir ? (2 réponses)

- A. Échelle de Likert (« évaluez votre niveau en Python de 1 à 5 »)
- B. Questions ouvertes décrivant ses expériences
- C. Uniquement des images
- D. Des enregistrements audio obligatoires

