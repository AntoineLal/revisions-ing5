# NLP : corrigé commenté

> Chaque réponse est justifiée par une ou plusieurs **citations du support de cours** (fichier et page ou slide) pour que vous puissiez vérifier vous-même. « Hors support » signale une connaissance générale qui ne figure pas dans les supports : à vérifier avec plus de prudence.


## DS initiaux 2026


### Fondamentaux & text mining


#### NLP-DS01 : réponse **A, B**

Un CSV contient des identifiants d'articles, des catégories et des avis en texte libre. Quelles affirmations sont correctes ? (2 réponses)

- ✅ **A.** Le CSV est un conteneur structuré. (Vrai : lignes + colonnes = structure fixe.)
- ✅ **B.** Les avis peuvent rester du texte non structuré. (Vrai : la colonne de texte libre reste du texte non structuré.)
- ❌ **C.** Chaque avis a une structure sémantique fixe. (Faux : le texte libre n'a pas de schéma sémantique fixe.)
- ❌ **D.** La catégorie doit être extraite par tokenisation. (Faux : la catégorie est déjà une colonne, rien à extraire.)

**Explication.** Un CSV = conteneur structuré (lignes/colonnes) qui peut contenir du texte libre non structuré : « données structurées avec du contenu non structuré ».

**Sources :**
- « Ce sont des données structurées avec du contenu non structuré » : *NLP — Leçon 01 : Intro au NLP (PDF), p. 10*


#### NLP-DS02 : réponse **D**

Quelle tâche relève principalement de la compréhension du langage (NLU) plutôt que de la génération ? (1 réponse)

- ❌ **A.** Générer la traduction d'un paragraphe entier. (Faux : produire une traduction = génération.)
- ❌ **B.** Générer une réponse à l'e-mail d'un client mécontent. (Faux : rédiger une réponse = génération.)
- ❌ **C.** Rédiger une nouvelle description de produit. (Faux : écrire une description = génération.)
- ✅ **D.** Attribuer des étiquettes de sentiment à des avis. (Vrai : on interprète un texte et on lui attribue une étiquette.)

**Explication.** NLU = comprendre/interpréter un texte existant (classification, sentiment, extraction). NLG = produire du texte nouveau (traduction générée, réponse, description).

**Sources :**
- « C’est un algorithme probabiliste simple, couramment utilisé pour les tâches de classification de texte telles que l’analyse de sentiments » : *NLP — Leçon 02 : Processus du NLP (PDF), p. 16*


#### NLP-DS03 : réponse **B, C**

Dans Voyant Tools, un terme apparaît en grand dans Cirrus et présente un pic dans Trends. Que peut-on en conclure ? (2 réponses)

- ❌ **A.** Son sens a été désambiguïsé automatiquement par l'outil. (Faux : Voyant compte, il ne désambiguïse pas le sens.)
- ✅ **B.** Sa fréquence relative peut varier selon les documents ou les segments. (Vrai : Trends montre justement la variation de fréquence relative.)
- ✅ **C.** Il apparaît fréquemment avec les réglages actuels. (Vrai : grand dans Cirrus = fréquent avec les paramètres actuels.)
- ❌ **D.** C'est forcément le thème principal de tout le corpus. (Faux : fréquent ≠ thème principal (« forcément » est trop fort).)

**Explication.** Cirrus = nuage de mots (fréquence), Trends = fréquence relative par document/segment. Ce sont des mesures statistiques : elles ne disent rien du sens ni du thème principal (et dépendent des réglages, ex. liste de stopwords).

**Sources :**
- « Voyant is une plateforme web intégrant des méthodes de text mining et de visualisation basées sur le NLP. » : *NLP — Leçon 01 : Intro au NLP (PDF), p. 14*
- « TF-IDF does NOT understand or calculate the meaning of words. » : *NLP — Leçon 02 : Processus du NLP (PDF), p. 14*


### Prétraitement & vectorisation


#### NLP-DS04 : réponse **B, C**

Quelles affirmations sur la tokenisation et la normalisation sont correctes ? (2 réponses)

- ❌ **A.** La tokenisation en sous-mots exige que chaque token soit un mot complet. (Faux : la tokenisation en sous-mots découpe justement les mots (« un », « happi », « ness »).)
- ✅ **B.** Développer les contractions permet de garder une négation explicite. (Vrai : l'expansion des contractions fait apparaître « not ».)
- ✅ **C.** La lemmatisation peut ramener les formes fléchies à leur forme du dictionnaire. (Vrai : running/ran → run.)
- ❌ **D.** Le POS tagging attribue un score de sentiment à chaque token. (Faux : le POS tagging donne la catégorie grammaticale, pas un sentiment.)

**Explication.** « don't » → « do not » rend la négation explicite ; la lemmatisation ramène à la forme du dictionnaire.

**Sources :**
- « Expansion des contractions → ex. “don’t” → “do not” » : *NLP — Leçon 02 : Processus du NLP (PDF), p. 11*
- « Tokens: [“un”, “happi”, “ness”] » : *NLP — Leçon 02 : Processus du NLP (PDF), p. 9*
- « l’étiquetage POS associe à chaque mot son rôle (nom, verbe, adjectif, etc.) » : *NLP — Leçon 02 : Processus du NLP (PDF), p. 10*


#### NLP-DS05 : réponse **A, D**

Quels choix de prétraitement peuvent supprimer une information utile dans des textes d'opinion ou techniques ? (2 réponses)

- ✅ **A.** Retirer « not » en tant que stopword. (Vrai : la négation est cruciale en analyse de sentiments.)
- ❌ **B.** Retirer toute la ponctuation, ce qui améliore toujours la classification de sentiment. (Faux : « toujours » — la ponctuation (« ! ») peut porter du sentiment.)
- ❌ **C.** Retirer des balises HTML redondantes qui ne contiennent aucune information. (Faux : retirer du balisage sans information ne perd rien d'utile.)
- ✅ **D.** Retirer tous les chiffres des noms de modèles de produits. (Vrai : les chiffres font partie de l'identifiant technique.)

**Explication.** Supprimer « not » inverse le sentiment ; supprimer les chiffres détruit des noms de modèles (iPhone 15 → iPhone). Le HTML redondant, lui, ne porte pas d'information.

**Sources :**
- « Supprimer les mots vides (stop words comme “le”, “et”, “un”) qui sont peu susceptibles d’être informatifs » : *NLP — Leçon 02 : Processus du NLP (PDF), p. 7*


#### NLP-DS06 : réponse **A, B**

Quelles affirmations sur les représentations de mots sont correctes ? (2 réponses)

- ✅ **A.** fastText utilise l'information des sous-mots (n-grammes de caractères). (Vrai.)
- ✅ **B.** GloVe utilise des statistiques globales de co-occurrence. (Vrai.)
- ❌ **C.** TF-IDF apprend directement les relations de synonymie. (Faux : TF-IDF ne capte aucun sens ni synonymie.)
- ❌ **D.** Word2Vec fournit un vecteur contextuel différent pour chaque occurrence d'un mot. (Faux : c'est BERT/SBERT qui sont contextuels ; Word2Vec = vecteur statique.)

**Explication.** fastText = n-grammes de caractères ; GloVe = statistiques globales de co-occurrence. Word2Vec donne UN vecteur fixe par mot (pas contextuel) ; TF-IDF est purement statistique.

**Sources :**
- « Extension de Word2Vec qui prend en compte les sous-mots (n-grams de caractères). » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 10*
- « Capture les statistiques globales de co-occurrence des mots dans un corpus » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 10*
- « Limite : un mot a toujours le même vecteur, quel que soit le contexte » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 10*


#### NLP-DS21 : réponse **B, C**

Soit un CountVectorizer à unigrammes avec le vocabulaire [dog, bites, man]. Que peut-on dire de « dog bites man » et « man bites dog » ? (2 réponses)

- ❌ **A.** Leur similarité cosinus en unigrammes vaut 0. (Faux : cosinus = 1 (vecteurs identiques).)
- ✅ **B.** Leurs rôles grammaticaux diffèrent malgré des vecteurs identiques. (Vrai.)
- ✅ **C.** Les deux donnent [1, 1, 1]. (Vrai.)
- ❌ **D.** Ajouter des bigrammes ne peut conserver aucun ordre local. (Faux : les bigrammes capturent l'ordre local.)

**Explication.** Le sac de mots ignore l'ordre : mêmes comptes → vecteurs identiques → cosinus = 1, alors que le sens diffère. Les bigrammes (« dog bites » vs « man bites ») réintroduisent un ordre local.

**Sources :**
- « Représente le texte par le nombre d’occurrences des mots – ignore l’ordre et le contexte. » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 5*


#### NLP-DS22 : réponse **B, C, D**

Avec TF = nombre d'occurrences / longueur du document et IDF = ln(N/df), un corpus compte 8 documents. Les termes x et y apparaissent chacun deux fois dans un document de 10 tokens ; df(x) = 2 et df(y) = 8. Quelles affirmations sont correctes ? (3 réponses)

- ❌ **A.** Les deux termes ont le même poids TF-IDF. (Faux : y est présent partout → poids nul.)
- ✅ **B.** IDF(y) = 0. (Vrai.)
- ✅ **C.** TF(x) = 0,2. (Vrai.)
- ✅ **D.** TF-IDF(x) = 0,2 × ln(4). (Vrai.)

**Explication.** TF(x)=TF(y)=2/10=0,2. IDF(x)=ln(8/2)=ln 4 ; IDF(y)=ln(8/8)=0. Donc TF-IDF(x)=0,2·ln4 ≈ 0,277 et TF-IDF(y)=0.

**Sources :**
- « Common words across many documents (like “the”, “and”, “is”) get lower IDF, reducing their overall weight. » : *NLP — Leçon 02 : Processus du NLP (PDF), p. 14*


### Analyse sémantique & SBERT


#### NLP-DS07 : réponse **B, D**

Quelles affirmations décrivent des approches linguistiques de l'analyse sémantique ? (2 réponses)

- ❌ **A.** Les règles syntaxiques nécessitent d'entraîner un Transformer. (Faux : les règles syntaxiques reposent sur la grammaire, pas sur l'apprentissage.)
- ✅ **B.** Les ontologies représentent explicitement des relations typées du domaine. (Vrai : relations nommées et porteuses de sens métier.)
- ❌ **C.** Les étiquettes POS sont des embeddings denses au niveau de la phrase. (Faux : un POS tag est une étiquette par mot, pas un embedding dense.)
- ✅ **D.** WordNet organise les mots en synsets. (Vrai.)

**Explication.** Méthodes linguistiques (sans DL) : WordNet (synsets), règles syntaxiques, ontologies (concepts + relations typées).

**Sources :**
- « Les mots y sont organisés en ensembles de synonymes appelés synsets » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 6*
- « C’est une approche basée sur la grammaire plutôt que sur l’apprentissage automatique. » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 6*
- « Une ontologie est une représentation structurée des connaissances d’un domaine sous forme de concepts et de relations entre eux. » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 7*


#### NLP-DS17 : réponse **A, C**

Quelles applications peuvent utiliser des embeddings SBERT comme représentation d'entrée ? (2 réponses)

- ✅ **A.** Le clustering sémantique. (Vrai.)
- ❌ **B.** La génération autorégressive de texte directement par SBERT, sans générateur. (Faux : SBERT est un encodeur.)
- ✅ **C.** La recommandation fondée sur la similarité. (Vrai.)
- ❌ **D.** SBERT attribue des étiquettes de classe supervisées sans aucun classifieur. (Faux : il faut un classifieur par-dessus.)

**Explication.** SBERT produit des vecteurs de phrases : recherche sémantique, clustering, recommandation par similarité. Il ne génère pas de texte et ne classe pas seul.

**Sources :**
- « Clustering sémantique » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 46*
- « Systèmes de recommandation » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 46*


#### NLP-DS40 : réponse **C**

Pour q = (1,0), a = (3,0), b = (0,2), c = (−2,0), quelles similarités cosinus sont correctes ? (1 réponse)

- ❌ **A.** cos(q,a) = 1, cos(q,b) = 1, cos(q,c) = 0. (Faux.)
- ❌ **B.** cos(q,a) = 3, cos(q,b) = 0, cos(q,c) = −2. (Faux : ce sont des produits scalaires, pas des cosinus.)
- ✅ **C.** cos(q,a) = 1, cos(q,b) = 0, cos(q,c) = −1. (Vrai.)
- ❌ **D.** cos(q,a) = −1, cos(q,b) = 0, cos(q,c) = 1. (Faux.)

**Explication.** Le cosinus ne dépend que de la direction : a même direction (1), b orthogonal (0), c opposé (−1). Il est toujours dans [−1, 1].

**Sources :**
- « la direction (le sens) importe davantage que la magnitude (le nombre de mots). » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 15*


#### NLP-DS41 : réponse **A, B, C**

Soit model = SentenceTransformer('all-MiniLM-L6-v2'). Quelles descriptions sont correctes ? (3 réponses)

- ✅ **A.** Il peut encoder des textes pour une recherche par similarité sans réentraînement spécifique. (Vrai.)
- ✅ **B.** Ses embeddings de phrases ont 384 dimensions. (Vrai.)
- ✅ **C.** Il charge un modèle léger et pré-entraîné d'embeddings de phrases, basé sur un Transformer. (Vrai.)
- ❌ **D.** Il initialise une architecture RAG complète avec un LLM générateur. (Faux.)

**Explication.** all-MiniLM-L6-v2 : modèle SBERT léger, pré-entraîné, vecteurs de 384 dimensions. Ce n'est qu'un encodeur.

**Sources :**
- « It encodes sentences and short paragraphs into embedding of 384-dimensions. » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 48*


#### NLP-DS42 : réponse **B, C**

Soit E = model.encode(texts, convert_to_tensor=True) pour 12 textes courts avec all-MiniLM-L6-v2. Quelles affirmations sont correctes ? (2 réponses)

- ❌ **A.** L'appel entraîne automatiquement un classifieur sur les 12 textes. (Faux.)
- ✅ **B.** L'argument demande une sortie sous forme de tenseur. (Vrai.)
- ✅ **C.** E a la forme (12, 384). (Vrai.)
- ❌ **D.** util.cos_sim(E, E) ne renvoie que 12 scores scalaires. (Faux : matrice 12×12.)

**Explication.** encode() = inférence seule. 12 textes × 384 dims. cos_sim(E,E) = matrice 12×12 (144 scores).

**Sources :**
- « embeddings = model.encode(sentences, convert_to_tensor=True) » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 48*


#### NLP-DS43 : réponse **A, D**

Un système de recherche sémantique donne un cosinus de 0,88 entre « Access is authorized » et « Access is not authorized ». Quelles conclusions sont valides ? (2 réponses)

- ✅ **A.** Des règles sensibles à la négation ou une vérification de contradiction peuvent améliorer les décisions. (Vrai.)
- ❌ **B.** La similarité cosinus est une probabilité d'implication calibrée entre 0 et 1, directement interprétable. (Faux.)
- ❌ **C.** Une forte similarité prouve que les deux phrases sont logiquement équivalentes. (Faux.)
- ✅ **D.** Un contexte commun peut donner une forte similarité malgré une contradiction. (Vrai.)

**Explication.** Les embeddings capturent la proximité thématique : deux phrases contradictoires mais lexicalement proches restent proches. Le cosinus n'est ni une probabilité ni une preuve d'équivalence.

**Sources :**
- « Elle indique à quel point deux textes sont proches en termes de sens, indépendamment de leur longueur. » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 15*


### RNN & LSTM


#### NLP-DS08 : réponse **B, C**

Quelles tâches sont compatibles avec une architecture récurrente many-to-one ? (2 réponses)

- ❌ **A.** Générer une traduction de longueur variable comme séquence de sortie. (Faux : séquence → séquence = many-to-many.)
- ✅ **B.** Attribuer un thème à un article de presse. (Vrai.)
- ✅ **C.** Prédire une seule étiquette de sentiment pour tout un avis. (Vrai (exemple du cours).)
- ❌ **D.** Attribuer une étiquette POS à chaque token d'entrée. (Faux : une sortie par token = many-to-many.)

**Explication.** Many-to-one : une séquence en entrée → une seule sortie (classification de document, sentiment).

**Sources :**
- « Plusieurs Inputs – Un Output Exemple : Analyse de sentiments » : *NLP — Leçon 03 : Réseaux de neurones récurrents (PDF), p. 59*


#### NLP-DS09 : réponse **B, C**

Quand on déroule un RNN standard sur des pas de temps supplémentaires, quelles affirmations sont vraies ? (2 réponses)

- ❌ **A.** Des séquences plus longues éliminent l'évanescence du gradient. (Faux : c'est l'inverse, plus long = plus de risque de vanishing.)
- ✅ **B.** Les paramètres récurrents sont partagés dans le temps. (Vrai.)
- ✅ **C.** L'état caché peut changer à chaque pas. (Vrai.)
- ❌ **D.** Le nombre de poids récurrents entraînables augmente à chaque pas. (Faux : le nombre de paramètres n'augmente jamais.)

**Explication.** Dérouler un RNN = copier le même réseau à chaque pas : mêmes poids/biais partagés, l'état caché évolue. Plus on déroule, plus le gradient risque de disparaître/exploser.

**Sources :**
- « les poids et les biais sont partagés entre toutes les entrées. » : *NLP — Leçon 03 : Réseaux de neurones récurrents (PDF), p. 111*
- « nous n’augmentons jamais le nombre de poids et de biais à entraîner. » : *NLP — Leçon 03 : Réseaux de neurones récurrents (PDF), p. 113*


#### NLP-DS10 : réponse **A**

Quelle affirmation distingue correctement les réseaux d'Elman et de Jordan ? (1 réponse)

- ✅ **A.** Elman renvoie l'état caché précédent ; Jordan renvoie une information de sortie. (Vrai.)
- ❌ **B.** Ce sont tous deux des Transformers à encodeur seul. (Faux : ce sont des RNN simples.)
- ❌ **C.** Aucun des deux n'utilise de mécanisme de mémoire récurrente. (Faux : tous deux ont une mémoire.)
- ❌ **D.** Elman renvoie une information de sortie ; Jordan renvoie seulement l'état caché. (Faux : c'est inversé.)

**Explication.** Elman : unités de contexte = copie de l'état caché h(t-1). Jordan : unité de mémoire alimentée par la sortie ŷ.

**Sources :**
- « utilise la sortie précédente comme entrée pour le calcul courant. » : *NLP — Leçon 03 : Réseaux de neurones récurrents (PDF), p. 137*
- « recevant comme entrée l’état caché précédent. » : *NLP — Leçon 03 : Réseaux de neurones récurrents (PDF), p. 138*


#### NLP-DS11 : réponse **A, C**

Quelles affirmations sur les portes d'un LSTM sont correctes ? (2 réponses)

- ✅ **A.** La porte d'oubli contrôle l'information conservée dans l'état de cellule. (Vrai.)
- ❌ **B.** La porte de sortie fixe directement le prochain token d'entrée. (Faux : la porte de sortie filtre h(t), elle ne choisit pas l'entrée suivante.)
- ✅ **C.** La porte d'entrée contrôle l'ajout de l'information candidate. (Vrai.)
- ❌ **D.** Les portes sont implémentées comme des poids TF-IDF. (Faux : ce sont des couches sigmoïdes apprises.)

**Explication.** Portes = sigmoïdes (0 à 1) : oubli (ce qu'on garde de c(t-1)), entrée (ce qu'on ajoute du candidat tanh), sortie (ce qu'on expose dans h(t)).

**Sources :**
- « il est décidé si la valve d’oubli doit être ouverte, fermée, ou partiellement ouverte. » : *NLP — Leçon 03 : Réseaux de neurones récurrents (PDF), p. 148*
- « où il est décidé si cette valeur sera effectivement transmise à la mémoire et dans quelle mesure. » : *NLP — Leçon 03 : Réseaux de neurones récurrents (PDF), p. 148*


#### NLP-DS32 : réponse **A, B, C**

Pour un RNN scalaire h(t) = ReLU(2x(t) + 0,5·h(t−1)), avec h(0) = 0 et les entrées x(1) = 1, x(2) = 0, x(3) = 1, quels résultats sont corrects ? (3 réponses)

- ✅ **A.** h(3) = 2,5. (Vrai.)
- ✅ **B.** h(1) = 2. (Vrai.)
- ✅ **C.** h(2) = 1. (Vrai.)
- ❌ **D.** h(2) = 0. (Faux : la mémoire h(1)=2 donne h(2)=1.)

**Explication.** h(1)=ReLU(2·1+0)=2 ; h(2)=ReLU(0+0,5·2)=1 ; h(3)=ReLU(2+0,5·1)=2,5.

**Sources :**
- « Elle transforme les valeurs d'entrée de manière linéaire si elles sont positives, et les réduit à zéro si elles sont négatives. » : *NLP — Leçon 03 : Réseaux de neurones récurrents (PDF), p. 25*


#### NLP-DS33 : réponse **B, C**

Dans une chaîne de gradient récurrente simplifiée, chaque dérivée locale vaut 0,5 sur quatre transitions. Quelles affirmations sont vraies ? (2 réponses)

- ❌ **A.** Remplacer chaque dérivée par 2 donne un produit de 8. (Faux : 2⁴ = 16.)
- ✅ **B.** Augmenter le nombre de ces transitions atténue le gradient. (Vrai.)
- ✅ **C.** Le produit des quatre dérivées vaut 1/16. (Vrai.)
- ❌ **D.** Le gradient clipping seul garantit de récupérer des gradients évanouis. (Faux : clipping = solution à l'explosion.)

**Explication.** 0,5⁴ = 1/16 ; plus de transitions → produit encore plus petit (vanishing). 2⁴ = 16 (pas 8). Le clipping limite les gradients qui EXPLOSENT, il ne répare pas ceux qui disparaissent.

**Sources :**
- « lorsqu’on multiplie un nombre par une petite valeur, la valeur décroît très vite. » : *NLP — Leçon 03 : Réseaux de neurones récurrents (PDF), p. 130*
- « imposer une limite maximale au gradient. » : *NLP — Leçon 03 : Réseaux de neurones récurrents (PDF), p. 133*


#### NLP-DS34 : réponse **A, C, D**

Pour une composante scalaire d'une cellule LSTM, c(t) = f·c(t−1) + i·g. On suppose c(t−1) = 0,8, f = 0,5, i = 0,5, g = 0,4. Quelles affirmations sont correctes ? (3 réponses)

- ✅ **A.** La nouvelle contribution vaut 0,2. (Vrai.)
- ❌ **B.** La porte de sortie doit valoir 0,6. (Faux : aucune information sur o(t).)
- ✅ **C.** L'état de cellule mis à jour vaut 0,6. (Vrai.)
- ✅ **D.** L'ancienne mémoire conservée vaut 0,4. (Vrai.)

**Explication.** Mémoire conservée f·c = 0,5·0,8 = 0,4 ; contribution nouvelle i·g = 0,5·0,4 = 0,2 ; c(t) = 0,6. La porte de sortie n'intervient pas dans c(t).

**Sources :**
- « Si la valve est ouverte, la mémoire circule librement de ct-1 à ct. » : *NLP — Leçon 03 : Réseaux de neurones récurrents (PDF), p. 145*


### SVM


#### NLP-DS12 : réponse **B, C**

Pour un SVM entraîné sur des vecteurs de textes étiquetés, quelles affirmations sont correctes ? (2 réponses)

- ❌ **A.** Un noyau linéaire exige que les documents d'origine soient ordonnés linéairement par longueur. (Faux : « linéaire » concerne la frontière dans l'espace des features, pas la longueur des documents.)
- ✅ **B.** Les vecteurs de support influencent la frontière de décision. (Vrai.)
- ✅ **C.** Un SVM à marge souple peut tolérer des violations de la marge. (Vrai (C règle la pénalité des violations).)
- ❌ **D.** Le classifieur doit utiliser des embeddings denses plutôt que des features creuses. (Faux : le SVM marche très bien sur des vecteurs épars (BoW, TF-IDF).)

**Explication.** Les vecteurs de support fixent la position de l'hyperplan. La marge souple (paramètre C) autorise des erreurs/violations.

**Sources :**
- « Les vecteurs de support sont les points de données les plus proches de l’hyperplan dans chacune des classes et qui influencent la position ainsi que l’orientation de cet hyperplan. » : *NLP — Leçon 04 : SVM pour le NLP (PDF), p. 26*


#### NLP-DS13 : réponse **C, D**

Quelles propriétés expliquent pourquoi les SVM linéaires sont utiles pour la classification de textes ? (2 réponses)

- ❌ **A.** Ils résolvent intrinsèquement l'ambiguïté du sens des mots. (Faux.)
- ❌ **B.** Ils génèrent automatiquement des explications en langage naturel. (Faux : un SVM ne génère pas de texte.)
- ✅ **C.** Ils peuvent travailler sur des vecteurs creux de haute dimension. (Vrai.)
- ✅ **D.** Ils apprennent une frontière de décision discriminante. (Vrai.)

**Explication.** Le texte vectorisé (BoW/TF-IDF) est de très grande dimension et épars : cas idéal pour un SVM, qui apprend une frontière discriminante (hyperplan).

**Sources :**
- « ils sont conçus pour gérer efficacement les données à haute dimension et éparses. » : *NLP — Leçon 04 : SVM pour le NLP (PDF), p. 52*


#### NLP-DS35 : réponse **A**

Pour un SVM linéaire avec f(x) = 2x₁ − x₂ − 1, on classe selon le signe de f(x). Quelle affirmation est vraie ? (1 réponse)

- ✅ **A.** Le point (1,1) est sur la frontière de décision. (Vrai.)
- ❌ **B.** Le point (2,1) est classé du côté négatif. (Faux : f=2 → positif.)
- ❌ **C.** Le point (0,1) est classé du côté positif. (Faux : f=−2 → négatif.)
- ❌ **D.** La frontière de décision est la droite f(x) = 1. (Faux : f(x)=±1 sont les hyperplans des vecteurs de support.)

**Explication.** f(1,1)=2−1−1=0 → frontière. f(2,1)=2>0 → positif. f(0,1)=−2<0 → négatif. Frontière : f(x)=0 (±1 = marges).

**Sources :**
- « f(x)=0, nous sommes sur la frontière de décision » : *NLP — Leçon 04 : SVM pour le NLP (PDF), p. 32*


#### NLP-DS36 : réponse **A, B, D**

Soit SVC(kernel='rbf', C=10, gamma=0.5). Quelles affirmations sont correctes ? (3 réponses)

- ✅ **A.** C contrôle la pénalité des violations de la marge. (Vrai.)
- ✅ **B.** Le noyau RBF permet des frontières non linéaires dans l'espace d'origine. (Vrai.)
- ❌ **C.** Augmenter gamma augmente la largeur sigma de la gaussienne. (Faux : γ ↑ ⇒ σ ↓.)
- ✅ **D.** gamma contrôle l'influence spatiale des points d'entraînement. (Vrai.)

**Explication.** RBF : K(x,x')=exp(−γ‖x−x'‖²), γ = 1/(2σ²). γ ↑ ⇒ σ ↓ (cloche plus étroite, influence plus locale). C ↑ = violations plus pénalisées (marge plus dure).

**Sources :**
- « La circonférence augmente lorsque σ augmente et diminue lorsque σ diminue. » : *NLP — Leçon 04 : SVM pour le NLP (PDF), p. 46*


#### NLP-DS37 : réponse **A, C, D**

Deux noyaux RBF utilisent gamma = 0,01 et gamma = 10. Pour une même paire de vecteurs distincts, quelles affirmations sont correctes ? (3 réponses)

- ✅ **A.** Un gamma très grand peut augmenter le risque de surapprentissage. (Vrai.)
- ❌ **B.** Le plus grand gamma améliore forcément l'exactitude en test. (Faux : « forcément ».)
- ✅ **C.** Le noyau avec gamma = 10 a une zone d'influence plus étroite. (Vrai.)
- ✅ **D.** Le noyau avec gamma = 10 donne une similarité plus faible. (Vrai.)

**Explication.** exp(−10·d²) < exp(−0,01·d²) pour d>0 : similarité plus faible, influence plus locale, frontière plus « collante » → surapprentissage.

**Sources :**
- « Lorsque le point est proche du point de repère, le noyau converge vers la valeur 1 » : *NLP — Leçon 04 : SVM pour le NLP (PDF), p. 45*


### Transformers


#### NLP-DS14 : réponse **A, C, D**

Quelles associations modèle–architecture sont correctes ? (3 réponses)

- ✅ **A.** T5 — encodeur–décodeur. (Vrai.)
- ❌ **B.** SBERT — modèle récurrent à décodeur seul. (Faux : SBERT est un encodeur Transformer, ni récurrent ni décodeur.)
- ✅ **C.** GPT — décodeur seul. (Vrai.)
- ✅ **D.** BERT — encodeur seul. (Vrai.)

**Explication.** BERT = encoder-only (compréhension), GPT = decoder-only (génération), T5 = encoder-decoder (texte→texte). SBERT = BERT (encodeur) affiné pour les embeddings de phrases.

**Sources :**
- « Adapté aux tâches d’entrée/sortie, telles que la traduction » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 25*
- « SBERT adapte les encodeurs basés sur les Transformers pour produire des embeddings de phrases » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 46*


#### NLP-DS15 : réponse **A, B, D**

Quelles affirmations sur les composants d'un Transformer sont correctes ? (3 réponses)

- ✅ **A.** Les connexions résiduelles peuvent faciliter la circulation du gradient. (Vrai.)
- ✅ **B.** La multi-head attention utilise plusieurs projections d'attention apprises. (Vrai : chaque tête a ses propres projections Q, K, V.)
- ❌ **C.** La normalisation de couche (LayerNorm) est un algorithme de recherche de documents. (Faux : la LayerNorm stabilise l'entraînement.)
- ✅ **D.** L'information de position aide à représenter l'ordre de la séquence. (Vrai : l'attention seule n'encode pas l'ordre.)

**Explication.** Couche Transformer : encodage positionnel, multi-head attention, connexions résiduelles, layer norm, FFN.

**Sources :**
- « Aident à préserver les informations et à améliorer la propagation des gradients pendant l’entraînement. » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 30*
- « Permettent au modèle de prendre en compte l’ordre des tokens » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 30*


#### NLP-DS16 : réponse **A**

Quelle affirmation sur le pré-entraînement standard de BERT est correcte ? (1 réponse)

- ✅ **A.** Le masked language modeling utilise le contexte environnant pour prédire les tokens masqués. (Vrai.)
- ❌ **B.** BERT produit directement des embeddings de phrases optimisés pour le cosinus, sans aucune adaptation. (Faux : c'est la raison d'être de SBERT.)
- ❌ **C.** Le BERT original a été pré-entraîné uniquement sur des données de sentiment étiquetées. (Faux : corpus non étiquetés (BooksCorpus, Wikipedia).)
- ❌ **D.** BERT est entraîné exclusivement à prédire le token suivant, de façon autorégressive. (Faux : ça c'est GPT.)

**Explication.** BERT : pré-entraînement non supervisé, bidirectionnel, par MLM (+ NSP). Pour la similarité cosinus il faut SBERT.

**Sources :**
- « Masquer des mots et les prédire » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 45*
- « Les embeddings de BERT standard ne sont pas nécessairement optimisés pour la similarité sémantique basée sur le cosinus. » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 45*


#### NLP-DS45 : réponse **A, B**

Dans la scaled dot-product attention, A = softmax(QKᵀ/√d_k) et sortie = AV. Quelles affirmations sont correctes ? (2 réponses)

- ✅ **A.** Les requêtes et les clés déterminent les scores de compatibilité. (Vrai.)
- ✅ **B.** Les valeurs apportent l'information agrégée dans la sortie. (Vrai.)
- ❌ **C.** Le facteur d'échelle est égal au nombre de documents. (Faux : √d_k = racine de la dimension des Keys.)
- ❌ **D.** Le softmax est appliqué à V pour déterminer les scores de compatibilité. (Faux : softmax sur QKᵀ/√d_k.)

**Explication.** Scores = QKᵀ (compatibilité), divisés par √d_k (dimension des clés), softmax sur les scores, puis moyenne pondérée des V.

**Sources :**
- « Valeur (Value): contient l’information à transmettre. » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 33*
- « the dimension (number of features) of each Key vector (K) » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 36*


#### NLP-DS46 : réponse **A, B**

Un token porte son attention sur trois vecteurs valeurs v₁ = (2,0), v₂ = (0,2), v₃ = (2,2), avec les poids (0,5 ; 0,25 ; 0,25). Quelles affirmations sont correctes ? (2 réponses)

- ✅ **A.** Les poids somment à 1. (Vrai (softmax).)
- ✅ **B.** Le vecteur de sortie vaut (1,5 ; 1). (Vrai.)
- ❌ **C.** La sortie est la moyenne arithmétique non pondérée des valeurs. (Faux.)
- ❌ **D.** Le plus grand poids d'attention suffit à prouver une interprétation linguistique correcte. (Faux : le cours le dit explicitement.)

**Explication.** 0,5·(2,0) + 0,25·(0,2) + 0,25·(2,2) = (1,0)+(0,0,5)+(0,5,0,5) = (1,5 ; 1). Moyenne PONDÉRÉE (non pondérée = (4/3, 4/3)).

**Sources :**
- « Un poids d’attention élevé ne prouve pas, à lui seul, que le modèle a correctement identifié le référent d’un pronom. » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 36*


#### NLP-DS47 : réponse **A, C**

Un Transformer traite 10 tokens avec 8 têtes d'attention, chacune renvoyant 64 features par token. Avant la projection de sortie, quelles affirmations sont correctes ? (2 réponses)

- ✅ **A.** Les têtes peuvent apprendre des relations contextuelles différentes. (Vrai.)
- ❌ **B.** Chaque tête doit être affectée manuellement à une relation grammaticale. (Faux : appris automatiquement.)
- ✅ **C.** La concaténation produit 512 features par token. (Vrai.)
- ❌ **D.** La représentation concaténée a la forme (512, 10). (Faux : (10, 512).)

**Explication.** 8 × 64 = 512 features par token → forme (10, 512) (tokens en lignes). Les têtes apprennent seules leurs relations.

**Sources :**
- « Final context dimension = number of heads × dimension per head » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 40*
- « Chaque tête d’attention apprend une représentation différente » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 38*


### IA générative & LLM


#### NLP-DS18 : réponse **A, B**

Quelles affirmations distinguent le prompting du fine-tuning ? (2 réponses)

- ✅ **A.** Le fine-tuning adapte les paramètres pré-entraînés par un entraînement supplémentaire. (Vrai.)
- ✅ **B.** Le few-shot prompting fournit des exemples dans le contexte d'entrée. (Vrai.)
- ❌ **C.** Le few-shot prompting stocke définitivement les exemples dans les poids du modèle. (Faux : rien n'est stocké dans les poids.)
- ❌ **D.** Le zero-shot prompting met forcément à jour les poids du modèle. (Faux : aucun poids n'est modifié.)

**Explication.** Fine-tuning = on réentraîne (poids modifiés). Prompting (zero/few-shot) = exemples dans le contexte, poids inchangés.

**Sources :**
- « Adapting a pretrained model to perform a specific task using labelled examples. » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 21*
- « Performs new language tasks from the prompt without task- specific fine-tuning. » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 21*


#### NLP-DS19 : réponse **A, B, D**

Lesquelles sont de vraies limites des modèles de NLP génératifs ? (3 réponses)

- ✅ **A.** Des fenêtres de contexte finies. (Vrai.)
- ✅ **B.** Des hallucinations possibles. (Vrai.)
- ❌ **C.** Une exactitude factuelle garantie sur des documents inédits. (Faux : c'est justement ce qui n'est PAS garanti.)
- ✅ **D.** Des risques de biais et d'atteinte à la vie privée. (Vrai.)

**Explication.** Limites citées en cours : fenêtre de contexte, hallucinations, biais, sensibilité au prompt, coût.

**Sources :**
- « Peut halluciner des informations incorrectes. » : *NLP — Leçon 06 : Agents IA, RAG, routage multi-LLM (PDF), p. 4*
- « Mémoire limitée (fenêtre de contexte). » : *NLP — Leçon 06 : Agents IA, RAG, routage multi-LLM (PDF), p. 4*
- « les Transformers reproduisent les biais » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 42*


#### NLP-DS50 : réponse **B, C, D**

Un résumé de compétences généré paraphrase correctement la référence, mais invente une compétence supplémentaire. Quelles conclusions d'évaluation sont valides ? (3 réponses)

- ❌ **A.** Un BERTScore élevé garantit l'exactitude factuelle de chaque compétence extraite. (Faux : similarité ≠ exactitude factuelle.)
- ✅ **B.** BLEU ou ROUGE peuvent pénaliser la paraphrase, car ils mesurent le recouvrement lexical. (Vrai.)
- ✅ **C.** BERTScore peut aider à mesurer la similarité sémantique en contexte. (Vrai.)
- ✅ **D.** Une validation par un expert ou une vérification de l'ancrage dans les sources peut détecter les compétences non fondées. (Vrai.)

**Explication.** BLEU/ROUGE = recouvrement de n-grammes (pénalisent la paraphrase). BERTScore = similarité sémantique contextuelle (mais ne vérifie pas les faits). Une compétence inventée = hallucination → vérification humaine / ancrage dans les sources.

**Sources :**
- « Ils privilégient la fluidité plutôt que l'exactitude factuelle. » : *NLP — Leçon 06 : Agents IA, RAG, routage multi-LLM (PDF), p. 7*


### RAG


#### NLP-DS20 : réponse **A, D**

Quels composants peuvent être utilisés dans un système RAG ? (2 réponses)

- ✅ **A.** FAISS comme moteur de recherche de vecteurs denses. (Vrai.)
- ❌ **B.** Le générateur doit être un modèle d'embedding à encodeur seul. (Faux : le générateur génère, donc décodeur.)
- ❌ **C.** Un réentraînement obligatoire du générateur pour chaque nouveau document. (Faux : on met à jour l'index, pas le modèle.)
- ✅ **D.** BM25 comme retriever creux (lexical). (Vrai.)

**Explication.** Recherche dense (FAISS, Qdrant…) et/ou lexicale (BM25) ; le générateur est un LLM (souvent decoder-only) et n'est pas réentraîné.

**Sources :**
- « FAISS (library); pgvector and vector databases add updates and metadata filters. » : *Gen IA — Lecture 5 : RAG (PDF), p. 7*
- « A chunk scores high if it contains the question’s words, above all rare ones. » : *Gen IA — Lecture 5 : RAG (PDF), p. 8*


#### NLP-DS48 : réponse **A, B, C**

Un système RAG utilise un index de documents construit avec SBERT et un générateur. Quelles étapes sont appropriées quand on ajoute un nouveau document ? (3 réponses)

- ✅ **A.** Récupérer les chunks pertinents pour la requête et les fournir au générateur. (Vrai.)
- ✅ **B.** Mettre à jour l'index interrogeable et les métadonnées associées. (Vrai.)
- ✅ **C.** Découper et encoder le nouveau document avec le modèle d'embedding compatible. (Vrai.)
- ❌ **D.** Réentraîner le générateur de zéro avant que le document puisse être retrouvé. (Faux.)

**Explication.** Nouveau document → chunking → embeddings (MÊME modèle que l'index) → mise à jour de la base vectorielle ; ensuite le pipeline normal récupère les chunks. Le LLM n'est jamais réentraîné.

**Sources :**
- « Le module de mise à jour réexécute périodiquement ce pipeline » : *NLP — Leçon 06 : Agents IA, RAG, routage multi-LLM (PDF), p. 37*
- « Changing the index updates the answers without retraining the model. » : *Gen IA — Lecture 5 : RAG (PDF), p. 5*


#### NLP-DS49 : réponse **C, D**

Une application RAG passe le top-k de 3 à 50 chunks récupérés, alors que la fenêtre de contexte du générateur reste fixe. Quelles affirmations sont valides ? (2 réponses)

- ❌ **A.** Évaluer la recherche devient inutile tant que le générateur produit un texte fluide. (Faux.)
- ❌ **B.** Les 50 chunks tiennent forcément tous dans la fenêtre de contexte du générateur. (Faux : fenêtre fixe.)
- ✅ **C.** Des chunks non pertinents peuvent ajouter du bruit et augmenter le coût de traitement. (Vrai.)
- ✅ **D.** Récupérer plus de chunks peut améliorer la couverture des éléments de preuve. (Vrai.)

**Explication.** Compromis : plus de chunks = meilleur rappel possible, mais plus de bruit, de coût, et risque de dépasser la fenêtre.

**Sources :**
- « More passages is not always better: each extra passage is a possible distractor. » : *Gen IA — Lecture 5 : RAG (PDF), p. 10*


### Code Python (TP)


#### NLP-DS23 : réponse **C, D**

tokens = word_tokenize(text.lower()); clean = [w for w in tokens if w.isalpha() and w not in stops]. Quelles affirmations sont correctes ? (2 réponses)

- ❌ **A.** Le code conserve toujours la négation. (Faux : « not » est un stopword NLTK (et « n't » n'est pas alphabétique).)
- ❌ **B.** Il effectue une lemmatisation contextuelle. (Faux : aucun lemmatiseur.)
- ✅ **C.** Il supprime les tokens qui contiennent des chiffres. (Vrai : 'model3'.isalpha() == False.)
- ✅ **D.** Il met en minuscules et découpe en mots. (Vrai.)

**Explication.** lower() + word_tokenize = minuscules + tokenisation. isalpha() élimine tout token contenant chiffres/ponctuation. La liste de stopwords NLTK contient « not » → la négation peut disparaître. Aucune lemmatisation.

**Sources :**
- « Convertir tout le texte en minuscules » : *NLP — Leçon 02 : Processus du NLP (PDF), p. 7*


#### NLP-DS25 : réponse **A, C**

Soit TfidfVectorizer(ngram_range=(1, 2), min_df=2, max_features=3000). Quelles affirmations sont correctes ? (2 réponses)

- ✅ **A.** Les features présentes dans moins de deux documents sont exclues. (Vrai.)
- ❌ **B.** Les termes qui n'apparaissent qu'une fois dans tout le corpus sont toujours conservés. (Faux : un terme vu une seule fois est dans 1 document → exclu.)
- ✅ **C.** Les unigrammes et les bigrammes peuvent devenir des features. (Vrai.)
- ❌ **D.** La sortie a toujours exactement 3000 colonnes. (Faux : au plus 3000.)

**Explication.** min_df=2 : un terme doit apparaître dans ≥ 2 documents. ngram_range=(1,2) : unigrammes + bigrammes. max_features=3000 est un MAXIMUM (moins de colonnes si le vocabulaire est plus petit).

**Sources :**
- *Hors support de cours (connaissance générale / documentation officielle)* : Documentation scikit-learn (TfidfVectorizer : min_df, ngram_range, max_features)


#### NLP-DS28 : réponse **A, B, C**

Soit pad_sequences(seqs, maxlen=4, padding='post', truncating='pre') avec seqs = [[1,2],[3,4,5,6,7]]. Quelles affirmations sont correctes ? (3 réponses)

- ✅ **A.** La seconde séquence devient [4,5,6,7]. (Vrai.)
- ✅ **B.** Le tableau obtenu a la forme (2,4). (Vrai.)
- ✅ **C.** La première séquence devient [1,2,0,0]. (Vrai.)
- ❌ **D.** La seconde séquence devient [3,4,5,6]. (Faux : ce serait truncating='post'.)

**Explication.** padding='post' : zéros ajoutés à la fin → [1,2,0,0]. truncating='pre' : on coupe le début → [4,5,6,7]. 2 séquences × 4.

**Sources :**
- « Padding (uniformisation des séquences) » : *NLP — Leçon 03 : Réseaux de neurones récurrents (PDF), p. 150*


#### NLP-DS29 : réponse **A, B**

Embedding(input_dim=10000, output_dim=128) est appliqué à des séquences d'entiers de forme (32, 200). Quelles affirmations sont correctes ? (2 réponses)

- ✅ **A.** 10000 fixe la taille du vocabulaire d'indices de tokens. (Vrai.)
- ✅ **B.** 128 fixe la dimension des vecteurs d'embedding. (Vrai.)
- ❌ **C.** Il renvoie par défaut des embeddings SBERT pré-entraînés. (Faux : poids initialisés aléatoirement puis appris.)
- ❌ **D.** La forme de sortie est (32, 128). (Faux : (32, 200, 128).)

**Explication.** Couche Embedding = table apprise 10000×128. Chaque token → vecteur de 128 : sortie (32, 200, 128).

**Sources :**
- « Embedding (conversion en vecteurs denses) » : *NLP — Leçon 03 : Réseaux de neurones récurrents (PDF), p. 151*


#### NLP-DS30 : réponse **B, C, D**

Modèle Keras d'entrée (batch, 200, 128) : LSTM(64, return_sequences=True) → Dropout(0.2) → LSTM(32) → Dense(1, activation='sigmoid'). Quelles affirmations sont correctes ? (3 réponses)

- ❌ **A.** Le Dropout supprime définitivement 20 % des paramètres du modèle. (Faux : temporaire, à l'entraînement, et sur les activations.)
- ✅ **B.** La dernière couche convient à une classification binaire. (Vrai.)
- ✅ **C.** Le second LSTM renvoie 32 features par exemple. (Vrai.)
- ✅ **D.** Le premier LSTM renvoie un vecteur de 64 features par pas de temps. (Vrai.)

**Explication.** return_sequences=True → (batch, 200, 64). Le 2e LSTM (sans return_sequences) → (batch, 32). Dense(1, sigmoid) = probabilité binaire. Le dropout désactive aléatoirement des activations pendant l'entraînement seulement.

**Sources :**
- « units=1, # 1 neurone car classification binaire » : *NLP — Leçon 03 : Réseaux de neurones récurrents (PDF), p. 43*


#### NLP-DS31 : réponse **A, B, D**

Un classifieur a cinq classes mutuellement exclusives, des étiquettes entières de 0 à 4 et un encodeur LSTM. Quels choix de sortie et de perte sont appropriés ? (3 réponses)

- ✅ **A.** Sparse categorical cross-entropy avec les étiquettes entières telles quelles. (Vrai.)
- ✅ **B.** Categorical cross-entropy si les étiquettes sont d'abord converties en one-hot et qu'on utilise un softmax à cinq unités. (Vrai.)
- ❌ **C.** Dense(1, activation='sigmoid') avec une binary cross-entropy pour les cinq classes. (Faux : une sigmoïde unique = 2 classes.)
- ✅ **D.** Dense(5, activation='softmax'). (Vrai.)

**Explication.** Multiclasse exclusive → Dense(5, softmax). Labels entiers → sparse_categorical_crossentropy ; one-hot → categorical_crossentropy.

**Sources :**
- « Dense avec activation softmax pour la prédiction du mot suivant » : *NLP — Leçon 03 : Réseaux de neurones récurrents (PDF), p. 151*
- « Fonction de perte : categorical_crossentropy » : *NLP — Leçon 03 : Réseaux de neurones récurrents (PDF), p. 151*


### Évaluation & data leakage


#### NLP-DS24 : réponse **A, B, D**

v = TfidfVectorizer(); X = v.fit_transform(all_texts); Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2). Quelles affirmations sont correctes ? (3 réponses)

- ✅ **A.** Le vocabulaire et l'IDF peuvent intégrer de l'information du jeu de test. (Vrai.)
- ✅ **B.** Découper les textes bruts avant d'ajuster v évite cette fuite. (Vrai.)
- ❌ **C.** Appliquer v.fit_transform sur le jeu de test est la bonne correction. (Faux : sur le test on fait seulement transform().)
- ✅ **D.** Un Pipeline ajusté uniquement sur les données d'entraînement peut éviter cette fuite. (Vrai.)

**Explication.** Fit du vectoriseur sur TOUT le corpus = fuite de données (vocabulaire + IDF calculés avec le test). Correct : split d'abord, fit sur le train, transform sur le test (ou Pipeline).

**Sources :**
- « Cela évite de "fuir" des informations de test dans le processus d'entraînement » : *NLP — Leçon 04 : SVM pour le NLP (PDF), p. 10*


#### NLP-DS26 : réponse **A, C, D**

Dans le TP BBC News, un classifieur dispose du titre, du contenu, du nom de fichier et de la catégorie. Quels choix de conception sont appropriés ? (3 réponses)

- ✅ **A.** Concaténer le titre et le contenu comme texte d'entrée. (Vrai.)
- ❌ **B.** Inclure la vraie catégorie dans le texte d'entrée pour mieux généraliser. (Faux : data leakage (on donne la réponse au modèle).)
- ✅ **C.** Exclure le nom de fichier, simple identifiant, sauf si son intérêt prédictif est justifié sans fuite. (Vrai.)
- ✅ **D.** Utiliser la catégorie comme variable cible. (Vrai.)

**Explication.** La catégorie est la cible : la mettre dans X = fuite totale. Le nom de fichier est un identifiant (risque de fuite).

**Sources :**
- « Utilisez le SVM pour prédire la catégorie des actualités BBC. » : *NLP — Leçon 04 : SVM pour le NLP (PDF), p. 53*


#### NLP-DS27 : réponse **A, C**

Un classifieur de fake news évalué sur 100 articles donne TP = 30, FP = 10, FN = 20, TN = 40, la classe positive étant « fake ». Quelles affirmations sont correctes ? (2 réponses)

- ✅ **A.** La précision vaut 75 %. (Vrai.)
- ❌ **B.** Le rappel vaut 75 %. (Faux : 60 %.)
- ✅ **C.** L'accuracy vaut 70 %. (Vrai.)
- ❌ **D.** Les faux négatifs sont des articles réels prédits comme faux. (Faux : ça décrit les faux positifs.)

**Explication.** Précision = 30/(30+10) = 75 %. Rappel = 30/(30+20) = 60 %. Accuracy = (30+40)/100 = 70 %. FN = vrais faux articles (fake) prédits comme réels.

**Sources :**
- « Le taux de précision est le pourcentage de prédictions correctes pour un ensemble de données donné. » : *NLP — Leçon 04 : SVM pour le NLP (PDF), p. 14*
- « La précision est la proportion de prédictions correctes parmi les prédictions positives » : *NLP — Leçon 04 : SVM pour le NLP (PDF), p. 15*


#### NLP-DS38 : réponse **A, C**

Un classifieur BBC est réglé avec GridSearchCV sur C et gamma. Quelle procédure est saine ? (2 réponses)

- ✅ **A.** Ajuster le vectoriseur dans chaque pli d'entraînement, grâce à un Pipeline. (Vrai.)
- ❌ **B.** Utiliser le jeu de test final dans chaque pli d'entraînement. (Faux : fuite.)
- ✅ **C.** Choisir les paramètres par validation croisée sur le jeu d'entraînement. (Vrai.)
- ❌ **D.** Choisir les hyperparamètres en regardant à répétition les scores du test final. (Faux : on sur-ajuste au test.)

**Explication.** Le jeu de test ne sert qu'une fois, à la fin. Le réglage se fait par validation croisée sur le train, vectoriseur inclus dans le Pipeline.

**Sources :**
- « Jeu de validation : Employé pour ajuster les hyperparamètres et sélectionner le meilleur modèle » : *NLP — Leçon 04 : SVM pour le NLP (PDF), p. 11*


#### NLP-DS39 : réponse **A, C, D**

Un classifieur de textes obtient 98 % d'exactitude en entraînement et 67 % en validation. Quelles actions sont raisonnables ? (3 réponses)

- ✅ **A.** Examiner le surapprentissage et les différences de distribution des données. (Vrai.)
- ❌ **B.** Augmenter la complexité du modèle sans vérifier la performance en validation. (Faux : aggraverait le surapprentissage.)
- ✅ **C.** Comparer les modèles sur des découpages identiques, avec des métriques adaptées. (Vrai.)
- ✅ **D.** Régler la régularisation par validation ou validation croisée. (Vrai.)

**Explication.** Gros écart train/validation = surapprentissage (ou distributions différentes). On régularise, on compare proprement.

**Sources :**
- « il y a un risque de surajustement (overfitting) du modèle aux données d'entraînement » : *NLP — Leçon 04 : SVM pour le NLP (PDF), p. 9*


### Système de recommandation (projet)


#### NLP-DS44 : réponse **A, B, D**

Un système de mise en correspondance de CV multilingue traite des textes en anglais et en français. Quels choix de conception sont raisonnables ? (3 réponses)

- ✅ **A.** Utiliser des embeddings SBERT avec une méthode séparée de recherche des plus proches voisins. (Vrai : encodage SBERT + recherche des plus proches voisins.)
- ✅ **B.** Valider les correspondances par rapport à des jugements de pertinence humains. (Vrai.)
- ❌ **C.** Comparer directement des embeddings issus de modèles sans rapport, puisque ce sont tous des vecteurs. (Faux : espaces vectoriels non alignés.)
- ✅ **D.** Évaluer un modèle multilingue d'embeddings de phrases comme paraphrase-multilingual-MiniLM-L12-v2. (Vrai.)

**Explication.** Des vecteurs issus de deux modèles différents vivent dans des espaces différents : incomparables. Pour EN+FR, un modèle multilingue aligne les deux langues ; on valide avec des jugements humains.

**Sources :**
- « Les humains évaluent la pertinence, l'exactitude factuelle et l'alignement avec les sources. » : *NLP — Leçon 06 : Agents IA, RAG, routage multi-LLM (PDF), p. 39*


## Cours


### Fondamentaux & text mining


#### NLP-C01 : réponse **A, C, D**

Associez correctement les niveaux d'analyse linguistique. (3 réponses)

- ✅ **A.** Morphologie : structure des mots et relations systématiques entre eux (Vrai.)
- ❌ **B.** Phonologie : sens littéral des mots et des phrases (Faux : la phonologie étudie les sons ; le sens littéral relève de la sémantique.)
- ✅ **C.** Syntaxe : structure des phrases (Vrai.)
- ✅ **D.** Pragmatique : différents usages du langage (Vrai.)

**Explication.** Phonologie = sons ; morphologie = structure des mots ; syntaxe = structure des phrases ; sémantique = sens littéral ; pragmatique = usage en contexte.

**Sources :**
- « Morphologie : analyse la structure des mots et les relations systématiques entre eux. » : *NLP — Leçon 01 : Intro au NLP (PDF), p. 5*
- « Pragmatique : étudie les différents usages du langage. » : *NLP — Leçon 01 : Intro au NLP (PDF), p. 5*


#### NLP-C02 : réponse **B, C**

Quelles affirmations sur le text mining et le NLP sont correctes ? (2 réponses)

- ❌ **A.** Le NLP est la méthodologie, le text mining fournit les techniques (Faux : c'est inversé.)
- ✅ **B.** Le text mining est une méthodologie, le NLP fournit les techniques (Vrai.)
- ✅ **C.** Le text mining utilise le NLP pour découvrir de la connaissance (Vrai.)
- ❌ **D.** Text mining et NLP sont deux noms de la même discipline (Faux.)

**Explication.** Le text mining est la démarche d'analyse (knowledge discovery) ; le NLP fournit les techniques nécessaires.

**Sources :**
- « Text mining = méthodologie » : *NLP — Leçon 01 : Intro au NLP (PDF), p. 13*
- « NLP = techniques nécessaires pour le Text mining » : *NLP — Leçon 01 : Intro au NLP (PDF), p. 13*


### Prétraitement & vectorisation


#### NLP-C03 : réponse **A, C, D**

Quelles affirmations sur les représentations vectorielles du texte sont correctes ? (3 réponses)

- ✅ **A.** Le Bag of Words compte les occurrences des mots (Vrai.)
- ❌ **B.** TF-IDF capte le sens des mots grâce à leur rareté (Faux : TF-IDF est purement statistique, il ne comprend pas le sens.)
- ✅ **C.** Word2Vec, GloVe et FastText donnent des vecteurs denses où les mots proches en sens sont proches (Vrai.)
- ✅ **D.** Les embeddings contextuels distinguent « Java » le langage de « Java » l'île (Vrai.)

**Explication.** BoW et TF-IDF sont statistiques et creux ; Word2Vec, GloVe et FastText sont denses et statiques ; BERT, SBERT et GPT sont contextuels.

**Sources :**
- « Word2Vec, GloVe, FastText: apprennent des vecteurs denses où les mots similaires sont proches dans l’espace. » : *NLP — Leçon 02 : Processus du NLP (PDF), p. 12*
- « Example: “Java” (le langage de programmation) ≠ “Java” (l’île indonésienne). » : *NLP — Leçon 02 : Processus du NLP (PDF), p. 12*
- « TF-IDF does NOT understand or calculate the meaning of words. » : *NLP — Leçon 02 : Processus du NLP (PDF), p. 14*


### RNN & LSTM


#### NLP-C04 : réponse **B, D**

Dans le réseau de neurones artificiel du cours (classification binaire), quelles activations utilise-t-on ? (2 réponses)

- ❌ **A.** Softmax à 10 sorties dans la couche cachée (Faux.)
- ✅ **B.** ReLU dans la couche cachée (Vrai.)
- ❌ **C.** Tanh dans la couche de sortie (Faux : tanh donne des valeurs dans (−1, 1), pas une probabilité.)
- ✅ **D.** Sigmoïde dans la couche de sortie (Vrai.)

**Explication.** ReLU dans les couches cachées (convergence rapide) ; sigmoïde en sortie (probabilité de la classe positive). Le code Keras utilise Dense(6, relu, input_dim=11), puis une sortie Dense(1, sigmoid).

**Sources :**
- « Dans la couche cachée, nous appliquons la fonction Rectifier (ReLU). » : *NLP — Leçon 03 : Réseaux de neurones récurrents (PDF), p. 27*
- « Dans la couche de sortie, nous appliquons la fonction Sigmoïde. » : *NLP — Leçon 03 : Réseaux de neurones récurrents (PDF), p. 27*


#### NLP-C05 : réponse **B, D**

Quelles fonctions d'activation sont bornées ? (2 réponses)

- ❌ **A.** ReLU (Faux : max(0, z) n'a pas de borne supérieure.)
- ✅ **B.** Sigmoïde (Vrai : entre 0 et 1.)
- ❌ **C.** Identité (linéaire) (Faux.)
- ✅ **D.** Tanh (Vrai : entre −1 et 1.)

**Explication.** ReLU vaut max(0, z) et n'a pas de borne supérieure.

**Sources :**
- « Elle ressemble à la sigmoïde mais comprime les valeurs entre -1 et 1. » : *NLP — Leçon 03 : Réseaux de neurones récurrents (PDF), p. 26*


#### NLP-C06 : réponse **A, C, D**

Quelles solutions le cours propose-t-il contre le gradient évanescent (vanishing gradient) ? (3 réponses)

- ✅ **A.** Une bonne initialisation des poids (Vrai.)
- ❌ **B.** Le gradient clipping (seuil maximal) (Faux : le clipping traite l'EXPLOSION du gradient, pas son évanescence.)
- ✅ **C.** Les Echo State Networks (Vrai.)
- ✅ **D.** Les LSTM (Vrai.)

**Explication.** Contre l'explosion du gradient, on utilise le clipping (une limite maximale). Contre l'évanescence : l'initialisation, les ESN et les LSTM (idée clé : Wrec = 1).

**Sources :**
- « Echo State Networks » : *NLP — Leçon 03 : Réseaux de neurones récurrents (PDF), p. 133*


### SVM


#### NLP-C07 : réponse **B, C**

Quelles affirmations sur le découpage des données sont correctes ? (2 réponses)

- ❌ **A.** Le jeu de test peut servir à régler les hyperparamètres, une fois à la fin (Faux : c'est une fuite de données.)
- ✅ **B.** Le jeu de validation sert à régler les hyperparamètres et choisir le modèle (Vrai.)
- ✅ **C.** L'échantillonnage stratifié garde la même répartition des classes (Vrai (dans chaque sous-ensemble).)
- ❌ **D.** Le jeu de validation sert à apprendre les poids, comme le jeu d'entraînement (Faux : c'est le rôle du jeu d'entraînement.)

**Explication.** Train = apprendre ; validation = régler ; test = évaluer une seule fois, à la fin.

**Sources :**
- « Jeu de validation : Employé pour ajuster les hyperparamètres et sélectionner le meilleur modèle » : *NLP — Leçon 04 : SVM pour le NLP (PDF), p. 11*
- « L'échantillonnage stratifié garantit que la répartition des classes dans les ensembles » : *NLP — Leçon 04 : SVM pour le NLP (PDF), p. 12*


#### NLP-C09 : réponse **C**

Quand choisir un noyau RBF (gaussien) pour un SVM ? (1 réponse)

- ❌ **A.** Uniquement quand les données sont linéairement séparables (Faux : dans ce cas, un noyau linéaire suffit.)
- ❌ **B.** Quand on veut des probabilités calibrées directement (Faux : un SVM ne donne pas directement de probabilités.)
- ✅ **C.** Quand on n'a aucune connaissance préalable sur les données (Vrai.)
- ❌ **D.** Quand le nombre de features dépasse le nombre d'exemples (Faux : c'est plutôt le cas typique (texte) où un noyau linéaire suffit.)

**Explication.** RBF : K(x, l) = exp(−‖x − l‖²/(2σ²)), avec des points de repère (landmarks). C'est un choix par défaut polyvalent. Un SVM ne donne pas directement de probabilités.

**Sources :**
- « Il est employé lorsqu’il n’existe aucune connaissance préalable sur le jeu de données considéré. » : *NLP — Leçon 04 : SVM pour le NLP (PDF), p. 43*


#### NLP-C10 : réponse **B, D**

Quels sont des inconvénients des SVM cités dans le cours ? (2 réponses)

- ❌ **A.** Inefficaces en haute dimension (Faux : c'est un avantage.)
- ✅ **B.** Lents à entraîner sur de très grands jeux de données (Vrai.)
- ❌ **C.** Très gourmands en mémoire, car ils stockent tout le jeu d'entraînement (Faux : seuls les vecteurs de support sont utilisés.)
- ✅ **D.** Ne fournissent pas directement de probabilités (Vrai.)

**Explication.** Avantages : efficaces en haute dimension et économes en mémoire, car seuls les vecteurs de support comptent. Inconvénients : lenteur sur les gros volumes, pas de probabilités directes.

**Sources :**
- « fonctionne mieux sur de petits jeux de données, en raison de son temps d’entraînement élevé. » : *NLP — Leçon 04 : SVM pour le NLP (PDF), p. 49*
- « Le SVM ne fournit pas directement d’estimations de probabilité » : *NLP — Leçon 04 : SVM pour le NLP (PDF), p. 49*
- « ce qui la rend plus économe en mémoire. » : *NLP — Leçon 04 : SVM pour le NLP (PDF), p. 48*


### Évaluation & data leakage


#### NLP-C08 : réponse **B, D**

Exemple du cours (dépistage du cancer) : précision 100 %, rappel 33 %. Quelles affirmations sont correctes ? (2 réponses)

- ❌ **A.** F1 = (précision + rappel)/2 ≈ 0,665 (Faux : ce serait la moyenne arithmétique.)
- ✅ **B.** F1 = 2 × (1,00 × 0,33)/(1,00 + 0,33) ≈ 0,50 (Vrai.)
- ❌ **C.** Un F1 élevé est possible avec un seul des deux élevé (Faux : la moyenne harmonique pénalise le déséquilibre.)
- ✅ **D.** Le F1 est la moyenne harmonique de la précision et du rappel (Vrai.)

**Explication.** La moyenne harmonique pénalise le déséquilibre : il faut une précision ET un rappel élevés. Ici, le faible rappel signifie que de nombreux cancers sont manqués.

**Sources :**
- « F1 Score = 2 * (Precision * Recall) / (Precision + Recall) = 2 * (1.00* 0.33) / (1.00+ 0.33) ≈ 0.50 or 50% » : *NLP — Leçon 04 : SVM pour le NLP (PDF), p. 16*
- « Un classifieur obtiendra un bon score F1 uniquement si son rappel et sa précision sont élevés. » : *NLP — Leçon 04 : SVM pour le NLP (PDF), p. 15*


### Analyse sémantique & SBERT


#### NLP-C11 : réponse **D**

Pourquoi préférer la similarité cosinus à la distance euclidienne pour comparer des textes ? (1 réponse)

- ❌ **A.** Le cosinus est toujours positif, donc plus facile à interpréter (Faux : il est compris entre −1 et 1.)
- ❌ **B.** La distance euclidienne ne fonctionne qu'en dimension 2 ou 3 (Faux : elle se calcule dans toutes les dimensions.)
- ❌ **C.** Le cosinus se lit directement comme une probabilité de similarité (Faux.)
- ✅ **D.** La direction (le sens) compte plus que la norme (nombre de mots) (Vrai.)

**Explication.** Un document long et un document court sur le même sujet ont des vecteurs de même direction mais de normes différentes.

**Sources :**
- « la direction (le sens) importe davantage que la magnitude (le nombre de mots). » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 15*


#### NLP-C12 : réponse **B, C, D**

Quelles sont des méthodes CLASSIQUES (statistiques) d'analyse sémantique ? (3 réponses)

- ❌ **A.** BERT (Transformer pré-entraîné) (Faux : c'est une méthode neuronale contextuelle.)
- ✅ **B.** LSA (SVD) (Vrai.)
- ✅ **C.** TF-IDF (Vrai.)
- ✅ **D.** LDA (thèmes) (Vrai.)

**Explication.** Classiques : BoW, TF-IDF, LSA, LDA. Linguistiques : WordNet, règles syntaxiques, ontologies. Neuronales : Word2Vec, GloVe, fastText, puis BERT et SBERT (contextuels).

**Sources :**
- « Représente le texte par le nombre d’occurrences des mots – ignore l’ordre et le contexte. » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 5*


### Transformers


#### NLP-C13 : réponse **B, D**

Quelles affirmations sur BERT et SBERT sont correctes ? (2 réponses)

- ❌ **A.** SBERT est un modèle décodeur qui génère des phrases similaires (Faux : SBERT produit des embeddings de phrases.)
- ✅ **B.** BERT est pré-entraîné en masquant des mots puis en les prédisant (Vrai.)
- ❌ **C.** BERT lit le texte de gauche à droite uniquement, comme GPT-2 (Faux : BERT est bidirectionnel.)
- ✅ **D.** Les embeddings BERT bruts ne sont pas optimisés pour le cosinus (Vrai : d'où SBERT.)

**Explication.** SBERT adapte BERT (pooling, entraînement siamois) pour produire des embeddings de phrases comparables par cosinus.

**Sources :**
- « Masquer des mots et les prédire » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 45*
- « Les embeddings de BERT standard ne sont pas nécessairement optimisés pour la similarité sémantique basée sur le cosinus. » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 45*


#### NLP-C14 : réponse **B, D**

Quelles sont des limites des Transformers citées dans le cours ? (2 réponses)

- ❌ **A.** Ils ne gèrent pas les dépendances à longue distance (Faux : c'est justement leur force (attention).)
- ✅ **B.** Ils reproduisent les biais de leurs données (Vrai.)
- ❌ **C.** Ils ont un coût de calcul négligeable (Faux : le coût de calcul est une limite.)
- ✅ **D.** Ils peuvent halluciner (Vrai.)

**Explication.** Autres limites : coût de calcul, interprétabilité.

**Sources :**
- « les Transformers reproduisent les biais » : *NLP — Leçon 05 : Analyse sémantique et Transformers (PDF), p. 42*
- « Peut halluciner des informations incorrectes. » : *NLP — Leçon 06 : Agents IA, RAG, routage multi-LLM (PDF), p. 4*


### Agents, RAG & multi-LLM


#### NLP-C15 : réponse **B, C**

Comment fonctionne un agent ReAct ? (2 réponses)

- ❌ **A.** Il établit d'abord un plan complet, puis l'exécute sans le modifier (Faux : c'est Plan-Execute.)
- ✅ **B.** Il alterne raisonnement et action (appel d'outil), puis observe (Vrai.)
- ✅ **C.** Il répète ce cycle jusqu'à obtenir la réponse finale (Vrai.)
- ❌ **D.** Il fait débattre plusieurs agents puis vote pour la réponse (Faux : ce n'est pas ReAct.)

**Explication.** ReAct est flexible et adaptatif, mais peut être lent et boucler inutilement. Plan-Execute (planifier d'abord, sans replanification majeure) est structuré mais moins flexible.

**Sources :**
- « Un agent ReAct combine le raisonnement et l'action dans une boucle itérative. » : *NLP — Leçon 06 : Agents IA, RAG, routage multi-LLM (PDF), p. 18*


#### NLP-C16 : réponse **B, D**

Quelles sont les limites d'un agent Plan-Execute ? (2 réponses)

- ❌ **A.** Effectue beaucoup d'actions redondantes en boucle (Faux : c'est au contraire un point fort (moins d'actions redondantes).)
- ✅ **B.** Moins flexible si quelque chose se passe mal (Vrai.)
- ❌ **C.** Ne peut pas appeler d'outils externes pendant l'exécution (Faux.)
- ✅ **D.** Exige une bonne planification initiale (Vrai.)

**Explication.** Ses points forts : il est structuré, efficace pour les tâches bien définies, et fait moins d'actions redondantes.

**Sources :**
- « Moins flexible si quelque chose se passe mal. » : *NLP — Leçon 06 : Agents IA, RAG, routage multi-LLM (PDF), p. 21*
- « Nécessite une bonne planification initiale. » : *NLP — Leçon 06 : Agents IA, RAG, routage multi-LLM (PDF), p. 21*


#### NLP-C17 : réponse **A, C, D**

Quels éléments font partie des composants principaux d'un RAG selon le cours ? (3 réponses)

- ✅ **A.** Un encodeur de requête qui transforme la requête en vecteur (Vrai.)
- ❌ **B.** Un réentraînement du LLM sur les documents à chaque requête (Faux : le RAG évite justement de réentraîner le LLM.)
- ✅ **C.** Une augmentation du prompt (requête + segments récupérés) (Vrai.)
- ✅ **D.** Un module de mise à jour (optionnel) des embeddings (Vrai.)

**Explication.** Les composants : source de connaissances, chunking, modèle d'embedding, base vectorielle (Qdrant), encodeur de requête, retriever, augmentation du prompt, LLM générateur, module de mise à jour (optionnel).

**Sources :**
- « Transforme la requête de l'utilisateur en un vecteur afin de le comparer aux embeddings stockés. » : *NLP — Leçon 06 : Agents IA, RAG, routage multi-LLM (PDF), p. 33*
- « Requête de l'utilisateur + Segments récupérés (contexte) = Prompt augmenté » : *NLP — Leçon 06 : Agents IA, RAG, routage multi-LLM (PDF), p. 35*


#### NLP-C18 : réponse **B, C, D**

Comment le cours propose-t-il d'évaluer un système RAG ? (3 réponses)

- ❌ **A.** Seule la fluidité de la réponse finale compte (Faux : on évalue aussi le contexte récupéré, l'ancrage et la pertinence.)
- ✅ **B.** Étape 1 : évaluation par composant (retrieval, puis LLM) (Vrai.)
- ✅ **C.** Étape 2 : évaluation de bout en bout (Quality Score) (Vrai.)
- ✅ **D.** L'évaluation humaine reste la plus fiable (Vrai.)

**Explication.** Retrieval_Score : a-t-on récupéré le bon contexte ? Quality_Score : la réponse finale est-elle correcte, fondée sur les documents et pertinente ?

**Sources :**
- « ÉTAPE 1 : Évaluation par composant (tests unitaires) » : *NLP — Leçon 06 : Agents IA, RAG, routage multi-LLM (PDF), p. 40*
- « Il s'agit toujours de la méthode la plus fiable. » : *NLP — Leçon 06 : Agents IA, RAG, routage multi-LLM (PDF), p. 39*


#### NLP-C19 : réponse **B, D**

Quelle est la différence entre une chaîne LangChain et LangGraph ? (2 réponses)

- ❌ **A.** LangGraph est un modèle de langage spécialisé dans les graphes de données (Faux : c'est un framework.)
- ✅ **B.** Une chaîne exécute ses étapes en séquence (sortie → entrée suivante) (Vrai.)
- ❌ **C.** Une chaîne LangChain gère nativement des boucles et des états complexes (Faux : c'est justement l'apport de LangGraph.)
- ✅ **D.** LangGraph décrit des workflows en graphes (états, boucles, agents) (Vrai.)

**Explication.** LangGraph est construit au-dessus de LangChain : au lieu de pipelines linéaires, il offre des flux dynamiques et itératifs.

**Sources :**
- « Exécutées de manière séquentielle. » : *NLP — Leçon 06 : Agents IA, RAG, routage multi-LLM (PDF), p. 45*
- « Au lieu de pipelines linéaires, LangGraph permet des flux d'exécution dynamiques et itératifs. » : *NLP — Leçon 06 : Agents IA, RAG, routage multi-LLM (PDF), p. 46*


#### NLP-C20 : réponse **B, D**

Distinguez multi-LLM, multi-agent et multimodal. (2 réponses)

- ❌ **A.** Un système multi-agents utilise forcément plusieurs LLM différents (Faux : plusieurs agents peuvent partager un même LLM.)
- ✅ **B.** Multi-LLM : plusieurs modèles, un routeur choisit lequel utiliser (Vrai.)
- ❌ **C.** Multimodal : plusieurs agents qui communiquent entre eux (Faux : ça, c'est le multi-agents.)
- ✅ **D.** Multimodal : plusieurs types de données (texte, image, audio…) (Vrai.)

**Explication.** Ces trois concepts sont différents, même si les systèmes réels les combinent. En multi-agents, chaque agent a un rôle, des outils et un objectif.

**Sources :**
- « Plusieurs modèles disponibles. Le routeur décide lequel utiliser. » : *NLP — Leçon 06 : Agents IA, RAG, routage multi-LLM (PDF), p. 57*
- « Ces trois concepts sont différents. » : *NLP — Leçon 06 : Agents IA, RAG, routage multi-LLM (PDF), p. 57*


#### NLP-C21 : réponse **A, C, D**

Quelles stratégies de routage multi-LLM le cours présente-t-il ? (3 réponses)

- ✅ **A.** Routage selon la tâche (résumé, QA, code…) (Vrai.)
- ❌ **B.** Routage aléatoire, pour répartir la charge (Faux : le routage repose sur l'analyse de la requête.)
- ✅ **C.** Routage selon la complexité (simple → petit modèle) (Vrai.)
- ✅ **D.** Routage selon le domaine ou la performance (Vrai.)

**Explication.** Pipeline de routage : prompt → détection d'intention → extraction de features (longueur, complexité, domaine) → décision, avec fallback et contraintes de coût et de latence.

**Sources :**
- « Routage basé sur la tâche (Task-based routing) » : *NLP — Leçon 06 : Agents IA, RAG, routage multi-LLM (PDF), p. 59*
- « Routage basé sur la complexité (Complexity-based routing) » : *NLP — Leçon 06 : Agents IA, RAG, routage multi-LLM (PDF), p. 59*


#### NLP-C22 : réponse **A, C, D**

Dans un workflow multi-agents typique, quels rôles trouve-t-on ? (3 réponses)

- ✅ **A.** Planner : définit les étapes (Vrai.)
- ❌ **B.** Retriever : remplace le LLM par une base de données (Faux : ce n'est pas un rôle d'agent du workflow type.)
- ✅ **C.** Executor : réalise la tâche (Vrai.)
- ✅ **D.** Reviewer : évalue et valide le résultat (Vrai.)

**Explication.** Tous les systèmes multi-agents sont agentiques, mais un système agentique peut ne comporter qu'un seul agent.

**Sources :**
- « Un agent planificateur (Planner) définit les étapes nécessaires pour résoudre la tâche. » : *NLP — Leçon 06 : Agents IA, RAG, routage multi-LLM (PDF), p. 67*
- « Un agent évaluateur (Reviewer) évalue et valide le résultat afin de garantir sa qualité. » : *NLP — Leçon 06 : Agents IA, RAG, routage multi-LLM (PDF), p. 67*


#### NLP-C23 : réponse **A, B, D**

Associez chaque framework à son usage principal selon le cours. (3 réponses)

- ✅ **A.** CrewAI : collaboration basée sur les rôles (Vrai.)
- ✅ **B.** AutoGen : communication entre agents (conversation) (Vrai.)
- ❌ **C.** LlamaIndex AgentWorkflow : génération d'images (Faux : il sert au RAG et aux pipelines documentaires.)
- ✅ **D.** LangGraph : workflows structurés (graphes, états) (Vrai.)

**Explication.** AgentWorkflow (LlamaIndex) sert au RAG et aux pipelines documentaires.

**Sources :**
- « CrewAI pour la collaboration basée sur les rôles (équipe d'agents). » : *NLP — Leçon 06 : Agents IA, RAG, routage multi-LLM (PDF), p. 69*
- « LangGraph pour les workflows structurés (contrôle des graphes et des états). » : *NLP — Leçon 06 : Agents IA, RAG, routage multi-LLM (PDF), p. 69*


### Système de recommandation (projet)


#### NLP-C24 : réponse **B, D**

Projet : les scores de similarité par bloc sont 0,85, 0,78 et 0,40, avec des poids égaux. Quelles affirmations sont correctes ? (2 réponses)

- ❌ **A.** Le score est le maximum des trois, soit 0,85 (Faux : c'est une moyenne pondérée.)
- ✅ **B.** Score de couverture = (0,85 + 0,78 + 0,40)/3 ≈ 0,68 (Vrai.)
- ❌ **C.** La recommandation est « Data Scientist » (Faux : 0,68 < 0,7.)
- ✅ **D.** La recommandation est « ML Engineer » (Vrai (0,5 ≤ 0,68 < 0,7).)

**Explication.** Couverture = ΣWᵢSᵢ / ΣWᵢ. Seuils : ≥ 0,7 → Data Scientist ; entre 0,5 et 0,7 → ML Engineer ; < 0,5 → Entry-level Analyst.

**Sources :**
- « Si Coverage Score between 0.5 and 0.7 → “ML Engineer” » : *NLP — Énoncé du projet (PDF), p. 5*
- « Si Coverage Score ≥ 0.7 → “Data Scientist” » : *NLP — Énoncé du projet (PDF), p. 5*


#### NLP-C25 : réponse **B, D**

Quels formats de questions le questionnaire du projet peut-il contenir ? (2 réponses)

- ❌ **A.** Uniquement des questions fermées, de type oui/non (Faux : le questionnaire mélange plusieurs formats.)
- ✅ **B.** Échelle de Likert (« niveau en Python de 1 à 5 ») (Vrai.)
- ❌ **C.** Des enregistrements audio obligatoires de la voix (Faux.)
- ✅ **D.** Questions ouvertes décrivant ses expériences (Vrai.)

**Explication.** Le questionnaire mélange échelles de Likert, questions ouvertes ou guidées et QCM. Les réponses libres sont encodées par SBERT puis comparées aux référentiels de compétences.

**Sources :**
- « Échelle de Likert (ex. : “Évaluez votre niveau en Python de 1 à 5”). » : *NLP — Énoncé du projet (PDF), p. 3*

