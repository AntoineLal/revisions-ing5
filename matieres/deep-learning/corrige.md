# Deep Learning : corrigé commenté

> Chaque réponse est justifiée par une ou plusieurs **citations du support de cours** (fichier et page ou slide) pour que vous puissiez vérifier vous-même. « Hors support » signale une connaissance générale qui ne figure pas dans les supports : à vérifier avec plus de prudence.


## Cours


### Introduction & histoire


#### DL-01 : réponse **A, C, D**

Quels facteurs expliquent l'essor récent du deep learning selon le cours ? (3 réponses)

- ✅ **A.** Une grande quantité de données (Vrai.)
- ❌ **B.** La fin du besoin de données étiquetées (Faux : l'apprentissage supervisé reste central et demande des données étiquetées.)
- ✅ **C.** La puissance de calcul (CPU, GPU) (Vrai.)
- ✅ **D.** La puissance des algorithmes (Vrai.)

**Explication.** Les trois moteurs cités par le cours sont les données, le calcul et les algorithmes.

**Sources :**
- « Une grande quantité de données. • Puissance de calcul (CPU, GPU). • Puissance d’algorithmes. » : *Deep Learning — Cours 1 : Introduction (PDF), p. 6*


#### DL-02 : réponse **C**

Qu'ont démontré Minsky et Papert en 1969 ? (1 réponse)

- ❌ **A.** Que le perceptron pouvait apprendre n'importe quelle fonction logique (Faux : c'est l'inverse (il échoue sur XOR).)
- ❌ **B.** Que la rétropropagation permettait d'entraîner des réseaux multicouches (Faux : la rétropropagation date de 1986.)
- ✅ **C.** Que le perceptron ne résout pas les problèmes non linéairement séparables (Vrai.)
- ❌ **D.** Que des réseaux récurrents pouvaient servir de mémoire associative (Faux : ce sont les réseaux de Hopfield (1982).)

**Explication.** Un perceptron simple ne sépare que des classes linéairement séparables (il échoue sur XOR). Ce résultat a contribué au « long silence ». En 1986, les perceptrons multicouches ont résolu ces problèmes.

**Sources :**
- « 1969 : Minsky et Papert ont démontré que le modèle du perceptron n'était pas capable de représenter de nombreux problèmes importants. » : *Deep Learning — Cours 1 : Introduction (PDF), p. 9*
- « 1986 : Les problèmes non linéairement séparables pouvaient être résolus par des perceptrons multicouches. » : *Deep Learning — Cours 1 : Introduction (PDF), p. 10*


#### DL-03 : réponse **A**

Sur quelle théorie Rosenblatt s'est-il appuyé pour le perceptron (1957) ? (1 réponse)

- ✅ **A.** La règle de Hebb : deux neurones excités ensemble renforcent leur lien (Vrai.)
- ❌ **B.** La théorie de l'information de Shannon, sur la quantité d'information (Faux.)
- ❌ **C.** Le théorème de Bayes, qui met à jour une croyance avec les données (Faux.)
- ❌ **D.** La descente de gradient, qui ajuste les poids selon la pente de l'erreur (Faux : la descente de gradient n'est pas la théorie d'origine du perceptron.)

**Explication.** La règle de Hebb (1949) illustre la plasticité synaptique, c'est-à-dire l'apprentissage par renforcement des connexions.

**Sources :**
- « lorsque deux neurones biologiques sont excités conjointement, ils renforcent leur lien synaptique. » : *Deep Learning — Cours 1 : Introduction (PDF), p. 11*


### Réseaux de neurones & entraînement


#### DL-04 : réponse **B, D**

Quels sont les rôles des couches d'un perceptron multicouche ? (2 réponses)

- ❌ **A.** La couche d'entrée calcule la fonction de coût à partir de x (Faux : la couche d'entrée reçoit simplement le vecteur x.)
- ✅ **B.** Les couches cachées font des transformations non linéaires (poids, biais, activations) (Vrai.)
- ❌ **C.** Les couches cachées mémorisent les exemples d'entraînement déjà vus (Faux : elles apprennent des poids, pas les exemples.)
- ✅ **D.** La couche de sortie génère la prédiction finale ŷ (Vrai.)

**Explication.** Entrée = données brutes x ; couches cachées = transformations non linéaires ; sortie = prédiction ŷ.

**Sources :**
- « Couches cachées : effectuent des transformations non-linéaires via les poids, les biais et les fonctions d'activation. » : *Deep Learning — Cours 1 : Introduction (PDF), p. 15*


#### DL-05 : réponse **A, D**

Quelle fonction de coût utiliser selon la tâche ? (2 réponses)

- ✅ **A.** MSE pour la régression (Vrai.)
- ❌ **B.** MSE obligatoire pour la classification multiclasse (Faux : on utilise la cross-entropy.)
- ❌ **C.** Cross-entropy pour prédire un prix en euros (Faux : prédire un prix est une régression (MSE).)
- ✅ **D.** Cross-entropy (LogLoss) pour la classification (Vrai (binaire ou multiclasse).)

**Explication.** Régression → MSE ; classification → (binary/categorical) cross-entropy.

**Sources :**
- « MSE (Mean Squared Error) : utilisée principalement pour les problèmes de régression. » : *Deep Learning — Cours 1 : Introduction (PDF), p. 17*
- « Cross-Entropy (Logloss): Utilisée en classification binaire ou multiclasses. » : *Deep Learning — Cours 1 : Introduction (PDF), p. 17*


#### DL-06 : réponse **B, C, D**

Dans l'entraînement d'un réseau par descente de gradient, quelles affirmations sont correctes ? (3 réponses)

- ❌ **A.** La propagation avant va de la sortie vers l'entrée, pour calculer l'erreur (Faux : la propagation avant va de l'entrée vers la sortie ; c'est la rétropropagation qui remonte.)
- ✅ **B.** On initialise les poids à de petites valeurs proches de 0, mais pas à 0 (Vrai (des poids tous nuls donneraient des neurones identiques).)
- ✅ **C.** La rétropropagation corrige chaque poids selon sa part dans l'erreur (Vrai.)
- ✅ **D.** Une époque correspond à un passage complet du jeu d'entraînement (Vrai.)

**Explication.** Les étapes du cours : initialisation aléatoire avec de petites valeurs, propagation avant (de gauche à droite), calcul de l'erreur, rétropropagation (de droite à gauche), mise à jour par observation ou par lot, puis on répète sur plusieurs époques.

**Sources :**
- « Initialisez aléatoirement les poids à de petites valeurs proches de 0 (mais pas 0). » : *Deep Learning — Cours 1 : Introduction (PDF), p. 24*
- « Mettez à jour les poids en fonction de leur responsabilité dans l'erreur. » : *Deep Learning — Cours 1 : Introduction (PDF), p. 24*
- « Lorsque l'ensemble de données d'entraînement est passé à travers le RNA, cela constitue une époque. » : *Deep Learning — Cours 1 : Introduction (PDF), p. 24*


#### DL-07 : réponse **B, D**

À propos du pas d'apprentissage α, quelles affirmations sont correctes ? (2 réponses)

- ❌ **A.** Un α élevé garantit d'atteindre plus vite le minimum global (Faux : il peut osciller, voire diverger.)
- ✅ **B.** Un α faible ralentit la convergence (Vrai.)
- ❌ **C.** α change la vitesse, mais jamais le point de convergence (Faux : un α trop grand peut empêcher de converger.)
- ✅ **D.** Un α élevé peut provoquer des oscillations autour des minima (Vrai.)

**Explication.** α règle l'amplitude des mises à jour. Trop petit : on converge lentement. Trop grand : on oscille, voire on diverge.

**Sources :**
- « Une valeur faible pour α ralentit la convergence » : *Deep Learning — Cours 1 : Introduction (PDF), p. 25*


#### DL-08 : réponse **A, C**

Quelles techniques de régularisation sont décrites dans le cours ? (2 réponses)

- ✅ **A.** Le dropout : désactiver au hasard une part des neurones à l'entraînement (Vrai.)
- ❌ **B.** Augmenter le pas d'apprentissage pour sortir des minima locaux (Faux : ce n'est pas une régularisation.)
- ✅ **C.** Le weight decay : pénaliser la taille des poids dans la perte (Vrai.)
- ❌ **D.** Ajouter des couches cachées pour que le réseau généralise mieux (Faux : plus de couches augmente plutôt le risque de surapprentissage.)

**Explication.** Les deux techniques limitent le surapprentissage et améliorent la généralisation.

**Sources :**
- « Le dropout est une technique de régularisation qui consiste à désactiver aléatoirement un certain pourcentage de neurones pendant l'entraînement » : *Deep Learning — Cours 1 : Introduction (PDF), p. 25*
- « Le weight decay est une technique de régularisation qui ajoute une pénalité sur la taille des poids » : *Deep Learning — Cours 1 : Introduction (PDF), p. 25*


#### DL-09 : réponse **C**

Mettre à jour les poids après CHAQUE observation plutôt qu'après un lot correspond à : (1 réponse)

- ❌ **A.** La descente de gradient par lot (batch) (Faux : une mise à jour par lot complet.)
- ❌ **B.** La descente de gradient par mini-lots (Faux : compromis, une mise à jour par petit lot.)
- ✅ **C.** La descente de gradient stochastique (SGD) (Vrai.)
- ❌ **D.** La rétropropagation à travers le temps (Faux : c'est la rétropropagation dans un RNN.)

**Explication.** Stochastique (SGD) : une mise à jour par exemple. Batch : une mise à jour par lot ou par passage complet. Mini-batch : un compromis entre les deux. Attention : la slide parle par erreur d'« Apprentissage par Renforcement » pour la mise à jour par observation, il s'agit en fait d'apprentissage en ligne (stochastique).

**Sources :**
- « mettez à jour les poids après chaque observation » : *Deep Learning — Cours 1 : Introduction (PDF), p. 24*


### Perceptron, activations & coût


#### DL-10 : réponse **A**

Pour un perceptron z = w₁x₁ + w₂x₂ + b, où se trouve la frontière de décision ? (1 réponse)

- ✅ **A.** Là où z = 0 (Vrai (σ(z) = 0,5).)
- ❌ **B.** Là où z = 1 (Faux.)
- ❌ **C.** Là où σ(z) = 1 (Faux : σ(z) n'atteint jamais 1.)
- ❌ **D.** Là où x₁ = x₂ (Faux.)

**Explication.** z = 0 ⇔ σ(z) = 0,5. Plus on s'éloigne de la frontière, plus σ(z) tend vers 0 ou 1.

**Sources :**
- « La frontière de décision correspond aux valeurs de x1 et x2 pour lesquelles z=0. » : *Deep Learning — Cours 2 : Perceptron (PDF), p. 4*


#### DL-11 : réponse **D**

Quelle est la sortie approximative de la sigmoïde pour z = 1,4 ? (1 réponse)

- ❌ **A.** ≈ 50 % (Faux : c'est la valeur pour z = 0.)
- ❌ **B.** ≈ 10 % (Faux : c'est la valeur pour z = −2,1.)
- ❌ **C.** ≈ 99 % (Faux : il faudrait z ≈ 4,6.)
- ✅ **D.** ≈ 80 % (Vrai.)

**Explication.** σ(1,4) = 1/(1 + e^−1,4) ≈ 0,80. Pour z = −2,1, on obtient ≈ 0,10. La sigmoïde transforme z en probabilité, entre 0 et 1.

**Sources :**
- « pour z=1,4 on a a(z)=80% et pour z=−2,1 on a a(z)=10%. » : *Deep Learning — Cours 2 : Perceptron (PDF), p. 5*


#### DL-12 : réponse **B, C, D**

Quelles affirmations sur les fonctions d'activation sont correctes ? (3 réponses)

- ❌ **A.** ReLU donne toujours une sortie comprise entre 0 et 1 (Faux : ReLU n'est pas bornée en haut.)
- ✅ **B.** La sigmoïde donne une sortie dans (0,1) et son gradient peut disparaître (Vrai.)
- ✅ **C.** Tanh donne une sortie dans (−1,1), centrée en 0 (Vrai.)
- ✅ **D.** ReLU est nulle pour z < 0 et peut produire des « neurones morts » (Vrai.)

**Explication.** Sigmoïde (0,1) : sert pour les probabilités, mais son gradient s'évanouit. Tanh (−1,1) : centrée en 0. ReLU = max(0,z) : converge vite, mais présente le problème du « ReLU mourant ».

**Sources :**
- « Problème de gradient qui disparaît lors de l'entraînement. » : *Deep Learning — Cours 2 : Perceptron (PDF), p. 6*
- « ReLU mourant : Les neurones peuvent cesser de se mettre à jour pour des valeurs négatives. » : *Deep Learning — Cours 2 : Perceptron (PDF), p. 6*


#### DL-13 : réponse **B, C**

Pourquoi passe-t-on au logarithme de la vraisemblance (log-likelihood) ? (2 réponses)

- ❌ **A.** Le log rend la fonction de coût non convexe, donc plus expressive (Faux : la LogLoss est convexe.)
- ✅ **B.** Un produit de nombreuses probabilités tend vers 0 (problème numérique) (Vrai.)
- ✅ **C.** Le log transforme le produit en somme et conserve l'ordre (Vrai (fonction croissante).)
- ❌ **D.** Le log permet de se passer de la descente de gradient (Faux.)

**Explication.** Maximiser la vraisemblance revient à maximiser la log-vraisemblance. On minimise ensuite la LogLoss, qui vaut −1/M × la log-vraisemblance.

**Sources :**
- « La solution consiste à utiliser le logarithme, car le log transforme le produit en somme. » : *Deep Learning — Cours 2 : Perceptron (PDF), p. 9*
- « maximiser la vraisemblance est équivalent à maximiser le log-vraisemblance » : *Deep Learning — Cours 2 : Perceptron (PDF), p. 9*


#### DL-14 : réponse **B**

En descente de gradient, si la dérivée de la fonction de coût par rapport à w est NÉGATIVE, il faut : (1 réponse)

- ❌ **A.** Diminuer w (Faux.)
- ✅ **B.** Augmenter w (Vrai.)
- ❌ **C.** Ne pas modifier w (Faux.)
- ❌ **D.** Réinitialiser w à 0 (Faux.)

**Explication.** w ← w − α·∂L/∂w : si la dérivée est négative, w augmente. On descend la pente vers le minimum, ce qui suppose une fonction convexe comme la LogLoss.

**Sources :**
- « Si la dérivée est négative, alors w doit augmenter » : *Deep Learning — Cours 2 : Perceptron (PDF), p. 13*


#### DL-15 : réponse **A**

Pourquoi la convexité de la fonction de coût est-elle importante pour la descente de gradient ? (1 réponse)

- ✅ **A.** Une fonction convexe a un seul minimum, que la descente peut atteindre (Vrai.)
- ❌ **B.** Une fonction convexe a une dérivée constante, donc un pas fixe suffit (Faux : la dérivée varie (sinon la fonction serait linéaire).)
- ❌ **C.** La convexité garantit que chaque époque réduit l'erreur de test (Faux : elle concerne la perte d'entraînement, pas l'erreur de test.)
- ❌ **D.** La convexité empêche à elle seule le surapprentissage du modèle (Faux : sans rapport.)

**Explication.** Le cours rappelle que la LogLoss est convexe. Les réseaux profonds, eux, ont une fonction de coût non convexe, avec des minima locaux.

**Sources :**
- « Il est nécessaire que la fonction soit convexe (c'est-à-dire qu'elle possède un seul minimum). La fonction LogLoss est une fonction convexe. » : *Deep Learning — Cours 2 : Perceptron (PDF), p. 13*


### CNN


#### DL-16 : réponse **A, D**

Quelles affirmations sur la convolution 2D sont correctes ? (2 réponses)

- ✅ **A.** On fait glisser un kernel sur l'image : produit terme à terme, puis somme (Vrai (multiplication d'Hadamard).)
- ❌ **B.** La convolution relie chaque pixel à tous les neurones de la couche suivante (Faux : ça, c'est une couche dense (fully connected).)
- ❌ **C.** Une convolution augmente toujours la taille de l'image en sortie (Faux : la sortie a la même taille (padding « same ») ou est plus petite.)
- ✅ **D.** Le stride est le pas avec lequel on déplace la fenêtre (Vrai.)

**Explication.** Le kernel (filtre) partage ses poids sur toute l'image : on obtient beaucoup moins de paramètres qu'avec une couche dense. Le stride et le padding contrôlent la taille de la sortie.

**Sources :**
- « Multiplication avec un kernel (multiplication d’ Hadamard) » : *Deep Learning — CNN (PPTX), slide 5*
- « C’est le pas avec lequel on déplace notre fenêtre » : *Deep Learning — CNN (PPTX), slide 7*


#### DL-17 : réponse **C**

Une image 32×32 est convoluée avec un filtre 5×5, sans padding, avec un stride de 1. Quelle est la taille de la sortie ? (1 réponse)

- ❌ **A.** 32×32 (Faux : il faudrait un padding de 2.)
- ❌ **B.** 27×27 (Faux : on oublie le « + 1 ».)
- ✅ **C.** 28×28 (Vrai.)
- ❌ **D.** 14×14 (Faux : ce serait avec un stride de 2.)

**Explication.** Taille de sortie = (n + 2p − f)/s + 1 = (32 + 0 − 5)/1 + 1 = 28. Avec un padding « same » (p = 2), la sortie resterait en 32×32.

**Sources :**
- « La sortie a la même taille que l’image en entrée » : *Deep Learning — CNN (PPTX), slide 7*
- *Hors support de cours (connaissance générale / documentation officielle)* : Formule (n + 2p − f)/s + 1 (non écrite dans les slides)


#### DL-18 : réponse **D**

Quel est le rôle du max pooling ? (1 réponse)

- ❌ **A.** Apprendre des filtres supplémentaires sur les cartes de caractéristiques (Faux : le pooling n'a aucun paramètre.)
- ❌ **B.** Normaliser les activations de chaque fenêtre entre 0 et 1 (Faux.)
- ❌ **C.** Remplacer la fonction d'activation par une fonction maximum (Faux : l'activation reste appliquée avant.)
- ✅ **D.** Réduire la taille des cartes en gardant le maximum de chaque fenêtre (Vrai.)

**Explication.** Le pooling sous-échantillonne : il réduit le calcul et apporte une certaine invariance aux petites translations. Il n'a pas de paramètres à apprendre.

**Sources :**
- « Réduire la taille des convolutions Maxpooling : Valeur maximal de la matrice » : *Deep Learning — CNN (PPTX), slide 12*


#### DL-19 : réponse **B, D**

Pourquoi utiliser un CNN plutôt qu'un réseau entièrement connecté pour des images ? (2 réponses)

- ❌ **A.** Un CNN se passe de fonction de coût grâce à ses filtres appris (Faux.)
- ✅ **B.** Un réseau dense sur des pixels a un nombre de paramètres énorme (Vrai.)
- ❌ **C.** Un CNN ne fonctionne que sur des images en niveaux de gris, pas en couleur (Faux : la convolution 3D gère les canaux RGB.)
- ✅ **D.** Les filtres partagent leurs poids et exploitent la structure locale (Vrai.)

**Explication.** Une image 1000×1000 reliée à 1000 neurones demande environ 10⁹ poids : c'est l'idée des slides « Pourquoi le CNN ? ». Le partage de poids réduit massivement ce nombre.

**Sources :**
- « Pour un réseau totalement connecté pour 1000 neurones » : *Deep Learning — CNN (PPTX), slide 2*


### RNN & LSTM


#### DL-20 : réponse **B, D**

Quelles affirmations décrivent le RNN standard ? (2 réponses)

- ❌ **A.** Il traite tous les mots d'une phrase en parallèle (Faux : le traitement est séquentiel.)
- ✅ **B.** Il possède un état caché hₜ mis à jour à chaque pas de temps (Vrai.)
- ❌ **C.** Ses gradients restent stables même sur de très longues séquences (Faux : il souffre du vanishing gradient.)
- ✅ **D.** C'est une chaîne de modules (cellules) répétés (Vrai.)

**Explication.** hₜ = f(W·xₜ + U·hₜ₋₁ + b) : les mêmes poids sont appliqués à chaque pas. Le traitement est séquentiel, et le gradient peut disparaître sur les longues séquences.

**Sources :**
- « Le RNN standard a un etat caché et est actualisé par la formule ht. » : *Deep Learning — RNN-LSTM (PDF), p. 5*
- « Le RNN est une chaine de mudules (cellules). » : *Deep Learning — RNN-LSTM (PDF), p. 5*


#### DL-21 : réponse **D**

Quelle nouveauté le LSTM introduit-il par rapport au RNN ? (1 réponse)

- ❌ **A.** La suppression de l'état caché, remplacé par une mémoire externe (Faux : hₜ existe toujours.)
- ❌ **B.** Le traitement de toute la séquence en parallèle grâce à l'attention (Faux : c'est le Transformer.)
- ❌ **C.** Une couche de convolution appliquée à chaque pas de temps (Faux.)
- ✅ **D.** Un état de cellule cₜ, contrôlé par des portes, pour la mémoire longue (Vrai.)

**Explication.** LSTM = cₜ (mémoire long terme) + hₜ + trois portes sigmoïdes (oubli, entrée, sortie), qui décident ce qu'on garde ou ce qu'on oublie du passé.

**Sources :**
- « Introduction d’une nouvelle variable ct qui permet de se souvenir des informations pendant de longues périodes. » : *Deep Learning — RNN-LSTM (PDF), p. 9*


#### DL-22 : réponse **A, B, D**

Associez correctement les portes du LSTM. (3 réponses)

- ✅ **A.** Porte d'oubli : pondère la mémoire passée cₜ₋₁ (Vrai.)
- ✅ **B.** Porte d'entrée : utilise, ignore ou module les nouvelles informations (Vrai.)
- ❌ **C.** Porte de sortie : choisit le prochain mot du vocabulaire (Faux : c'est la couche Dense + softmax qui choisit le mot.)
- ✅ **D.** Porte de sortie : pondère la mise à jour de l'état caché hₜ (Vrai.)

**Explication.** cₜ = fₜ⊙cₜ₋₁ + iₜ⊙c̃ₜ ; hₜ = oₜ⊙tanh(cₜ).

**Sources :**
- « La solution est la pondération de la mémoire passée représentée par ct » : *Deep Learning — RNN-LSTM (PDF), p. 10*
- « permet d’utiliser, ignorer ou à moduler les informations entrées selon leur importance » : *Deep Learning — RNN-LSTM (PDF), p. 11*
- « porte de sortie est rajoutée pour pondérer la mise à jour de l’etat caché ht » : *Deep Learning — RNN-LSTM (PDF), p. 12*


#### DL-23 : réponse **B**

Une porte d'oubli vaut fₜ = 0,9 sur une composante où cₜ₋₁ = 0,2. Quelle part de la mémoire passée est conservée ? (1 réponse)

- ❌ **A.** 0,9 (Faux : c'est la valeur de la porte, pas de la mémoire conservée.)
- ✅ **B.** 0,18 (Vrai.)
- ❌ **C.** 1,1 (Faux : c'est une somme, pas un produit.)
- ❌ **D.** 0,02 (Faux.)

**Explication.** fₜ × cₜ₋₁ = 0,9 × 0,2 = 0,18. C'est d'ailleurs une valeur de l'exemple numérique de la slide « Porte d'oubli ».

**Sources :**
- « 0,2 -0,4 0,75 0,83 0,9 0,01 0,3 0,95 0,18 » : *Deep Learning — RNN-LSTM (PDF), p. 10*


#### DL-24 : réponse **A**

Dans le notebook LSTM, pourquoi applique-t-on du padding aux séquences ? (1 réponse)

- ✅ **A.** Pour que toutes les séquences aient la même longueur (Vrai : le LSTM attend une matrice rectangulaire.)
- ❌ **B.** Pour supprimer les mots vides avant l'apprentissage (Faux.)
- ❌ **C.** Pour réserver de la place aux mots hors vocabulaire (Faux : c'est le rôle du token OOV.)
- ❌ **D.** Pour marquer explicitement la fin de chaque phrase (Faux : ce n'est pas son rôle ; il complète les séquences courtes.)

**Explication.** pad_sequences ajoute des 0 à la fin (padding='post') ou au début ('pre'). L'indice 0 est réservé au padding, d'où vocab_size = len(word_index) + 1.

**Sources :**
- « Les réseaux LSTM nécessitent des entrées de » : *Deep Learning — Notebook Cours_LSTM_NLP*


#### DL-25 : réponse **B, D**

Pourquoi transforme-t-on les indices de mots en vecteurs via une couche Embedding ? (2 réponses)

- ❌ **A.** Pour obtenir un vecteur one-hot de la taille du vocabulaire (Faux : c'est l'inverse (dense et de petite dimension).)
- ✅ **B.** Les entiers eux-mêmes n'ont pas de sens mathématique (Vrai.)
- ❌ **C.** Pour réduire le nombre de phrases du corpus d'entraînement (Faux.)
- ✅ **D.** Des mots similaires peuvent obtenir des vecteurs proches (Vrai : le modèle apprend des relations sémantiques.)

**Explication.** L'Embedding est une table apprise de taille vocab_size × embedding_dim. Elle produit des vecteurs denses et de petite dimension, contrairement au one-hot, creux et de grande dimension.

**Sources :**
- « Les entiers eux-mêmes n'ont pas de sens mathématique. » : *Deep Learning — Notebook Cours_LSTM_NLP*


#### DL-26 : réponse **A, C, D**

Associez les architectures séquentielles à leurs exemples. (3 réponses)

- ✅ **A.** One-to-many : génération de texte (Vrai.)
- ❌ **B.** Many-to-one : traduction de phrases (Faux : la traduction produit une séquence (many-to-many).)
- ✅ **C.** Many-to-one : analyse de sentiment (Vrai.)
- ✅ **D.** Many-to-many : traduction, sous-titrage (Vrai.)

**Explication.** Le nom indique le type d'entrée et de sortie : une séquence ou une valeur unique.

**Sources :**
- « Génération de texte » : *Deep Learning — Notebook Cours_LSTM_NLP*
- « Analyse de sentiment » : *Deep Learning — Notebook Cours_LSTM_NLP*


### Transformers & BERT


#### DL-27 : réponse **A**

Quel était le problème principal des architectures encodeur–décodeur à base de RNN ? (1 réponse)

- ✅ **A.** Tout le texte devait tenir dans un seul vecteur de taille fixe (Vrai : d'où la difficulté avec les longues phrases.)
- ❌ **B.** Elles n'avaient pas de décodeur, seulement un encodeur (Faux.)
- ❌ **C.** Elles traitaient tous les tokens en parallèle, sans ordre (Faux : le traitement était séquentiel.)
- ❌ **D.** Elles ne pouvaient pas utiliser d'embeddings de mots (Faux.)

**Explication.** Le goulot d'étranglement du vecteur de contexte est corrigé par l'attention : le décodeur consulte toutes les étapes de l'encodeur.

**Sources :**
- « Le dernier état de l’encodeur (un vecteur de taille fixe) représente la totalité du texte en entrée, ce qui rend difficile la gestion de longues phrases. » : *Deep Learning — Transformers (PDF), p. 7*
- « Toute l’information ne provient pas uniquement de la fin de l’encodeur, mais de toutes les étapes de l’encodeur. » : *Deep Learning — Transformers (PDF), p. 8*


#### DL-28 : réponse **D**

Dans l'attention encodeur–décodeur (cross-attention), d'où viennent Q, K et V ? (1 réponse)

- ❌ **A.** Q, K et V de l'encodeur (Faux : ce serait la self-attention de l'encodeur.)
- ❌ **B.** Q de l'encodeur ; K et V du décodeur (Faux : c'est inversé.)
- ❌ **C.** Q, K et V du décodeur (Faux : ce serait la self-attention du décodeur.)
- ✅ **D.** Q du décodeur ; K et V de l'encodeur (Vrai.)

**Explication.** Le décodeur « interroge » (Q) les représentations de l'encodeur (K, V).

**Sources :**
- « Encodeur : On récupère les keys et les values. » : *Deep Learning — Transformers (PDF), p. 9*
- « Décodeur : On récupère les queries. » : *Deep Learning — Transformers (PDF), p. 9*


#### DL-29 : réponse **D**

Remettez dans l'ordre les étapes de la scaled dot-product attention. (1 réponse)

- ❌ **A.** Softmax → MatMul(Q,Kᵀ) → ÷√dₖ → MatMul avec V (Faux : le softmax s'applique aux scores QKᵀ.)
- ❌ **B.** MatMul(Q,Kᵀ) → softmax → MatMul avec V → ÷√dₖ (Faux : on normalise AVANT le softmax.)
- ❌ **C.** MatMul(Q,V) → ÷√dₖ → softmax → MatMul avec K (Faux : les scores viennent de Q et K, pas de V.)
- ✅ **D.** MatMul(Q,Kᵀ) → ÷√dₖ → softmax → MatMul avec V (Vrai : softmax(QKᵀ/√dₖ)·V.)

**Explication.** Attention(Q,K,V) = softmax(QKᵀ/√dₖ)·V.

**Sources :**
- « Matmul : Produit scalaire entre les Q (queries) et les keys. » : *Deep Learning — Transformers (PDF), p. 11*
- « Softmax : Identifier les informations importantes (les poids de l’attention). » : *Deep Learning — Transformers (PDF), p. 11*


#### DL-30 : réponse **A, C, D**

Quelles affirmations sur les Transformers sont correctes ? (3 réponses)

- ✅ **A.** Ils traitent les mots simultanément plutôt que séquentiellement (Vrai.)
- ❌ **B.** Un « vecteur de contexte » unique est une composante centrale du Transformer (Faux : c'est la limite des encodeurs–décodeurs RNN.)
- ✅ **C.** La multi-head attention apprend plusieurs facteurs de décision indépendants (Vrai.)
- ✅ **D.** Le positional encoding est indispensable car les tokens arrivent ensemble (Vrai.)

**Explication.** Le vecteur de contexte unique appartient aux encodeurs–décodeurs RNN classiques. C'est d'ailleurs la réponse au QCM de la slide 28 : « lequel n'est pas une composante du Transformer ? ».

**Sources :**
- « Les Transformers traitent simultanément les mots au lieu de les traiter séquentiellement. » : *Deep Learning — Transformers (PDF), p. 12*
- « Cela permet au système d’apprendre plusieurs facteurs de décision indépendants, au lieu de tout moyenner dans une seule attention. » : *Deep Learning — Transformers (PDF), p. 14*


#### DL-31 : réponse **C**

À quoi sert la Masked Multi-Head Attention du décodeur ? (1 réponse)

- ❌ **A.** Masquer 15 % des mots en entrée, comme dans le pré-entraînement de BERT (Faux : ça, c'est le MLM de BERT.)
- ❌ **B.** Cacher au décodeur la phrase source pendant l'entraînement (Faux : la phrase source reste accessible via la cross-attention.)
- ✅ **C.** Empêcher chaque token de voir les positions futures (Vrai.)
- ❌ **D.** Désactiver une partie des têtes pour régulariser le modèle (Faux : ce serait une forme de dropout.)

**Explication.** Le masque causal garantit que la prédiction du token t ne dépend que des tokens < t.

**Sources :**
- « Un mécanisme d’attention qui empêche certains tokens de "voir" ceux qui suivent, en masquant les positions futures » : *Deep Learning — Transformers (PDF), p. 16*


#### DL-32 : réponse **B, C, D**

Quelles affirmations sur BERT sont correctes ? (3 réponses)

- ❌ **A.** Il est très bon en traduction automatique grâce à son décodeur (Faux : BERT n'a pas de décodeur ; le cours dit qu'il est peu concluant en traduction.)
- ✅ **B.** C'est la partie encodeur d'un Transformer (Vrai.)
- ✅ **C.** Il est pré-entraîné sur des mots masqués (15 %) et des phrases consécutives (Vrai.)
- ✅ **D.** On l'adapte à une tâche par fine-tuning (NER, classification…) (Vrai.)

**Explication.** BERT = encodeur, donc il n'est pas fait pour générer : la traduction lui réussit mal. Variantes : CamemBERT (français), BART et T5 (encodeur–décodeur).

**Sources :**
- « Réseau formé de la partie encodeur d’un transformer » : *Deep Learning — Transformers (PDF), p. 18*
- « BERT = encodeur : pas d’utilisation très concluantes en traduction automatique. » : *Deep Learning — Transformers (PDF), p. 19*


#### DL-33 : réponse **A**

Avec Hugging Face, que fait AutoModel.from_pretrained('bert-base-cased') ? (1 réponse)

- ✅ **A.** Il crée automatiquement un BertModel pré-entraîné à partir du nom (Vrai.)
- ❌ **B.** Il entraîne un BertModel à partir de zéro, avec des poids aléatoires (Faux : les poids pré-entraînés sont téléchargés.)
- ❌ **C.** Il charge le tokenizer associé au modèle « bert-base-cased » (Faux : c'est le rôle d'AutoTokenizer.)
- ❌ **D.** Il lance une pipeline d'analyse de sentiment avec BERT (Faux : c'est le rôle de pipeline().)

**Explication.** Les AutoClasses déduisent l'architecture à partir du nom ou du chemin du modèle. Pour une tâche clé en main, on utilise pipeline('sentiment-analysis').

**Sources :**
- « Crée automatiquement un BertModel » : *Deep Learning — Transformers (PDF), p. 26*


### Projet UniMER / MELD


#### DL-34 : réponse **B, C**

Dans MELD, la classe « neutral » représente environ 47 % des énoncés. Quelles conclusions sont correctes ? (2 réponses)

- ❌ **A.** L'exactitude reste la meilleure métrique sur des données déséquilibrées (Faux : elle est trompeuse ici.)
- ✅ **B.** Prédire toujours « neutral » donne ≈ 47 % d'exactitude sans rien comprendre (Vrai.)
- ✅ **C.** La macro-F1, qui donne le même poids à chaque classe, révèle ce biais (Vrai (macro-F1 ≈ 10 % pour cette baseline).)
- ❌ **D.** Il faut rééquilibrer le jeu de test pour une évaluation honnête (Faux : le déséquilibre est conservé volontairement.)

**Explication.** Baseline « toujours neutre » : exactitude ≈ 47 %, mais macro-F1 ≈ 10 %. Le projet garde volontairement le déséquilibre naturel, car c'est le problème étudié.

**Sources :**
- « Un modèle qui répond toujours « neutre » obtient donc environ 47 % d'exactitude sans rien comprendre aux émotions. » : *Deep Learning — Notebook cours_UniMER*
- « Réponse attendue : la macro-F1, qui donne le même poids à chaque classe. » : *Deep Learning — Notebook cours_UniMER*


#### DL-35 : réponse **B**

Une matrice W₀ de taille 3840×3840 est adaptée par LoRA de rang r = 64. Combien de paramètres sont entraînés pour cette matrice ? (1 réponse)

- ❌ **A.** 14 745 600 (d×k) (Faux : c'est la matrice complète.)
- ✅ **B.** 491 520 (r(d+k)) (Vrai (≈ 3 % de d×k).)
- ❌ **C.** 245 760 (r×d) (Faux : on oublie A ou B.)
- ❌ **D.** 4 096 (r²) (Faux.)

**Explication.** ΔW = B·A, avec B ∈ ℝ^(d×r) et A ∈ ℝ^(r×k), soit r(d+k) = 64 × 7680 = 491 520 paramètres, environ 3,3 % de d×k = 14,7 M.

**Sources :**
- « Le nombre de paramètres passe de $d \times k$ à $r(d + k)$. » : *Deep Learning — Notebook cours_UniMER*
- « pour une matrice carrée, LoRA ne garde qu'environ 3 % des paramètres. » : *Deep Learning — Notebook cours_UniMER*


#### DL-36 : réponse **A, B, D**

À propos de LoRA dans le TP MELD, quelles affirmations sont correctes ? (3 réponses)

- ✅ **A.** Le modèle de base est gelé ; seules A et B sont entraînées (Vrai.)
- ✅ **B.** Avec r = 8 et alpha = 16, l'échelle vaut alpha / r = 2 (Vrai.)
- ❌ **C.** LoRA réentraîne toutes les matrices, mais avec un pas plus petit (Faux.)
- ✅ **D.** B est initialisée à 0, donc au départ ΔW = 0 (Vrai : le modèle part exactement du modèle d'origine (justification attendue dans le projet).)

**Explication.** Initialiser B = 0 garantit que l'adaptation part du modèle pré-entraîné intact (question de l'étape 4 du projet).

**Sources :**
- « Seules les matrices A et B sont entraînées. » : *Deep Learning — Notebook TP_CPU_MELD*
- « donc l'échelle vaut `alpha / r = 2` » : *Deep Learning — Notebook TP_CPU_MELD*
- « Expliquer en quelques lignes pourquoi B est initialisé à zéro. » : *Deep Learning — Énoncé projet UniMER (DOCX)*


#### DL-37 : réponse **A, D**

Que fait le pooling d'attention par prototypes de classe (UniMER) ? (2 réponses)

- ✅ **A.** Chaque classe a une tête d'attention pilotée par un prototype pₖ (Vrai.)
- ❌ **B.** Il remplace le modèle de langue par un petit CNN plus rapide (Faux.)
- ❌ **C.** Si tous les prototypes sont identiques, les têtes restent différenciées (Faux : c'est justement le cas d'effondrement des têtes.)
- ✅ **D.** Il évite que toutes les têtes regardent les mêmes tokens (Vrai (souvent ceux des émotions majoritaires).)

**Explication.** αₜ⁽ᵏ⁾ = softmax(pₖᵀ tanh(Wₕhₜ + b)) et cₖ = Σ αₜ⁽ᵏ⁾hₜ. Si les prototypes sont identiques, toutes les têtes donnent les mêmes poids : c'est l'« effondrement des têtes ».

**Sources :**
- « L'article attribue à chaque classe une tête dédiée, pilotée par un vecteur prototype » : *Deep Learning — Notebook cours_UniMER*
- « Ce cas illustre l'effondrement des têtes que l'article cherche à éviter. » : *Deep Learning — Notebook cours_UniMER*


#### DL-38 : réponse **B, D**

Pondération par « nombre effectif d'exemples » : wₖ = (1−β)/(1−β^nₖ) avec β = 0,9999. Quelles affirmations sont correctes ? (2 réponses)

- ❌ **A.** Toutes les classes reçoivent le même poids, car β est proche de 1 (Faux : β proche de 1 rend justement le poids sensible à nₖ.)
- ✅ **B.** Les classes rares (peur, dégoût) reçoivent un poids plus élevé (Vrai.)
- ❌ **C.** Cette pondération remplace la cross-entropy par une autre perte (Faux : elle pondère la cross-entropy.)
- ✅ **D.** Une erreur sur « fear » coûte plus cher qu'une erreur sur « neutral » (Vrai.)

**Explication.** Quand nₖ est petit, 1−β^nₖ est petit, donc wₖ est grand. On l'utilise avec une cross-entropy pondérée, un lissage des étiquettes (ε = 0,15) et une régularisation KL (λ = 0,02).

**Sources :**
- « Les émotions rares reçoivent un poids plus élevé. » : *Deep Learning — Notebook cours_UniMER*


#### DL-39 : réponse **A, C, D**

Quelles précautions d'analyse sont soulignées dans le cours UniMER ? (3 réponses)

- ✅ **A.** Les petits effectifs de test rendent le F1 par classe très instable (Vrai.)
- ❌ **B.** Un écart de 2 points sur une seule graine prouve qu'une méthode est meilleure (Faux : une seule graine ne prouve rien.)
- ✅ **C.** Les moyennes sur plusieurs graines sont plus fiables que la meilleure graine (Vrai.)
- ✅ **D.** Les méthodes antérieures n'ont pas été réentraînées dans les mêmes conditions (Vrai.)

**Explication.** Il faut toujours donner la moyenne ± l'écart-type sur au moins 3 graines, et éventuellement faire un test de Welch.

**Sources :**
- « Un seul exemple change le F1 de plusieurs points. » : *Deep Learning — Notebook cours_UniMER*
- « Les moyennes sur cinq graines sont plus fiables, même si elles sont plus basses. » : *Deep Learning — Notebook cours_UniMER*


#### DL-40 : réponse **D**

Pourquoi l'ablation « sans captioning multimodal » fait-elle perdre 14,1 points sur AkaCE mais seulement 2,7 sur MELD ? (1 réponse)

- ❌ **A.** Parce que MELD ne contient pas de texte, seulement des vidéos (Faux : MELD contient les transcriptions.)
- ❌ **B.** Parce que les dialogues d'AkaCE sont bien plus longs que ceux de MELD (Faux.)
- ❌ **C.** Parce que le captioning est désactivé sur MELD dans l'article (Faux.)
- ✅ **D.** Parce qu'en akan le texte est limité : prosodie et visages en disent plus (Vrai.)

**Explication.** L'apport d'une modalité dépend de ce que le texte seul ne capture pas. Ce point se rattache à l'idée du « langage comme interface universelle ».

**Sources :**
- « en akan, les données textuelles sont limitées, et la prosodie et les expressions apportent davantage d'information. » : *Deep Learning — Notebook cours_UniMER*

