# Deep Learning : QCM (40 questions)

> Les réponses, explications et citations sont dans [corrige.md](corrige.md). Version interactive : le site de quiz du dépôt (voir le README).


## Cours


### Introduction & histoire


**DL-01** (3 bonnes réponses) : Quels facteurs expliquent l'essor récent du deep learning selon le cours ? (3 réponses)

- A. Une grande quantité de données
- B. La puissance de calcul (CPU, GPU)
- C. La puissance des algorithmes
- D. La disparition des fonctions de coût


**DL-02** (1 bonne réponse) : Qu'ont démontré Minsky et Papert en 1969 ? (1 réponse)

- A. Que le perceptron pouvait tout apprendre
- B. Que le perceptron n'était pas capable de représenter de nombreux problèmes importants (non linéairement séparables)
- C. L'invention de la rétropropagation
- D. L'invention des réseaux de Hopfield


**DL-03** (1 bonne réponse) : Sur quelle théorie Rosenblatt s'est-il appuyé pour le perceptron (1957) ? (1 réponse)

- A. La théorie de Hebb : deux neurones excités conjointement renforcent leur lien synaptique
- B. La théorie de l'information de Shannon
- C. Le théorème de Bayes
- D. La descente de gradient stochastique


### Réseaux de neurones & entraînement


**DL-04** (2 bonnes réponses) : Quels sont les rôles des couches d'un perceptron multicouche ? (2 réponses)

- A. Les couches cachées effectuent des transformations non linéaires via les poids, les biais et les fonctions d'activation
- B. La couche d'entrée calcule la fonction de coût
- C. La couche de sortie génère la prédiction finale y
- D. Les couches cachées stockent les données d'entraînement


**DL-05** (2 bonnes réponses) : Quelle fonction de coût utiliser selon la tâche ? (2 réponses)

- A. MSE pour la régression
- B. Cross-entropy (LogLoss) pour la classification binaire ou multiclasse
- C. MSE obligatoire pour la classification multiclasse
- D. Cross-entropy pour prédire un prix en euros


**DL-06** (3 bonnes réponses) : Dans l'entraînement d'un réseau par descente de gradient, quelles affirmations sont correctes ? (3 réponses)

- A. On initialise les poids à de petites valeurs proches de 0, mais pas à 0
- B. La propagation avant va de la sortie vers l'entrée
- C. La rétropropagation met à jour les poids selon leur responsabilité dans l'erreur
- D. Une époque correspond à un passage complet du jeu d'entraînement dans le réseau


**DL-07** (2 bonnes réponses) : À propos du pas d'apprentissage α, quelles affirmations sont correctes ? (2 réponses)

- A. Un α faible ralentit la convergence
- B. Un α élevé peut provoquer des oscillations autour des minima
- C. α n'a aucune influence sur l'entraînement
- D. Un α élevé garantit d'atteindre le minimum global


**DL-08** (2 bonnes réponses) : Quelles techniques de régularisation sont décrites dans le cours ? (2 réponses)

- A. Le dropout : désactiver aléatoirement un pourcentage de neurones pendant l'entraînement
- B. Le weight decay : ajouter une pénalité sur la taille des poids dans la fonction de perte
- C. Augmenter le pas d'apprentissage
- D. Supprimer la couche de sortie


**DL-09** (1 bonne réponse) : Mettre à jour les poids après CHAQUE observation plutôt qu'après un lot correspond à : (1 réponse)

- A. La descente de gradient stochastique (mise à jour par observation)
- B. La descente de gradient par lot (batch)
- C. Le dropout
- D. Le padding


### Perceptron, activations & coût


**DL-10** (1 bonne réponse) : Pour un perceptron z = w₁x₁ + w₂x₂ + b, où se trouve la frontière de décision ? (1 réponse)

- A. Là où z = 0
- B. Là où z = 1
- C. Là où la sigmoïde vaut 1
- D. Là où x₁ = x₂


**DL-11** (1 bonne réponse) : Quelle est la sortie approximative de la sigmoïde pour z = 1,4 ? (1 réponse)

- A. ≈ 10 %
- B. ≈ 50 %
- C. ≈ 80 %
- D. ≈ 140 %


**DL-12** (3 bonnes réponses) : Quelles affirmations sur les fonctions d'activation sont correctes ? (3 réponses)

- A. La sigmoïde donne une sortie dans (0,1) et souffre du gradient qui disparaît
- B. Tanh donne une sortie dans (−1,1)
- C. ReLU est linéaire pour les valeurs positives et nulle pour les négatives ; elle peut produire des « neurones morts »
- D. ReLU donne toujours une sortie entre 0 et 1


**DL-13** (2 bonnes réponses) : Pourquoi passe-t-on au logarithme de la vraisemblance (log-likelihood) ? (2 réponses)

- A. Le produit de nombreuses probabilités tend vers 0 (problème numérique)
- B. Le log transforme le produit en somme et conserve l'ordre (fonction croissante)
- C. Le log rend la fonction non convexe
- D. Le log supprime le besoin de descente de gradient


**DL-14** (1 bonne réponse) : En descente de gradient, si la dérivée de la fonction de coût par rapport à w est NÉGATIVE, il faut : (1 réponse)

- A. Augmenter w
- B. Diminuer w
- C. Ne pas modifier w
- D. Réinitialiser w à 0


**DL-15** (1 bonne réponse) : Pourquoi la convexité de la fonction de coût est-elle importante pour la descente de gradient ? (1 réponse)

- A. Une fonction convexe possède un seul minimum, que la descente de gradient peut atteindre
- B. Une fonction convexe n'a pas de dérivée
- C. La convexité rend l'apprentissage plus lent
- D. Elle n'a aucune importance


### CNN


**DL-16** (2 bonnes réponses) : Quelles affirmations sur la convolution 2D sont correctes ? (2 réponses)

- A. On déplace une fenêtre (kernel) sur l'image et on effectue une multiplication terme à terme (Hadamard) puis une somme
- B. Le stride (pas) est le pas avec lequel on déplace la fenêtre
- C. La convolution relie chaque pixel à tous les neurones de la couche suivante
- D. Une convolution augmente toujours la taille de l'image


**DL-17** (1 bonne réponse) : Une image 32×32 est convoluée avec un filtre 5×5, sans padding, avec un stride de 1. Quelle est la taille de la sortie ? (1 réponse)

- A. 32×32
- B. 28×28
- C. 27×27
- D. 16×16


**DL-18** (1 bonne réponse) : Quel est le rôle du max pooling ? (1 réponse)

- A. Réduire la taille des cartes de caractéristiques en gardant la valeur maximale de chaque fenêtre
- B. Augmenter le nombre de paramètres
- C. Normaliser les pixels entre 0 et 1
- D. Remplacer la fonction d'activation


**DL-19** (2 bonnes réponses) : Pourquoi utiliser un CNN plutôt qu'un réseau entièrement connecté pour des images ? (2 réponses)

- A. Un réseau dense sur des pixels a un nombre de paramètres énorme
- B. Les filtres convolutifs partagent leurs poids et exploitent la structure locale de l'image
- C. Un CNN n'a pas besoin de fonction de coût
- D. Un CNN ne fonctionne que sur des images en noir et blanc


### RNN & LSTM


**DL-20** (2 bonnes réponses) : Quelles affirmations décrivent le RNN standard ? (2 réponses)

- A. Il possède un état caché hₜ mis à jour à chaque pas de temps
- B. C'est une chaîne de modules (cellules) répétés
- C. Il traite tous les mots d'une phrase en parallèle, comme un Transformer
- D. Il n'a aucun problème de gradient


**DL-21** (1 bonne réponse) : Quelle nouveauté le LSTM introduit-il par rapport au RNN ? (1 réponse)

- A. Un état de cellule cₜ qui permet de se souvenir d'informations sur de longues périodes, contrôlé par des portes
- B. La suppression de l'état caché
- C. Le traitement parallèle de la séquence
- D. Une couche de convolution


**DL-22** (3 bonnes réponses) : Associez correctement les portes du LSTM. (3 réponses)

- A. Porte d'oubli : pondère la mémoire passée cₜ₋₁
- B. Porte d'entrée : utilise, ignore ou module les nouvelles informations selon leur importance
- C. Porte de sortie : pondère la mise à jour de l'état caché hₜ
- D. Porte de sortie : choisit le prochain mot du vocabulaire


**DL-23** (1 bonne réponse) : Une porte d'oubli vaut fₜ = 0,9 sur une composante où cₜ₋₁ = 0,2. Quelle part de la mémoire passée est conservée ? (1 réponse)

- A. 0,18
- B. 0,9
- C. 1,1
- D. 0,02


**DL-24** (1 bonne réponse) : Dans le notebook LSTM, pourquoi applique-t-on du padding aux séquences ? (1 réponse)

- A. Parce que les réseaux LSTM nécessitent des entrées de même longueur (matrice rectangulaire)
- B. Pour supprimer les mots vides
- C. Pour traduire les phrases
- D. Pour augmenter la taille du vocabulaire


**DL-25** (2 bonnes réponses) : Pourquoi transforme-t-on les indices de mots en vecteurs via une couche Embedding ? (2 réponses)

- A. Les entiers eux-mêmes n'ont pas de sens mathématique
- B. Le modèle peut apprendre des relations sémantiques : des mots similaires obtiennent des vecteurs proches
- C. Pour réduire le nombre de phrases
- D. Pour obtenir un vecteur one-hot de la taille du vocabulaire


**DL-26** (3 bonnes réponses) : Associez les architectures séquentielles à leurs exemples. (3 réponses)

- A. One-to-many : génération de texte
- B. Many-to-one : analyse de sentiment
- C. Many-to-many : traduction, sous-titrage
- D. Many-to-one : traduction mot à mot


### Transformers & BERT


**DL-27** (1 bonne réponse) : Quel était le problème principal des architectures encodeur–décodeur à base de RNN ? (1 réponse)

- A. Le dernier état de l'encodeur, un vecteur de taille fixe, doit résumer tout le texte, ce qui rend difficiles les longues phrases
- B. Elles n'avaient pas de décodeur
- C. Elles traitaient tous les tokens en parallèle
- D. Elles n'utilisaient pas d'embeddings


**DL-28** (1 bonne réponse) : Dans l'attention encodeur–décodeur (cross-attention), d'où viennent Q, K et V ? (1 réponse)

- A. Q du décodeur ; K et V de l'encodeur
- B. Q, K et V de l'encodeur
- C. Q de l'encodeur ; K et V du décodeur
- D. Q, K et V du décodeur


**DL-29** (1 bonne réponse) : Remettez dans l'ordre les étapes de la scaled dot-product attention. (1 réponse)

- A. MatMul(Q,Kᵀ) → normalisation (÷√dₖ) → softmax → MatMul avec V
- B. Softmax → MatMul(Q,Kᵀ) → MatMul avec V → normalisation
- C. MatMul avec V → softmax → MatMul(Q,Kᵀ)
- D. Normalisation → MatMul(K,V) → softmax(Q)


**DL-30** (3 bonnes réponses) : Quelles affirmations sur les Transformers sont correctes ? (3 réponses)

- A. Ils traitent les mots simultanément plutôt que séquentiellement
- B. La multi-head attention permet d'apprendre plusieurs facteurs de décision indépendants
- C. Le positional encoding est indispensable car les tokens sont traités simultanément
- D. Le « vecteur de contexte » unique est une composante centrale du Transformer


**DL-31** (1 bonne réponse) : À quoi sert la Masked Multi-Head Attention du décodeur ? (1 réponse)

- A. Empêcher les tokens de voir les positions futures, ce qui est utile pour la génération
- B. Masquer 15 % des mots comme dans BERT
- C. Supprimer les tokens de padding du vocabulaire
- D. Accélérer la tokenisation


**DL-32** (3 bonnes réponses) : Quelles affirmations sur BERT sont correctes ? (3 réponses)

- A. C'est la partie encodeur d'un Transformer
- B. Il est pré-entraîné à prédire des mots masqués (15 %) et à dire si deux phrases se suivent
- C. On peut l'adapter à une tâche par fine-tuning (NER, classification, question-réponse)
- D. Il est très performant en traduction automatique car il possède un décodeur


**DL-33** (1 bonne réponse) : Avec Hugging Face, que fait AutoModel.from_pretrained('bert-base-cased') ? (1 réponse)

- A. Il crée automatiquement un BertModel pré-entraîné à partir du nom du modèle
- B. Il entraîne BERT à partir de zéro
- C. Il tokenise un texte
- D. Il lance une pipeline de sentiment


### Projet UniMER / MELD


**DL-34** (2 bonnes réponses) : Dans MELD, la classe « neutral » représente environ 47 % des énoncés. Quelles conclusions sont correctes ? (2 réponses)

- A. Un modèle qui prédit toujours « neutral » obtient environ 47 % d'exactitude sans rien comprendre
- B. La macro-F1, qui donne le même poids à chaque classe, révèle ce mauvais comportement
- C. L'exactitude est la meilleure métrique sur des données déséquilibrées
- D. Il faut supprimer le déséquilibre du sous-ensemble de test


**DL-35** (1 bonne réponse) : Une matrice W₀ de taille 3840×3840 est adaptée par LoRA de rang r = 64. Combien de paramètres sont entraînés pour cette matrice ? (1 réponse)

- A. 14 745 600 (soit d×k)
- B. 491 520 (soit r(d+k)), environ 3 %
- C. 245 760 (soit r×d)
- D. 64


**DL-36** (3 bonnes réponses) : À propos de LoRA dans le TP MELD, quelles affirmations sont correctes ? (3 réponses)

- A. Le modèle de base est gelé ; seules les matrices A et B sont entraînées
- B. Avec r = 8 et alpha = 16, l'échelle vaut alpha / r = 2
- C. B est initialisée à zéro, si bien qu'au départ ΔW = 0 et le modèle se comporte exactement comme le modèle d'origine
- D. LoRA réentraîne toutes les matrices du modèle


**DL-37** (2 bonnes réponses) : Que fait le pooling d'attention par prototypes de classe (UniMER) ? (2 réponses)

- A. Chaque classe a une tête d'attention dédiée, pilotée par un vecteur prototype pₖ
- B. Il évite que toutes les têtes regardent les mêmes tokens, souvent liés aux émotions majoritaires
- C. Il remplace le modèle de langue par un CNN
- D. Si tous les prototypes sont identiques, les têtes restent bien différenciées


**DL-38** (2 bonnes réponses) : Pondération par « nombre effectif d'exemples » : wₖ = (1−β)/(1−β^nₖ) avec β = 0,9999. Quelles affirmations sont correctes ? (2 réponses)

- A. Les classes rares (peur, dégoût) reçoivent un poids plus élevé
- B. Une erreur sur « fear » coûte plus cher qu'une erreur sur « neutral »
- C. Toutes les classes reçoivent le même poids
- D. Cette pondération remplace la fonction de perte


**DL-39** (3 bonnes réponses) : Quelles précautions d'analyse sont soulignées dans le cours UniMER ? (3 réponses)

- A. Les petits effectifs de test rendent le F1 par classe très instable
- B. Les moyennes sur plusieurs graines sont plus fiables que la meilleure graine
- C. Les méthodes antérieures n'ont pas été réentraînées dans les mêmes conditions
- D. Un écart de 2 points sur une seule graine prouve la supériorité d'une méthode


**DL-40** (1 bonne réponse) : Pourquoi l'ablation « sans captioning multimodal » fait-elle perdre 14,1 points sur AkaCE mais seulement 2,7 sur MELD ? (1 réponse)

- A. En akan, les données textuelles sont limitées : la prosodie et les expressions apportent davantage d'information
- B. MELD ne contient pas de texte
- C. AkaCE est en anglais
- D. Le captioning n'est pas utilisé sur AkaCE

