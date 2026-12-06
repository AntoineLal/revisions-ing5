# NLP : QCM (75 questions)

> Les réponses, explications et citations sont dans [corrige.md](corrige.md). Version interactive : le site de quiz du dépôt (voir le README).


## DS initiaux 2026


### Fondamentaux & text mining


**NLP-DS01** (2 bonnes réponses) : Un CSV contient des identifiants d'articles, des catégories et des avis en texte libre. Quelles affirmations sont correctes ? (2 réponses)

- A. Le CSV est un conteneur structuré.
- B. Les avis peuvent rester du texte non structuré.
- C. Chaque avis a une structure sémantique fixe.
- D. La catégorie doit être extraite par tokenisation.


**NLP-DS02** (1 bonne réponse) : Quelle tâche relève principalement de la compréhension du langage (NLU) plutôt que de la génération ? (1 réponse)

- A. Générer la traduction d'un paragraphe entier.
- B. Générer une réponse à l'e-mail d'un client mécontent.
- C. Rédiger une nouvelle description de produit.
- D. Attribuer des étiquettes de sentiment à des avis.


**NLP-DS03** (2 bonnes réponses) : Dans Voyant Tools, un terme apparaît en grand dans Cirrus et présente un pic dans Trends. Que peut-on en conclure ? (2 réponses)

- A. Son sens a été désambiguïsé automatiquement par l'outil.
- B. Sa fréquence relative peut varier selon les documents ou les segments.
- C. Il apparaît fréquemment avec les réglages actuels.
- D. C'est forcément le thème principal de tout le corpus.


### Prétraitement & vectorisation


**NLP-DS04** (2 bonnes réponses) : Quelles affirmations sur la tokenisation et la normalisation sont correctes ? (2 réponses)

- A. La tokenisation en sous-mots exige que chaque token soit un mot complet.
- B. Développer les contractions permet de garder une négation explicite.
- C. La lemmatisation peut ramener les formes fléchies à leur forme du dictionnaire.
- D. Le POS tagging attribue un score de sentiment à chaque token.


**NLP-DS05** (2 bonnes réponses) : Quels choix de prétraitement peuvent supprimer une information utile dans des textes d'opinion ou techniques ? (2 réponses)

- A. Retirer « not » en tant que stopword.
- B. Retirer toute la ponctuation, ce qui améliore toujours la classification de sentiment.
- C. Retirer des balises HTML redondantes qui ne contiennent aucune information.
- D. Retirer tous les chiffres des noms de modèles de produits.


**NLP-DS06** (2 bonnes réponses) : Quelles affirmations sur les représentations de mots sont correctes ? (2 réponses)

- A. fastText utilise l'information des sous-mots (n-grammes de caractères).
- B. GloVe utilise des statistiques globales de co-occurrence.
- C. TF-IDF apprend directement les relations de synonymie.
- D. Word2Vec fournit un vecteur contextuel différent pour chaque occurrence d'un mot.


**NLP-DS21** (2 bonnes réponses) : Soit un CountVectorizer à unigrammes avec le vocabulaire [dog, bites, man]. Que peut-on dire de « dog bites man » et « man bites dog » ? (2 réponses)

- A. Leur similarité cosinus en unigrammes vaut 0.
- B. Leurs rôles grammaticaux diffèrent malgré des vecteurs identiques.
- C. Les deux donnent [1, 1, 1].
- D. Ajouter des bigrammes ne peut conserver aucun ordre local.


**NLP-DS22** (3 bonnes réponses) : Avec TF = nombre d'occurrences / longueur du document et IDF = ln(N/df), un corpus compte 8 documents. Les termes x et y apparaissent chacun deux fois dans un document de 10 tokens ; df(x) = 2 et df(y) = 8. Quelles affirmations sont correctes ? (3 réponses)

- A. Les deux termes ont le même poids TF-IDF.
- B. IDF(y) = 0.
- C. TF(x) = 0,2.
- D. TF-IDF(x) = 0,2 × ln(4).


### Analyse sémantique & SBERT


**NLP-DS07** (2 bonnes réponses) : Quelles affirmations décrivent des approches linguistiques de l'analyse sémantique ? (2 réponses)

- A. Les règles syntaxiques nécessitent d'entraîner un Transformer.
- B. Les ontologies représentent explicitement des relations typées du domaine.
- C. Les étiquettes POS sont des embeddings denses au niveau de la phrase.
- D. WordNet organise les mots en synsets.


**NLP-DS17** (2 bonnes réponses) : Quelles applications peuvent utiliser des embeddings SBERT comme représentation d'entrée ? (2 réponses)

- A. Le clustering sémantique.
- B. La génération autorégressive de texte directement par SBERT, sans générateur.
- C. La recommandation fondée sur la similarité.
- D. SBERT attribue des étiquettes de classe supervisées sans aucun classifieur.


**NLP-DS40** (1 bonne réponse) : Pour q = (1,0), a = (3,0), b = (0,2), c = (−2,0), quelles similarités cosinus sont correctes ? (1 réponse)

- A. cos(q,a) = 1, cos(q,b) = 1, cos(q,c) = 0.
- B. cos(q,a) = 3, cos(q,b) = 0, cos(q,c) = −2.
- C. cos(q,a) = 1, cos(q,b) = 0, cos(q,c) = −1.
- D. cos(q,a) = −1, cos(q,b) = 0, cos(q,c) = 1.


**NLP-DS41** (3 bonnes réponses) : Soit model = SentenceTransformer('all-MiniLM-L6-v2'). Quelles descriptions sont correctes ? (3 réponses)

- A. Il peut encoder des textes pour une recherche par similarité sans réentraînement spécifique.
- B. Ses embeddings de phrases ont 384 dimensions.
- C. Il charge un modèle léger et pré-entraîné d'embeddings de phrases, basé sur un Transformer.
- D. Il initialise une architecture RAG complète avec un LLM générateur.


**NLP-DS42** (2 bonnes réponses) : Soit E = model.encode(texts, convert_to_tensor=True) pour 12 textes courts avec all-MiniLM-L6-v2. Quelles affirmations sont correctes ? (2 réponses)

- A. L'appel entraîne automatiquement un classifieur sur les 12 textes.
- B. L'argument demande une sortie sous forme de tenseur.
- C. E a la forme (12, 384).
- D. util.cos_sim(E, E) ne renvoie que 12 scores scalaires.


**NLP-DS43** (2 bonnes réponses) : Un système de recherche sémantique donne un cosinus de 0,88 entre « Access is authorized » et « Access is not authorized ». Quelles conclusions sont valides ? (2 réponses)

- A. Des règles sensibles à la négation ou une vérification de contradiction peuvent améliorer les décisions.
- B. La similarité cosinus est une probabilité d'implication calibrée entre 0 et 1, directement interprétable.
- C. Une forte similarité prouve que les deux phrases sont logiquement équivalentes.
- D. Un contexte commun peut donner une forte similarité malgré une contradiction.


### RNN & LSTM


**NLP-DS08** (2 bonnes réponses) : Quelles tâches sont compatibles avec une architecture récurrente many-to-one ? (2 réponses)

- A. Générer une traduction de longueur variable comme séquence de sortie.
- B. Attribuer un thème à un article de presse.
- C. Prédire une seule étiquette de sentiment pour tout un avis.
- D. Attribuer une étiquette POS à chaque token d'entrée.


**NLP-DS09** (2 bonnes réponses) : Quand on déroule un RNN standard sur des pas de temps supplémentaires, quelles affirmations sont vraies ? (2 réponses)

- A. Des séquences plus longues éliminent l'évanescence du gradient.
- B. Les paramètres récurrents sont partagés dans le temps.
- C. L'état caché peut changer à chaque pas.
- D. Le nombre de poids récurrents entraînables augmente à chaque pas.


**NLP-DS10** (1 bonne réponse) : Quelle affirmation distingue correctement les réseaux d'Elman et de Jordan ? (1 réponse)

- A. Elman renvoie l'état caché précédent ; Jordan renvoie une information de sortie.
- B. Ce sont tous deux des Transformers à encodeur seul.
- C. Aucun des deux n'utilise de mécanisme de mémoire récurrente.
- D. Elman renvoie une information de sortie ; Jordan renvoie seulement l'état caché.


**NLP-DS11** (2 bonnes réponses) : Quelles affirmations sur les portes d'un LSTM sont correctes ? (2 réponses)

- A. La porte d'oubli contrôle l'information conservée dans l'état de cellule.
- B. La porte de sortie fixe directement le prochain token d'entrée.
- C. La porte d'entrée contrôle l'ajout de l'information candidate.
- D. Les portes sont implémentées comme des poids TF-IDF.


**NLP-DS32** (3 bonnes réponses) : Pour un RNN scalaire h(t) = ReLU(2x(t) + 0,5·h(t−1)), avec h(0) = 0 et les entrées x(1) = 1, x(2) = 0, x(3) = 1, quels résultats sont corrects ? (3 réponses)

- A. h(3) = 2,5.
- B. h(1) = 2.
- C. h(2) = 1.
- D. h(2) = 0.


**NLP-DS33** (2 bonnes réponses) : Dans une chaîne de gradient récurrente simplifiée, chaque dérivée locale vaut 0,5 sur quatre transitions. Quelles affirmations sont vraies ? (2 réponses)

- A. Remplacer chaque dérivée par 2 donne un produit de 8.
- B. Augmenter le nombre de ces transitions atténue le gradient.
- C. Le produit des quatre dérivées vaut 1/16.
- D. Le gradient clipping seul garantit de récupérer des gradients évanouis.


**NLP-DS34** (3 bonnes réponses) : Pour une composante scalaire d'une cellule LSTM, c(t) = f·c(t−1) + i·g. On suppose c(t−1) = 0,8, f = 0,5, i = 0,5, g = 0,4. Quelles affirmations sont correctes ? (3 réponses)

- A. La nouvelle contribution vaut 0,2.
- B. La porte de sortie doit valoir 0,6.
- C. L'état de cellule mis à jour vaut 0,6.
- D. L'ancienne mémoire conservée vaut 0,4.


### SVM


**NLP-DS12** (2 bonnes réponses) : Pour un SVM entraîné sur des vecteurs de textes étiquetés, quelles affirmations sont correctes ? (2 réponses)

- A. Un noyau linéaire exige que les documents d'origine soient ordonnés linéairement par longueur.
- B. Les vecteurs de support influencent la frontière de décision.
- C. Un SVM à marge souple peut tolérer des violations de la marge.
- D. Le classifieur doit utiliser des embeddings denses plutôt que des features creuses.


**NLP-DS13** (2 bonnes réponses) : Quelles propriétés expliquent pourquoi les SVM linéaires sont utiles pour la classification de textes ? (2 réponses)

- A. Ils résolvent intrinsèquement l'ambiguïté du sens des mots.
- B. Ils génèrent automatiquement des explications en langage naturel.
- C. Ils peuvent travailler sur des vecteurs creux de haute dimension.
- D. Ils apprennent une frontière de décision discriminante.


**NLP-DS35** (1 bonne réponse) : Pour un SVM linéaire avec f(x) = 2x₁ − x₂ − 1, on classe selon le signe de f(x). Quelle affirmation est vraie ? (1 réponse)

- A. Le point (1,1) est sur la frontière de décision.
- B. Le point (2,1) est classé du côté négatif.
- C. Le point (0,1) est classé du côté positif.
- D. La frontière de décision est la droite f(x) = 1.


**NLP-DS36** (3 bonnes réponses) : Soit SVC(kernel='rbf', C=10, gamma=0.5). Quelles affirmations sont correctes ? (3 réponses)

- A. C contrôle la pénalité des violations de la marge.
- B. Le noyau RBF permet des frontières non linéaires dans l'espace d'origine.
- C. Augmenter gamma augmente la largeur sigma de la gaussienne.
- D. gamma contrôle l'influence spatiale des points d'entraînement.


**NLP-DS37** (3 bonnes réponses) : Deux noyaux RBF utilisent gamma = 0,01 et gamma = 10. Pour une même paire de vecteurs distincts, quelles affirmations sont correctes ? (3 réponses)

- A. Un gamma très grand peut augmenter le risque de surapprentissage.
- B. Le plus grand gamma améliore forcément l'exactitude en test.
- C. Le noyau avec gamma = 10 a une zone d'influence plus étroite.
- D. Le noyau avec gamma = 10 donne une similarité plus faible.


### Transformers


**NLP-DS14** (3 bonnes réponses) : Quelles associations modèle–architecture sont correctes ? (3 réponses)

- A. T5 — encodeur–décodeur.
- B. SBERT — modèle récurrent à décodeur seul.
- C. GPT — décodeur seul.
- D. BERT — encodeur seul.


**NLP-DS15** (3 bonnes réponses) : Quelles affirmations sur les composants d'un Transformer sont correctes ? (3 réponses)

- A. Les connexions résiduelles peuvent faciliter la circulation du gradient.
- B. La multi-head attention utilise plusieurs projections d'attention apprises.
- C. La normalisation de couche (LayerNorm) est un algorithme de recherche de documents.
- D. L'information de position aide à représenter l'ordre de la séquence.


**NLP-DS16** (1 bonne réponse) : Quelle affirmation sur le pré-entraînement standard de BERT est correcte ? (1 réponse)

- A. Le masked language modeling utilise le contexte environnant pour prédire les tokens masqués.
- B. BERT produit directement des embeddings de phrases optimisés pour le cosinus, sans aucune adaptation.
- C. Le BERT original a été pré-entraîné uniquement sur des données de sentiment étiquetées.
- D. BERT est entraîné exclusivement à prédire le token suivant, de façon autorégressive.


**NLP-DS45** (2 bonnes réponses) : Dans la scaled dot-product attention, A = softmax(QKᵀ/√d_k) et sortie = AV. Quelles affirmations sont correctes ? (2 réponses)

- A. Les requêtes et les clés déterminent les scores de compatibilité.
- B. Les valeurs apportent l'information agrégée dans la sortie.
- C. Le facteur d'échelle est égal au nombre de documents.
- D. Le softmax est appliqué à V pour déterminer les scores de compatibilité.


**NLP-DS46** (2 bonnes réponses) : Un token porte son attention sur trois vecteurs valeurs v₁ = (2,0), v₂ = (0,2), v₃ = (2,2), avec les poids (0,5 ; 0,25 ; 0,25). Quelles affirmations sont correctes ? (2 réponses)

- A. Les poids somment à 1.
- B. Le vecteur de sortie vaut (1,5 ; 1).
- C. La sortie est la moyenne arithmétique non pondérée des valeurs.
- D. Le plus grand poids d'attention suffit à prouver une interprétation linguistique correcte.


**NLP-DS47** (2 bonnes réponses) : Un Transformer traite 10 tokens avec 8 têtes d'attention, chacune renvoyant 64 features par token. Avant la projection de sortie, quelles affirmations sont correctes ? (2 réponses)

- A. Les têtes peuvent apprendre des relations contextuelles différentes.
- B. Chaque tête doit être affectée manuellement à une relation grammaticale.
- C. La concaténation produit 512 features par token.
- D. La représentation concaténée a la forme (512, 10).


### IA générative & LLM


**NLP-DS18** (2 bonnes réponses) : Quelles affirmations distinguent le prompting du fine-tuning ? (2 réponses)

- A. Le fine-tuning adapte les paramètres pré-entraînés par un entraînement supplémentaire.
- B. Le few-shot prompting fournit des exemples dans le contexte d'entrée.
- C. Le few-shot prompting stocke définitivement les exemples dans les poids du modèle.
- D. Le zero-shot prompting met forcément à jour les poids du modèle.


**NLP-DS19** (3 bonnes réponses) : Lesquelles sont de vraies limites des modèles de NLP génératifs ? (3 réponses)

- A. Des fenêtres de contexte finies.
- B. Des hallucinations possibles.
- C. Une exactitude factuelle garantie sur des documents inédits.
- D. Des risques de biais et d'atteinte à la vie privée.


**NLP-DS50** (3 bonnes réponses) : Un résumé de compétences généré paraphrase correctement la référence, mais invente une compétence supplémentaire. Quelles conclusions d'évaluation sont valides ? (3 réponses)

- A. Un BERTScore élevé garantit l'exactitude factuelle de chaque compétence extraite.
- B. BLEU ou ROUGE peuvent pénaliser la paraphrase, car ils mesurent le recouvrement lexical.
- C. BERTScore peut aider à mesurer la similarité sémantique en contexte.
- D. Une validation par un expert ou une vérification de l'ancrage dans les sources peut détecter les compétences non fondées.


### RAG


**NLP-DS20** (2 bonnes réponses) : Quels composants peuvent être utilisés dans un système RAG ? (2 réponses)

- A. FAISS comme moteur de recherche de vecteurs denses.
- B. Le générateur doit être un modèle d'embedding à encodeur seul.
- C. Un réentraînement obligatoire du générateur pour chaque nouveau document.
- D. BM25 comme retriever creux (lexical).


**NLP-DS48** (3 bonnes réponses) : Un système RAG utilise un index de documents construit avec SBERT et un générateur. Quelles étapes sont appropriées quand on ajoute un nouveau document ? (3 réponses)

- A. Récupérer les chunks pertinents pour la requête et les fournir au générateur.
- B. Mettre à jour l'index interrogeable et les métadonnées associées.
- C. Découper et encoder le nouveau document avec le modèle d'embedding compatible.
- D. Réentraîner le générateur de zéro avant que le document puisse être retrouvé.


**NLP-DS49** (2 bonnes réponses) : Une application RAG passe le top-k de 3 à 50 chunks récupérés, alors que la fenêtre de contexte du générateur reste fixe. Quelles affirmations sont valides ? (2 réponses)

- A. Évaluer la recherche devient inutile tant que le générateur produit un texte fluide.
- B. Les 50 chunks tiennent forcément tous dans la fenêtre de contexte du générateur.
- C. Des chunks non pertinents peuvent ajouter du bruit et augmenter le coût de traitement.
- D. Récupérer plus de chunks peut améliorer la couverture des éléments de preuve.


### Code Python (TP)


**NLP-DS23** (2 bonnes réponses) : tokens = word_tokenize(text.lower()); clean = [w for w in tokens if w.isalpha() and w not in stops]. Quelles affirmations sont correctes ? (2 réponses)

- A. Le code conserve toujours la négation.
- B. Il effectue une lemmatisation contextuelle.
- C. Il supprime les tokens qui contiennent des chiffres.
- D. Il met en minuscules et découpe en mots.


**NLP-DS25** (2 bonnes réponses) : Soit TfidfVectorizer(ngram_range=(1, 2), min_df=2, max_features=3000). Quelles affirmations sont correctes ? (2 réponses)

- A. Les features présentes dans moins de deux documents sont exclues.
- B. Les termes qui n'apparaissent qu'une fois dans tout le corpus sont toujours conservés.
- C. Les unigrammes et les bigrammes peuvent devenir des features.
- D. La sortie a toujours exactement 3000 colonnes.


**NLP-DS28** (3 bonnes réponses) : Soit pad_sequences(seqs, maxlen=4, padding='post', truncating='pre') avec seqs = [[1,2],[3,4,5,6,7]]. Quelles affirmations sont correctes ? (3 réponses)

- A. La seconde séquence devient [4,5,6,7].
- B. Le tableau obtenu a la forme (2,4).
- C. La première séquence devient [1,2,0,0].
- D. La seconde séquence devient [3,4,5,6].


**NLP-DS29** (2 bonnes réponses) : Embedding(input_dim=10000, output_dim=128) est appliqué à des séquences d'entiers de forme (32, 200). Quelles affirmations sont correctes ? (2 réponses)

- A. 10000 fixe la taille du vocabulaire d'indices de tokens.
- B. 128 fixe la dimension des vecteurs d'embedding.
- C. Il renvoie par défaut des embeddings SBERT pré-entraînés.
- D. La forme de sortie est (32, 128).


**NLP-DS30** (3 bonnes réponses) : Modèle Keras d'entrée (batch, 200, 128) : LSTM(64, return_sequences=True) → Dropout(0.2) → LSTM(32) → Dense(1, activation='sigmoid'). Quelles affirmations sont correctes ? (3 réponses)

- A. Le Dropout supprime définitivement 20 % des paramètres du modèle.
- B. La dernière couche convient à une classification binaire.
- C. Le second LSTM renvoie 32 features par exemple.
- D. Le premier LSTM renvoie un vecteur de 64 features par pas de temps.


**NLP-DS31** (3 bonnes réponses) : Un classifieur a cinq classes mutuellement exclusives, des étiquettes entières de 0 à 4 et un encodeur LSTM. Quels choix de sortie et de perte sont appropriés ? (3 réponses)

- A. Sparse categorical cross-entropy avec les étiquettes entières telles quelles.
- B. Categorical cross-entropy si les étiquettes sont d'abord converties en one-hot et qu'on utilise un softmax à cinq unités.
- C. Dense(1, activation='sigmoid') avec une binary cross-entropy pour les cinq classes.
- D. Dense(5, activation='softmax').


### Évaluation & data leakage


**NLP-DS24** (3 bonnes réponses) : v = TfidfVectorizer(); X = v.fit_transform(all_texts); Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2). Quelles affirmations sont correctes ? (3 réponses)

- A. Le vocabulaire et l'IDF peuvent intégrer de l'information du jeu de test.
- B. Découper les textes bruts avant d'ajuster v évite cette fuite.
- C. Appliquer v.fit_transform sur le jeu de test est la bonne correction.
- D. Un Pipeline ajusté uniquement sur les données d'entraînement peut éviter cette fuite.


**NLP-DS26** (3 bonnes réponses) : Dans le TP BBC News, un classifieur dispose du titre, du contenu, du nom de fichier et de la catégorie. Quels choix de conception sont appropriés ? (3 réponses)

- A. Concaténer le titre et le contenu comme texte d'entrée.
- B. Inclure la vraie catégorie dans le texte d'entrée pour mieux généraliser.
- C. Exclure le nom de fichier, simple identifiant, sauf si son intérêt prédictif est justifié sans fuite.
- D. Utiliser la catégorie comme variable cible.


**NLP-DS27** (2 bonnes réponses) : Un classifieur de fake news évalué sur 100 articles donne TP = 30, FP = 10, FN = 20, TN = 40, la classe positive étant « fake ». Quelles affirmations sont correctes ? (2 réponses)

- A. La précision vaut 75 %.
- B. Le rappel vaut 75 %.
- C. L'accuracy vaut 70 %.
- D. Les faux négatifs sont des articles réels prédits comme faux.


**NLP-DS38** (2 bonnes réponses) : Un classifieur BBC est réglé avec GridSearchCV sur C et gamma. Quelle procédure est saine ? (2 réponses)

- A. Ajuster le vectoriseur dans chaque pli d'entraînement, grâce à un Pipeline.
- B. Utiliser le jeu de test final dans chaque pli d'entraînement.
- C. Choisir les paramètres par validation croisée sur le jeu d'entraînement.
- D. Choisir les hyperparamètres en regardant à répétition les scores du test final.


**NLP-DS39** (3 bonnes réponses) : Un classifieur de textes obtient 98 % d'exactitude en entraînement et 67 % en validation. Quelles actions sont raisonnables ? (3 réponses)

- A. Examiner le surapprentissage et les différences de distribution des données.
- B. Augmenter la complexité du modèle sans vérifier la performance en validation.
- C. Comparer les modèles sur des découpages identiques, avec des métriques adaptées.
- D. Régler la régularisation par validation ou validation croisée.


### Système de recommandation (projet)


**NLP-DS44** (3 bonnes réponses) : Un système de mise en correspondance de CV multilingue traite des textes en anglais et en français. Quels choix de conception sont raisonnables ? (3 réponses)

- A. Utiliser des embeddings SBERT avec une méthode séparée de recherche des plus proches voisins.
- B. Valider les correspondances par rapport à des jugements de pertinence humains.
- C. Comparer directement des embeddings issus de modèles sans rapport, puisque ce sont tous des vecteurs.
- D. Évaluer un modèle multilingue d'embeddings de phrases comme paraphrase-multilingual-MiniLM-L12-v2.


## Cours


### Fondamentaux & text mining


**NLP-C01** (3 bonnes réponses) : Associez correctement les niveaux d'analyse linguistique. (3 réponses)

- A. Morphologie : structure des mots et relations systématiques entre eux
- B. Phonologie : sens littéral des mots et des phrases
- C. Syntaxe : structure des phrases
- D. Pragmatique : différents usages du langage


**NLP-C02** (2 bonnes réponses) : Quelles affirmations sur le text mining et le NLP sont correctes ? (2 réponses)

- A. Le NLP est la méthodologie, le text mining fournit les techniques
- B. Le text mining est une méthodologie, le NLP fournit les techniques
- C. Le text mining utilise le NLP pour découvrir de la connaissance
- D. Text mining et NLP sont deux noms de la même discipline


### Prétraitement & vectorisation


**NLP-C03** (3 bonnes réponses) : Quelles affirmations sur les représentations vectorielles du texte sont correctes ? (3 réponses)

- A. Le Bag of Words compte les occurrences des mots
- B. TF-IDF capte le sens des mots grâce à leur rareté
- C. Word2Vec, GloVe et FastText donnent des vecteurs denses où les mots proches en sens sont proches
- D. Les embeddings contextuels distinguent « Java » le langage de « Java » l'île


### RNN & LSTM


**NLP-C04** (2 bonnes réponses) : Dans le réseau de neurones artificiel du cours (classification binaire), quelles activations utilise-t-on ? (2 réponses)

- A. Softmax à 10 sorties dans la couche cachée
- B. ReLU dans la couche cachée
- C. Tanh dans la couche de sortie
- D. Sigmoïde dans la couche de sortie


**NLP-C05** (2 bonnes réponses) : Quelles fonctions d'activation sont bornées ? (2 réponses)

- A. ReLU
- B. Sigmoïde
- C. Identité (linéaire)
- D. Tanh


**NLP-C06** (3 bonnes réponses) : Quelles solutions le cours propose-t-il contre le gradient évanescent (vanishing gradient) ? (3 réponses)

- A. Une bonne initialisation des poids
- B. Le gradient clipping (seuil maximal)
- C. Les Echo State Networks
- D. Les LSTM


### SVM


**NLP-C07** (2 bonnes réponses) : Quelles affirmations sur le découpage des données sont correctes ? (2 réponses)

- A. Le jeu de test peut servir à régler les hyperparamètres, une fois à la fin
- B. Le jeu de validation sert à régler les hyperparamètres et choisir le modèle
- C. L'échantillonnage stratifié garde la même répartition des classes
- D. Le jeu de validation sert à apprendre les poids, comme le jeu d'entraînement


**NLP-C09** (1 bonne réponse) : Quand choisir un noyau RBF (gaussien) pour un SVM ? (1 réponse)

- A. Uniquement quand les données sont linéairement séparables
- B. Quand on veut des probabilités calibrées directement
- C. Quand on n'a aucune connaissance préalable sur les données
- D. Quand le nombre de features dépasse le nombre d'exemples


**NLP-C10** (2 bonnes réponses) : Quels sont des inconvénients des SVM cités dans le cours ? (2 réponses)

- A. Inefficaces en haute dimension
- B. Lents à entraîner sur de très grands jeux de données
- C. Très gourmands en mémoire, car ils stockent tout le jeu d'entraînement
- D. Ne fournissent pas directement de probabilités


### Évaluation & data leakage


**NLP-C08** (2 bonnes réponses) : Exemple du cours (dépistage du cancer) : précision 100 %, rappel 33 %. Quelles affirmations sont correctes ? (2 réponses)

- A. F1 = (précision + rappel)/2 ≈ 0,665
- B. F1 = 2 × (1,00 × 0,33)/(1,00 + 0,33) ≈ 0,50
- C. Un F1 élevé est possible avec un seul des deux élevé
- D. Le F1 est la moyenne harmonique de la précision et du rappel


### Analyse sémantique & SBERT


**NLP-C11** (1 bonne réponse) : Pourquoi préférer la similarité cosinus à la distance euclidienne pour comparer des textes ? (1 réponse)

- A. Le cosinus est toujours positif, donc plus facile à interpréter
- B. La distance euclidienne ne fonctionne qu'en dimension 2 ou 3
- C. Le cosinus se lit directement comme une probabilité de similarité
- D. La direction (le sens) compte plus que la norme (nombre de mots)


**NLP-C12** (3 bonnes réponses) : Quelles sont des méthodes CLASSIQUES (statistiques) d'analyse sémantique ? (3 réponses)

- A. BERT (Transformer pré-entraîné)
- B. LSA (SVD)
- C. TF-IDF
- D. LDA (thèmes)


### Transformers


**NLP-C13** (2 bonnes réponses) : Quelles affirmations sur BERT et SBERT sont correctes ? (2 réponses)

- A. SBERT est un modèle décodeur qui génère des phrases similaires
- B. BERT est pré-entraîné en masquant des mots puis en les prédisant
- C. BERT lit le texte de gauche à droite uniquement, comme GPT-2
- D. Les embeddings BERT bruts ne sont pas optimisés pour le cosinus


**NLP-C14** (2 bonnes réponses) : Quelles sont des limites des Transformers citées dans le cours ? (2 réponses)

- A. Ils ne gèrent pas les dépendances à longue distance
- B. Ils reproduisent les biais de leurs données
- C. Ils ont un coût de calcul négligeable
- D. Ils peuvent halluciner


### Agents, RAG & multi-LLM


**NLP-C15** (2 bonnes réponses) : Comment fonctionne un agent ReAct ? (2 réponses)

- A. Il établit d'abord un plan complet, puis l'exécute sans le modifier
- B. Il alterne raisonnement et action (appel d'outil), puis observe
- C. Il répète ce cycle jusqu'à obtenir la réponse finale
- D. Il fait débattre plusieurs agents puis vote pour la réponse


**NLP-C16** (2 bonnes réponses) : Quelles sont les limites d'un agent Plan-Execute ? (2 réponses)

- A. Effectue beaucoup d'actions redondantes en boucle
- B. Moins flexible si quelque chose se passe mal
- C. Ne peut pas appeler d'outils externes pendant l'exécution
- D. Exige une bonne planification initiale


**NLP-C17** (3 bonnes réponses) : Quels éléments font partie des composants principaux d'un RAG selon le cours ? (3 réponses)

- A. Un encodeur de requête qui transforme la requête en vecteur
- B. Un réentraînement du LLM sur les documents à chaque requête
- C. Une augmentation du prompt (requête + segments récupérés)
- D. Un module de mise à jour (optionnel) des embeddings


**NLP-C18** (3 bonnes réponses) : Comment le cours propose-t-il d'évaluer un système RAG ? (3 réponses)

- A. Seule la fluidité de la réponse finale compte
- B. Étape 1 : évaluation par composant (retrieval, puis LLM)
- C. Étape 2 : évaluation de bout en bout (Quality Score)
- D. L'évaluation humaine reste la plus fiable


**NLP-C19** (2 bonnes réponses) : Quelle est la différence entre une chaîne LangChain et LangGraph ? (2 réponses)

- A. LangGraph est un modèle de langage spécialisé dans les graphes de données
- B. Une chaîne exécute ses étapes en séquence (sortie → entrée suivante)
- C. Une chaîne LangChain gère nativement des boucles et des états complexes
- D. LangGraph décrit des workflows en graphes (états, boucles, agents)


**NLP-C20** (2 bonnes réponses) : Distinguez multi-LLM, multi-agent et multimodal. (2 réponses)

- A. Un système multi-agents utilise forcément plusieurs LLM différents
- B. Multi-LLM : plusieurs modèles, un routeur choisit lequel utiliser
- C. Multimodal : plusieurs agents qui communiquent entre eux
- D. Multimodal : plusieurs types de données (texte, image, audio…)


**NLP-C21** (3 bonnes réponses) : Quelles stratégies de routage multi-LLM le cours présente-t-il ? (3 réponses)

- A. Routage selon la tâche (résumé, QA, code…)
- B. Routage aléatoire, pour répartir la charge
- C. Routage selon la complexité (simple → petit modèle)
- D. Routage selon le domaine ou la performance


**NLP-C22** (3 bonnes réponses) : Dans un workflow multi-agents typique, quels rôles trouve-t-on ? (3 réponses)

- A. Planner : définit les étapes
- B. Retriever : remplace le LLM par une base de données
- C. Executor : réalise la tâche
- D. Reviewer : évalue et valide le résultat


**NLP-C23** (3 bonnes réponses) : Associez chaque framework à son usage principal selon le cours. (3 réponses)

- A. CrewAI : collaboration basée sur les rôles
- B. AutoGen : communication entre agents (conversation)
- C. LlamaIndex AgentWorkflow : génération d'images
- D. LangGraph : workflows structurés (graphes, états)


### Système de recommandation (projet)


**NLP-C24** (2 bonnes réponses) : Projet : les scores de similarité par bloc sont 0,85, 0,78 et 0,40, avec des poids égaux. Quelles affirmations sont correctes ? (2 réponses)

- A. Le score est le maximum des trois, soit 0,85
- B. Score de couverture = (0,85 + 0,78 + 0,40)/3 ≈ 0,68
- C. La recommandation est « Data Scientist »
- D. La recommandation est « ML Engineer »


**NLP-C25** (2 bonnes réponses) : Quels formats de questions le questionnaire du projet peut-il contenir ? (2 réponses)

- A. Uniquement des questions fermées, de type oui/non
- B. Échelle de Likert (« niveau en Python de 1 à 5 »)
- C. Des enregistrements audio obligatoires de la voix
- D. Questions ouvertes décrivant ses expériences

