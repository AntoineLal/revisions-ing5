# Deep Learning : QCM (40 questions)

> Les réponses, explications et citations sont dans [corrige.md](corrige.md). Version interactive : le site de quiz du dépôt (voir le README).


## Cours


### Introduction & histoire


**DL-01** (3 bonnes réponses) : Quels facteurs expliquent l'essor récent du deep learning selon le cours ? (3 réponses)

- A. Une grande quantité de données
- B. La fin du besoin de données étiquetées
- C. La puissance de calcul (CPU, GPU)
- D. La puissance des algorithmes


**DL-02** (1 bonne réponse) : Qu'ont démontré Minsky et Papert en 1969 ? (1 réponse)

- A. Que le perceptron pouvait apprendre n'importe quelle fonction logique
- B. Que la rétropropagation permettait d'entraîner des réseaux multicouches
- C. Que le perceptron ne résout pas les problèmes non linéairement séparables
- D. Que des réseaux récurrents pouvaient servir de mémoire associative


**DL-03** (1 bonne réponse) : Sur quelle théorie Rosenblatt s'est-il appuyé pour le perceptron (1957) ? (1 réponse)

- A. La règle de Hebb : deux neurones excités ensemble renforcent leur lien
- B. La théorie de l'information de Shannon, sur la quantité d'information
- C. Le théorème de Bayes, qui met à jour une croyance avec les données
- D. La descente de gradient, qui ajuste les poids selon la pente de l'erreur


### Réseaux de neurones & entraînement


**DL-04** (2 bonnes réponses) : Quels sont les rôles des couches d'un perceptron multicouche ? (2 réponses)

- A. La couche d'entrée calcule la fonction de coût à partir de x
- B. Les couches cachées font des transformations non linéaires (poids, biais, activations)
- C. Les couches cachées mémorisent les exemples d'entraînement déjà vus
- D. La couche de sortie génère la prédiction finale ŷ


**DL-05** (2 bonnes réponses) : Quelle fonction de coût utiliser selon la tâche ? (2 réponses)

- A. MSE pour la régression
- B. MSE obligatoire pour la classification multiclasse
- C. Cross-entropy pour prédire un prix en euros
- D. Cross-entropy (LogLoss) pour la classification


**DL-06** (3 bonnes réponses) : Dans l'entraînement d'un réseau par descente de gradient, quelles affirmations sont correctes ? (3 réponses)

- A. La propagation avant va de la sortie vers l'entrée, pour calculer l'erreur
- B. On initialise les poids à de petites valeurs proches de 0, mais pas à 0
- C. La rétropropagation corrige chaque poids selon sa part dans l'erreur
- D. Une époque correspond à un passage complet du jeu d'entraînement


**DL-07** (2 bonnes réponses) : À propos du pas d'apprentissage α, quelles affirmations sont correctes ? (2 réponses)

- A. Un α élevé garantit d'atteindre plus vite le minimum global
- B. Un α faible ralentit la convergence
- C. α change la vitesse, mais jamais le point de convergence
- D. Un α élevé peut provoquer des oscillations autour des minima


**DL-08** (2 bonnes réponses) : Quelles techniques de régularisation sont décrites dans le cours ? (2 réponses)

- A. Le dropout : désactiver au hasard une part des neurones à l'entraînement
- B. Augmenter le pas d'apprentissage pour sortir des minima locaux
- C. Le weight decay : pénaliser la taille des poids dans la perte
- D. Ajouter des couches cachées pour que le réseau généralise mieux


**DL-09** (1 bonne réponse) : Mettre à jour les poids après CHAQUE observation plutôt qu'après un lot correspond à : (1 réponse)

- A. La descente de gradient par lot (batch)
- B. La descente de gradient par mini-lots
- C. La descente de gradient stochastique (SGD)
- D. La rétropropagation à travers le temps


### Perceptron, activations & coût


**DL-10** (1 bonne réponse) : Pour un perceptron z = w₁x₁ + w₂x₂ + b, où se trouve la frontière de décision ? (1 réponse)

- A. Là où z = 0
- B. Là où z = 1
- C. Là où σ(z) = 1
- D. Là où x₁ = x₂


**DL-11** (1 bonne réponse) : Quelle est la sortie approximative de la sigmoïde pour z = 1,4 ? (1 réponse)

- A. ≈ 50 %
- B. ≈ 10 %
- C. ≈ 99 %
- D. ≈ 80 %


**DL-12** (3 bonnes réponses) : Quelles affirmations sur les fonctions d'activation sont correctes ? (3 réponses)

- A. ReLU donne toujours une sortie comprise entre 0 et 1
- B. La sigmoïde donne une sortie dans (0,1) et son gradient peut disparaître
- C. Tanh donne une sortie dans (−1,1), centrée en 0
- D. ReLU est nulle pour z < 0 et peut produire des « neurones morts »


**DL-13** (2 bonnes réponses) : Pourquoi passe-t-on au logarithme de la vraisemblance (log-likelihood) ? (2 réponses)

- A. Le log rend la fonction de coût non convexe, donc plus expressive
- B. Un produit de nombreuses probabilités tend vers 0 (problème numérique)
- C. Le log transforme le produit en somme et conserve l'ordre
- D. Le log permet de se passer de la descente de gradient


**DL-14** (1 bonne réponse) : En descente de gradient, si la dérivée de la fonction de coût par rapport à w est NÉGATIVE, il faut : (1 réponse)

- A. Diminuer w
- B. Augmenter w
- C. Ne pas modifier w
- D. Réinitialiser w à 0


**DL-15** (1 bonne réponse) : Pourquoi la convexité de la fonction de coût est-elle importante pour la descente de gradient ? (1 réponse)

- A. Une fonction convexe a un seul minimum, que la descente peut atteindre
- B. Une fonction convexe a une dérivée constante, donc un pas fixe suffit
- C. La convexité garantit que chaque époque réduit l'erreur de test
- D. La convexité empêche à elle seule le surapprentissage du modèle


### CNN


**DL-16** (2 bonnes réponses) : Quelles affirmations sur la convolution 2D sont correctes ? (2 réponses)

- A. On fait glisser un kernel sur l'image : produit terme à terme, puis somme
- B. La convolution relie chaque pixel à tous les neurones de la couche suivante
- C. Une convolution augmente toujours la taille de l'image en sortie
- D. Le stride est le pas avec lequel on déplace la fenêtre


**DL-17** (1 bonne réponse) : Une image 32×32 est convoluée avec un filtre 5×5, sans padding, avec un stride de 1. Quelle est la taille de la sortie ? (1 réponse)

- A. 32×32
- B. 27×27
- C. 28×28
- D. 14×14


**DL-18** (1 bonne réponse) : Quel est le rôle du max pooling ? (1 réponse)

- A. Apprendre des filtres supplémentaires sur les cartes de caractéristiques
- B. Normaliser les activations de chaque fenêtre entre 0 et 1
- C. Remplacer la fonction d'activation par une fonction maximum
- D. Réduire la taille des cartes en gardant le maximum de chaque fenêtre


**DL-19** (2 bonnes réponses) : Pourquoi utiliser un CNN plutôt qu'un réseau entièrement connecté pour des images ? (2 réponses)

- A. Un CNN se passe de fonction de coût grâce à ses filtres appris
- B. Un réseau dense sur des pixels a un nombre de paramètres énorme
- C. Un CNN ne fonctionne que sur des images en niveaux de gris, pas en couleur
- D. Les filtres partagent leurs poids et exploitent la structure locale


### RNN & LSTM


**DL-20** (2 bonnes réponses) : Quelles affirmations décrivent le RNN standard ? (2 réponses)

- A. Il traite tous les mots d'une phrase en parallèle
- B. Il possède un état caché hₜ mis à jour à chaque pas de temps
- C. Ses gradients restent stables même sur de très longues séquences
- D. C'est une chaîne de modules (cellules) répétés


**DL-21** (1 bonne réponse) : Quelle nouveauté le LSTM introduit-il par rapport au RNN ? (1 réponse)

- A. La suppression de l'état caché, remplacé par une mémoire externe
- B. Le traitement de toute la séquence en parallèle grâce à l'attention
- C. Une couche de convolution appliquée à chaque pas de temps
- D. Un état de cellule cₜ, contrôlé par des portes, pour la mémoire longue


**DL-22** (3 bonnes réponses) : Associez correctement les portes du LSTM. (3 réponses)

- A. Porte d'oubli : pondère la mémoire passée cₜ₋₁
- B. Porte d'entrée : utilise, ignore ou module les nouvelles informations
- C. Porte de sortie : choisit le prochain mot du vocabulaire
- D. Porte de sortie : pondère la mise à jour de l'état caché hₜ


**DL-23** (1 bonne réponse) : Une porte d'oubli vaut fₜ = 0,9 sur une composante où cₜ₋₁ = 0,2. Quelle part de la mémoire passée est conservée ? (1 réponse)

- A. 0,9
- B. 0,18
- C. 1,1
- D. 0,02


**DL-24** (1 bonne réponse) : Dans le notebook LSTM, pourquoi applique-t-on du padding aux séquences ? (1 réponse)

- A. Pour que toutes les séquences aient la même longueur
- B. Pour supprimer les mots vides avant l'apprentissage
- C. Pour réserver de la place aux mots hors vocabulaire
- D. Pour marquer explicitement la fin de chaque phrase


**DL-25** (2 bonnes réponses) : Pourquoi transforme-t-on les indices de mots en vecteurs via une couche Embedding ? (2 réponses)

- A. Pour obtenir un vecteur one-hot de la taille du vocabulaire
- B. Les entiers eux-mêmes n'ont pas de sens mathématique
- C. Pour réduire le nombre de phrases du corpus d'entraînement
- D. Des mots similaires peuvent obtenir des vecteurs proches


**DL-26** (3 bonnes réponses) : Associez les architectures séquentielles à leurs exemples. (3 réponses)

- A. One-to-many : génération de texte
- B. Many-to-one : traduction de phrases
- C. Many-to-one : analyse de sentiment
- D. Many-to-many : traduction, sous-titrage


### Transformers & BERT


**DL-27** (1 bonne réponse) : Quel était le problème principal des architectures encodeur–décodeur à base de RNN ? (1 réponse)

- A. Tout le texte devait tenir dans un seul vecteur de taille fixe
- B. Elles n'avaient pas de décodeur, seulement un encodeur
- C. Elles traitaient tous les tokens en parallèle, sans ordre
- D. Elles ne pouvaient pas utiliser d'embeddings de mots


**DL-28** (1 bonne réponse) : Dans l'attention encodeur–décodeur (cross-attention), d'où viennent Q, K et V ? (1 réponse)

- A. Q, K et V de l'encodeur
- B. Q de l'encodeur ; K et V du décodeur
- C. Q, K et V du décodeur
- D. Q du décodeur ; K et V de l'encodeur


**DL-29** (1 bonne réponse) : Remettez dans l'ordre les étapes de la scaled dot-product attention. (1 réponse)

- A. Softmax → MatMul(Q,Kᵀ) → ÷√dₖ → MatMul avec V
- B. MatMul(Q,Kᵀ) → softmax → MatMul avec V → ÷√dₖ
- C. MatMul(Q,V) → ÷√dₖ → softmax → MatMul avec K
- D. MatMul(Q,Kᵀ) → ÷√dₖ → softmax → MatMul avec V


**DL-30** (3 bonnes réponses) : Quelles affirmations sur les Transformers sont correctes ? (3 réponses)

- A. Ils traitent les mots simultanément plutôt que séquentiellement
- B. Un « vecteur de contexte » unique est une composante centrale du Transformer
- C. La multi-head attention apprend plusieurs facteurs de décision indépendants
- D. Le positional encoding est indispensable car les tokens arrivent ensemble


**DL-31** (1 bonne réponse) : À quoi sert la Masked Multi-Head Attention du décodeur ? (1 réponse)

- A. Masquer 15 % des mots en entrée, comme dans le pré-entraînement de BERT
- B. Cacher au décodeur la phrase source pendant l'entraînement
- C. Empêcher chaque token de voir les positions futures
- D. Désactiver une partie des têtes pour régulariser le modèle


**DL-32** (3 bonnes réponses) : Quelles affirmations sur BERT sont correctes ? (3 réponses)

- A. Il est très bon en traduction automatique grâce à son décodeur
- B. C'est la partie encodeur d'un Transformer
- C. Il est pré-entraîné sur des mots masqués (15 %) et des phrases consécutives
- D. On l'adapte à une tâche par fine-tuning (NER, classification…)


**DL-33** (1 bonne réponse) : Avec Hugging Face, que fait AutoModel.from_pretrained('bert-base-cased') ? (1 réponse)

- A. Il crée automatiquement un BertModel pré-entraîné à partir du nom
- B. Il entraîne un BertModel à partir de zéro, avec des poids aléatoires
- C. Il charge le tokenizer associé au modèle « bert-base-cased »
- D. Il lance une pipeline d'analyse de sentiment avec BERT


### Projet UniMER / MELD


**DL-34** (2 bonnes réponses) : Dans MELD, la classe « neutral » représente environ 47 % des énoncés. Quelles conclusions sont correctes ? (2 réponses)

- A. L'exactitude reste la meilleure métrique sur des données déséquilibrées
- B. Prédire toujours « neutral » donne ≈ 47 % d'exactitude sans rien comprendre
- C. La macro-F1, qui donne le même poids à chaque classe, révèle ce biais
- D. Il faut rééquilibrer le jeu de test pour une évaluation honnête


**DL-35** (1 bonne réponse) : Une matrice W₀ de taille 3840×3840 est adaptée par LoRA de rang r = 64. Combien de paramètres sont entraînés pour cette matrice ? (1 réponse)

- A. 14 745 600 (d×k)
- B. 491 520 (r(d+k))
- C. 245 760 (r×d)
- D. 4 096 (r²)


**DL-36** (3 bonnes réponses) : À propos de LoRA dans le TP MELD, quelles affirmations sont correctes ? (3 réponses)

- A. Le modèle de base est gelé ; seules A et B sont entraînées
- B. Avec r = 8 et alpha = 16, l'échelle vaut alpha / r = 2
- C. LoRA réentraîne toutes les matrices, mais avec un pas plus petit
- D. B est initialisée à 0, donc au départ ΔW = 0


**DL-37** (2 bonnes réponses) : Que fait le pooling d'attention par prototypes de classe (UniMER) ? (2 réponses)

- A. Chaque classe a une tête d'attention pilotée par un prototype pₖ
- B. Il remplace le modèle de langue par un petit CNN plus rapide
- C. Si tous les prototypes sont identiques, les têtes restent différenciées
- D. Il évite que toutes les têtes regardent les mêmes tokens


**DL-38** (2 bonnes réponses) : Pondération par « nombre effectif d'exemples » : wₖ = (1−β)/(1−β^nₖ) avec β = 0,9999. Quelles affirmations sont correctes ? (2 réponses)

- A. Toutes les classes reçoivent le même poids, car β est proche de 1
- B. Les classes rares (peur, dégoût) reçoivent un poids plus élevé
- C. Cette pondération remplace la cross-entropy par une autre perte
- D. Une erreur sur « fear » coûte plus cher qu'une erreur sur « neutral »


**DL-39** (3 bonnes réponses) : Quelles précautions d'analyse sont soulignées dans le cours UniMER ? (3 réponses)

- A. Les petits effectifs de test rendent le F1 par classe très instable
- B. Un écart de 2 points sur une seule graine prouve qu'une méthode est meilleure
- C. Les moyennes sur plusieurs graines sont plus fiables que la meilleure graine
- D. Les méthodes antérieures n'ont pas été réentraînées dans les mêmes conditions


**DL-40** (1 bonne réponse) : Pourquoi l'ablation « sans captioning multimodal » fait-elle perdre 14,1 points sur AkaCE mais seulement 2,7 sur MELD ? (1 réponse)

- A. Parce que MELD ne contient pas de texte, seulement des vidéos
- B. Parce que les dialogues d'AkaCE sont bien plus longs que ceux de MELD
- C. Parce que le captioning est désactivé sur MELD dans l'article
- D. Parce qu'en akan le texte est limité : prosodie et visages en disent plus

