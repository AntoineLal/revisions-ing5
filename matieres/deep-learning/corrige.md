# Deep Learning : corrigé commenté

> Chaque réponse est justifiée par une ou plusieurs **citations du support de cours** (fichier et page ou slide) pour que vous puissiez vérifier vous-même. « Hors support » signale une connaissance générale qui ne figure pas dans les supports : à vérifier avec plus de prudence.


## Cours


### Introduction & histoire


#### DL-01 : réponse **A, B, C**

Quels facteurs expliquent l'essor récent du deep learning selon le cours ? (3 réponses)

- ✅ **A.** Une grande quantité de données (Vrai.)
- ✅ **B.** La puissance de calcul (CPU, GPU) (Vrai.)
- ✅ **C.** La puissance des algorithmes (Vrai.)
- ❌ **D.** La disparition des fonctions de coût (Faux : on minimise toujours une fonction de coût.)

**Explication.** Les trois moteurs cités par le cours sont les données, le calcul et les algorithmes.

**Sources :**
- « Une grande quantité de données. • Puissance de calcul (CPU, GPU). • Puissance d’algorithmes. » : *Deep Learning — Cours 1 : Introduction (PDF), p. 6*


#### DL-02 : réponse **B**

Qu'ont démontré Minsky et Papert en 1969 ? (1 réponse)

- ❌ **A.** Que le perceptron pouvait tout apprendre (Faux.)
- ✅ **B.** Que le perceptron n'était pas capable de représenter de nombreux problèmes importants (non linéairement séparables) (Vrai.)
- ❌ **C.** L'invention de la rétropropagation (Faux : la rétropropagation date de 1986.)
- ❌ **D.** L'invention des réseaux de Hopfield (Faux : Hopfield, 1982.)

**Explication.** Un perceptron simple ne sépare que des classes linéairement séparables (il échoue sur XOR). Ce résultat a contribué au « long silence ». En 1986, les perceptrons multicouches ont résolu ces problèmes.

**Sources :**
- « 1969 : Minsky et Papert ont démontré que le modèle du perceptron n'était pas capable de représenter de nombreux problèmes importants. » : *Deep Learning — Cours 1 : Introduction (PDF), p. 9*
- « 1986 : Les problèmes non linéairement séparables pouvaient être résolus par des perceptrons multicouches. » : *Deep Learning — Cours 1 : Introduction (PDF), p. 10*


#### DL-03 : réponse **A**

Sur quelle théorie Rosenblatt s'est-il appuyé pour le perceptron (1957) ? (1 réponse)

- ✅ **A.** La théorie de Hebb : deux neurones excités conjointement renforcent leur lien synaptique (Vrai.)
- ❌ **B.** La théorie de l'information de Shannon (Faux.)
- ❌ **C.** Le théorème de Bayes (Faux.)
- ❌ **D.** La descente de gradient stochastique (Faux.)

**Explication.** La règle de Hebb (1949) illustre la plasticité synaptique, c'est-à-dire l'apprentissage par renforcement des connexions.

**Sources :**
- « lorsque deux neurones biologiques sont excités conjointement, ils renforcent leur lien synaptique. » : *Deep Learning — Cours 1 : Introduction (PDF), p. 11*


### Réseaux de neurones & entraînement


#### DL-04 : réponse **A, C**

Quels sont les rôles des couches d'un perceptron multicouche ? (2 réponses)

- ✅ **A.** Les couches cachées effectuent des transformations non linéaires via les poids, les biais et les fonctions d'activation (Vrai.)
- ❌ **B.** La couche d'entrée calcule la fonction de coût (Faux : la couche d'entrée reçoit simplement le vecteur x.)
- ✅ **C.** La couche de sortie génère la prédiction finale y (Vrai.)
- ❌ **D.** Les couches cachées stockent les données d'entraînement (Faux.)

**Explication.** Entrée = données brutes x ; couches cachées = transformations non linéaires ; sortie = prédiction ŷ.

**Sources :**
- « Couches cachées : effectuent des transformations non-linéaires via les poids, les biais et les fonctions d'activation. » : *Deep Learning — Cours 1 : Introduction (PDF), p. 15*


#### DL-05 : réponse **A, B**

Quelle fonction de coût utiliser selon la tâche ? (2 réponses)

- ✅ **A.** MSE pour la régression (Vrai.)
- ✅ **B.** Cross-entropy (LogLoss) pour la classification binaire ou multiclasse (Vrai.)
- ❌ **C.** MSE obligatoire pour la classification multiclasse (Faux.)
- ❌ **D.** Cross-entropy pour prédire un prix en euros (Faux : c'est une régression.)

**Explication.** Régression → MSE ; classification → (binary/categorical) cross-entropy.

**Sources :**
- « MSE (Mean Squared Error) : utilisée principalement pour les problèmes de régression. » : *Deep Learning — Cours 1 : Introduction (PDF), p. 17*
- « Cross-Entropy (Logloss): Utilisée en classification binaire ou multiclasses. » : *Deep Learning — Cours 1 : Introduction (PDF), p. 17*


#### DL-06 : réponse **A, C, D**

Dans l'entraînement d'un réseau par descente de gradient, quelles affirmations sont correctes ? (3 réponses)

- ✅ **A.** On initialise les poids à de petites valeurs proches de 0, mais pas à 0 (Vrai (des poids tous nuls donneraient des neurones identiques).)
- ❌ **B.** La propagation avant va de la sortie vers l'entrée (Faux : la propagation avant va de l'entrée vers la sortie.)
- ✅ **C.** La rétropropagation met à jour les poids selon leur responsabilité dans l'erreur (Vrai.)
- ✅ **D.** Une époque correspond à un passage complet du jeu d'entraînement dans le réseau (Vrai.)

**Explication.** Les étapes du cours : initialisation aléatoire avec de petites valeurs, propagation avant (de gauche à droite), calcul de l'erreur, rétropropagation (de droite à gauche), mise à jour par observation ou par lot, puis on répète sur plusieurs époques.

**Sources :**
- « Initialisez aléatoirement les poids à de petites valeurs proches de 0 (mais pas 0). » : *Deep Learning — Cours 1 : Introduction (PDF), p. 24*
- « Mettez à jour les poids en fonction de leur responsabilité dans l'erreur. » : *Deep Learning — Cours 1 : Introduction (PDF), p. 24*
- « Lorsque l'ensemble de données d'entraînement est passé à travers le RNA, cela constitue une époque. » : *Deep Learning — Cours 1 : Introduction (PDF), p. 24*


#### DL-07 : réponse **A, B**

À propos du pas d'apprentissage α, quelles affirmations sont correctes ? (2 réponses)

- ✅ **A.** Un α faible ralentit la convergence (Vrai.)
- ✅ **B.** Un α élevé peut provoquer des oscillations autour des minima (Vrai.)
- ❌ **C.** α n'a aucune influence sur l'entraînement (Faux.)
- ❌ **D.** Un α élevé garantit d'atteindre le minimum global (Faux.)

**Explication.** α règle l'amplitude des mises à jour. Trop petit : on converge lentement. Trop grand : on oscille, voire on diverge.

**Sources :**
- « Une valeur faible pour α ralentit la convergence » : *Deep Learning — Cours 1 : Introduction (PDF), p. 25*


#### DL-08 : réponse **A, B**

Quelles techniques de régularisation sont décrites dans le cours ? (2 réponses)

- ✅ **A.** Le dropout : désactiver aléatoirement un pourcentage de neurones pendant l'entraînement (Vrai.)
- ✅ **B.** Le weight decay : ajouter une pénalité sur la taille des poids dans la fonction de perte (Vrai.)
- ❌ **C.** Augmenter le pas d'apprentissage (Faux.)
- ❌ **D.** Supprimer la couche de sortie (Faux.)

**Explication.** Les deux techniques limitent le surapprentissage et améliorent la généralisation.

**Sources :**
- « Le dropout est une technique de régularisation qui consiste à désactiver aléatoirement un certain pourcentage de neurones pendant l'entraînement » : *Deep Learning — Cours 1 : Introduction (PDF), p. 25*
- « Le weight decay est une technique de régularisation qui ajoute une pénalité sur la taille des poids » : *Deep Learning — Cours 1 : Introduction (PDF), p. 25*


#### DL-09 : réponse **A**

Mettre à jour les poids après CHAQUE observation plutôt qu'après un lot correspond à : (1 réponse)

- ✅ **A.** La descente de gradient stochastique (mise à jour par observation) (Vrai.)
- ❌ **B.** La descente de gradient par lot (batch) (Faux.)
- ❌ **C.** Le dropout (Faux.)
- ❌ **D.** Le padding (Faux.)

**Explication.** Stochastique (SGD) : une mise à jour par exemple. Batch : une mise à jour par lot ou par passage complet. Mini-batch : un compromis entre les deux. Attention : la slide parle par erreur d'« Apprentissage par Renforcement » pour la mise à jour par observation, il s'agit en fait d'apprentissage en ligne (stochastique).

**Sources :**
- « mettez à jour les poids après chaque observation » : *Deep Learning — Cours 1 : Introduction (PDF), p. 24*


### Perceptron, activations & coût


#### DL-10 : réponse **A**

Pour un perceptron z = w₁x₁ + w₂x₂ + b, où se trouve la frontière de décision ? (1 réponse)

- ✅ **A.** Là où z = 0 (Vrai.)
- ❌ **B.** Là où z = 1 (Faux.)
- ❌ **C.** Là où la sigmoïde vaut 1 (Faux.)
- ❌ **D.** Là où x₁ = x₂ (Faux.)

**Explication.** z = 0 ⇔ σ(z) = 0,5. Plus on s'éloigne de la frontière, plus σ(z) tend vers 0 ou 1.

**Sources :**
- « La frontière de décision correspond aux valeurs de x1 et x2 pour lesquelles z=0. » : *Deep Learning — Cours 2 : Perceptron (PDF), p. 4*


#### DL-11 : réponse **C**

Quelle est la sortie approximative de la sigmoïde pour z = 1,4 ? (1 réponse)

- ❌ **A.** ≈ 10 % (Faux : c'est la valeur pour z = −2,1.)
- ❌ **B.** ≈ 50 % (Faux : c'est la valeur pour z = 0.)
- ✅ **C.** ≈ 80 % (Vrai.)
- ❌ **D.** ≈ 140 % (Faux : une sigmoïde ne dépasse jamais 1.)

**Explication.** σ(1,4) = 1/(1 + e^−1,4) ≈ 0,80. Pour z = −2,1, on obtient ≈ 0,10. La sigmoïde transforme z en probabilité, entre 0 et 1.

**Sources :**
- « pour z=1,4 on a a(z)=80% et pour z=−2,1 on a a(z)=10%. » : *Deep Learning — Cours 2 : Perceptron (PDF), p. 5*


#### DL-12 : réponse **A, B, C**

Quelles affirmations sur les fonctions d'activation sont correctes ? (3 réponses)

- ✅ **A.** La sigmoïde donne une sortie dans (0,1) et souffre du gradient qui disparaît (Vrai.)
- ✅ **B.** Tanh donne une sortie dans (−1,1) (Vrai.)
- ✅ **C.** ReLU est linéaire pour les valeurs positives et nulle pour les négatives ; elle peut produire des « neurones morts » (Vrai.)
- ❌ **D.** ReLU donne toujours une sortie entre 0 et 1 (Faux : ReLU n'est pas bornée en haut.)

**Explication.** Sigmoïde (0,1) : sert pour les probabilités, mais son gradient s'évanouit. Tanh (−1,1) : centrée en 0. ReLU = max(0,z) : converge vite, mais présente le problème du « ReLU mourant ».

**Sources :**
- « Problème de gradient qui disparaît lors de l'entraînement. » : *Deep Learning — Cours 2 : Perceptron (PDF), p. 6*
- « ReLU mourant : Les neurones peuvent cesser de se mettre à jour pour des valeurs négatives. » : *Deep Learning — Cours 2 : Perceptron (PDF), p. 6*


#### DL-13 : réponse **A, B**

Pourquoi passe-t-on au logarithme de la vraisemblance (log-likelihood) ? (2 réponses)

- ✅ **A.** Le produit de nombreuses probabilités tend vers 0 (problème numérique) (Vrai.)
- ✅ **B.** Le log transforme le produit en somme et conserve l'ordre (fonction croissante) (Vrai.)
- ❌ **C.** Le log rend la fonction non convexe (Faux : la LogLoss est convexe.)
- ❌ **D.** Le log supprime le besoin de descente de gradient (Faux.)

**Explication.** Maximiser la vraisemblance revient à maximiser la log-vraisemblance. On minimise ensuite la LogLoss, qui vaut −1/M × la log-vraisemblance.

**Sources :**
- « La solution consiste à utiliser le logarithme, car le log transforme le produit en somme. » : *Deep Learning — Cours 2 : Perceptron (PDF), p. 9*
- « maximiser la vraisemblance est équivalent à maximiser le log-vraisemblance » : *Deep Learning — Cours 2 : Perceptron (PDF), p. 9*


#### DL-14 : réponse **A**

En descente de gradient, si la dérivée de la fonction de coût par rapport à w est NÉGATIVE, il faut : (1 réponse)

- ✅ **A.** Augmenter w (Vrai.)
- ❌ **B.** Diminuer w (Faux.)
- ❌ **C.** Ne pas modifier w (Faux.)
- ❌ **D.** Réinitialiser w à 0 (Faux.)

**Explication.** w ← w − α·∂L/∂w : si la dérivée est négative, w augmente. On descend la pente vers le minimum, ce qui suppose une fonction convexe comme la LogLoss.

**Sources :**
- « Si la dérivée est négative, alors w doit augmenter » : *Deep Learning — Cours 2 : Perceptron (PDF), p. 13*


#### DL-15 : réponse **A**

Pourquoi la convexité de la fonction de coût est-elle importante pour la descente de gradient ? (1 réponse)

- ✅ **A.** Une fonction convexe possède un seul minimum, que la descente de gradient peut atteindre (Vrai.)
- ❌ **B.** Une fonction convexe n'a pas de dérivée (Faux.)
- ❌ **C.** La convexité rend l'apprentissage plus lent (Faux.)
- ❌ **D.** Elle n'a aucune importance (Faux.)

**Explication.** Le cours rappelle que la LogLoss est convexe. Les réseaux profonds, eux, ont une fonction de coût non convexe, avec des minima locaux.

**Sources :**
- « Il est nécessaire que la fonction soit convexe (c'est-à-dire qu'elle possède un seul minimum). La fonction LogLoss est une fonction convexe. » : *Deep Learning — Cours 2 : Perceptron (PDF), p. 13*


### CNN


#### DL-16 : réponse **A, B**

Quelles affirmations sur la convolution 2D sont correctes ? (2 réponses)

- ✅ **A.** On déplace une fenêtre (kernel) sur l'image et on effectue une multiplication terme à terme (Hadamard) puis une somme (Vrai.)
- ✅ **B.** Le stride (pas) est le pas avec lequel on déplace la fenêtre (Vrai.)
- ❌ **C.** La convolution relie chaque pixel à tous les neurones de la couche suivante (Faux : ça, c'est une couche dense (fully connected).)
- ❌ **D.** Une convolution augmente toujours la taille de l'image (Faux : la sortie a la même taille (padding « same ») ou est plus petite.)

**Explication.** Le kernel (filtre) partage ses poids sur toute l'image : on obtient beaucoup moins de paramètres qu'avec une couche dense. Le stride et le padding contrôlent la taille de la sortie.

**Sources :**
- « Multiplication avec un kernel (multiplication d’ Hadamard) » : *Deep Learning — CNN (PPTX), slide 5*
- « C’est le pas avec lequel on déplace notre fenêtre » : *Deep Learning — CNN (PPTX), slide 7*


#### DL-17 : réponse **B**

Une image 32×32 est convoluée avec un filtre 5×5, sans padding, avec un stride de 1. Quelle est la taille de la sortie ? (1 réponse)

- ❌ **A.** 32×32 (Faux : il faudrait un padding de 2.)
- ✅ **B.** 28×28 (Vrai.)
- ❌ **C.** 27×27 (Faux.)
- ❌ **D.** 16×16 (Faux : ce serait le cas avec un stride de 2 et un padding.)

**Explication.** Taille de sortie = (n + 2p − f)/s + 1 = (32 + 0 − 5)/1 + 1 = 28. Avec un padding « same » (p = 2), la sortie resterait en 32×32.

**Sources :**
- « La sortie a la même taille que l’image en entrée » : *Deep Learning — CNN (PPTX), slide 7*
- *Hors support de cours (connaissance générale / documentation officielle)* : Formule (n + 2p − f)/s + 1 (non écrite dans les slides)


#### DL-18 : réponse **A**

Quel est le rôle du max pooling ? (1 réponse)

- ✅ **A.** Réduire la taille des cartes de caractéristiques en gardant la valeur maximale de chaque fenêtre (Vrai.)
- ❌ **B.** Augmenter le nombre de paramètres (Faux : le pooling n'a aucun paramètre.)
- ❌ **C.** Normaliser les pixels entre 0 et 1 (Faux.)
- ❌ **D.** Remplacer la fonction d'activation (Faux.)

**Explication.** Le pooling sous-échantillonne : il réduit le calcul et apporte une certaine invariance aux petites translations. Il n'a pas de paramètres à apprendre.

**Sources :**
- « Réduire la taille des convolutions Maxpooling : Valeur maximal de la matrice » : *Deep Learning — CNN (PPTX), slide 12*


#### DL-19 : réponse **A, B**

Pourquoi utiliser un CNN plutôt qu'un réseau entièrement connecté pour des images ? (2 réponses)

- ✅ **A.** Un réseau dense sur des pixels a un nombre de paramètres énorme (Vrai.)
- ✅ **B.** Les filtres convolutifs partagent leurs poids et exploitent la structure locale de l'image (Vrai.)
- ❌ **C.** Un CNN n'a pas besoin de fonction de coût (Faux.)
- ❌ **D.** Un CNN ne fonctionne que sur des images en noir et blanc (Faux : la convolution 3D gère les canaux RGB.)

**Explication.** Une image 1000×1000 reliée à 1000 neurones demande environ 10⁹ poids : c'est l'idée des slides « Pourquoi le CNN ? ». Le partage de poids réduit massivement ce nombre.

**Sources :**
- « Pour un réseau totalement connecté pour 1000 neurones » : *Deep Learning — CNN (PPTX), slide 2*


### RNN & LSTM


#### DL-20 : réponse **A, B**

Quelles affirmations décrivent le RNN standard ? (2 réponses)

- ✅ **A.** Il possède un état caché hₜ mis à jour à chaque pas de temps (Vrai.)
- ✅ **B.** C'est une chaîne de modules (cellules) répétés (Vrai.)
- ❌ **C.** Il traite tous les mots d'une phrase en parallèle, comme un Transformer (Faux : le traitement est séquentiel.)
- ❌ **D.** Il n'a aucun problème de gradient (Faux : il souffre du vanishing gradient.)

**Explication.** hₜ = f(W·xₜ + U·hₜ₋₁ + b) : les mêmes poids sont appliqués à chaque pas. Le traitement est séquentiel, et le gradient peut disparaître sur les longues séquences.

**Sources :**
- « Le RNN standard a un etat caché et est actualisé par la formule ht. » : *Deep Learning — RNN-LSTM (PDF), p. 5*
- « Le RNN est une chaine de mudules (cellules). » : *Deep Learning — RNN-LSTM (PDF), p. 5*


#### DL-21 : réponse **A**

Quelle nouveauté le LSTM introduit-il par rapport au RNN ? (1 réponse)

- ✅ **A.** Un état de cellule cₜ qui permet de se souvenir d'informations sur de longues périodes, contrôlé par des portes (Vrai.)
- ❌ **B.** La suppression de l'état caché (Faux.)
- ❌ **C.** Le traitement parallèle de la séquence (Faux.)
- ❌ **D.** Une couche de convolution (Faux.)

**Explication.** LSTM = cₜ (mémoire long terme) + hₜ + trois portes sigmoïdes (oubli, entrée, sortie), qui décident ce qu'on garde ou ce qu'on oublie du passé.

**Sources :**
- « Introduction d’une nouvelle variable ct qui permet de se souvenir des informations pendant de longues périodes. » : *Deep Learning — RNN-LSTM (PDF), p. 9*


#### DL-22 : réponse **A, B, C**

Associez correctement les portes du LSTM. (3 réponses)

- ✅ **A.** Porte d'oubli : pondère la mémoire passée cₜ₋₁ (Vrai.)
- ✅ **B.** Porte d'entrée : utilise, ignore ou module les nouvelles informations selon leur importance (Vrai.)
- ✅ **C.** Porte de sortie : pondère la mise à jour de l'état caché hₜ (Vrai.)
- ❌ **D.** Porte de sortie : choisit le prochain mot du vocabulaire (Faux : c'est la couche Dense + softmax qui choisit le mot.)

**Explication.** cₜ = fₜ⊙cₜ₋₁ + iₜ⊙c̃ₜ ; hₜ = oₜ⊙tanh(cₜ).

**Sources :**
- « La solution est la pondération de la mémoire passée représentée par ct » : *Deep Learning — RNN-LSTM (PDF), p. 10*
- « permet d’utiliser, ignorer ou à moduler les informations entrées selon leur importance » : *Deep Learning — RNN-LSTM (PDF), p. 11*
- « porte de sortie est rajoutée pour pondérer la mise à jour de l’etat caché ht » : *Deep Learning — RNN-LSTM (PDF), p. 12*


#### DL-23 : réponse **A**

Une porte d'oubli vaut fₜ = 0,9 sur une composante où cₜ₋₁ = 0,2. Quelle part de la mémoire passée est conservée ? (1 réponse)

- ✅ **A.** 0,18 (Vrai.)
- ❌ **B.** 0,9 (Faux : c'est la valeur de la porte, pas de la mémoire conservée.)
- ❌ **C.** 1,1 (Faux : c'est une somme, pas un produit.)
- ❌ **D.** 0,02 (Faux.)

**Explication.** fₜ × cₜ₋₁ = 0,9 × 0,2 = 0,18. C'est d'ailleurs une valeur de l'exemple numérique de la slide « Porte d'oubli ».

**Sources :**
- « 0,2 -0,4 0,75 0,83 0,9 0,01 0,3 0,95 0,18 » : *Deep Learning — RNN-LSTM (PDF), p. 10*


#### DL-24 : réponse **A**

Dans le notebook LSTM, pourquoi applique-t-on du padding aux séquences ? (1 réponse)

- ✅ **A.** Parce que les réseaux LSTM nécessitent des entrées de même longueur (matrice rectangulaire) (Vrai.)
- ❌ **B.** Pour supprimer les mots vides (Faux.)
- ❌ **C.** Pour traduire les phrases (Faux.)
- ❌ **D.** Pour augmenter la taille du vocabulaire (Faux.)

**Explication.** pad_sequences ajoute des 0 à la fin (padding='post') ou au début ('pre'). L'indice 0 est réservé au padding, d'où vocab_size = len(word_index) + 1.

**Sources :**
- « Les réseaux LSTM nécessitent des entrées de » : *Deep Learning — Notebook Cours_LSTM_NLP*


#### DL-25 : réponse **A, B**

Pourquoi transforme-t-on les indices de mots en vecteurs via une couche Embedding ? (2 réponses)

- ✅ **A.** Les entiers eux-mêmes n'ont pas de sens mathématique (Vrai.)
- ✅ **B.** Le modèle peut apprendre des relations sémantiques : des mots similaires obtiennent des vecteurs proches (Vrai.)
- ❌ **C.** Pour réduire le nombre de phrases (Faux.)
- ❌ **D.** Pour obtenir un vecteur one-hot de la taille du vocabulaire (Faux : c'est l'inverse.)

**Explication.** L'Embedding est une table apprise de taille vocab_size × embedding_dim. Elle produit des vecteurs denses et de petite dimension, contrairement au one-hot, creux et de grande dimension.

**Sources :**
- « Les entiers eux-mêmes n'ont pas de sens mathématique. » : *Deep Learning — Notebook Cours_LSTM_NLP*


#### DL-26 : réponse **A, B, C**

Associez les architectures séquentielles à leurs exemples. (3 réponses)

- ✅ **A.** One-to-many : génération de texte (Vrai.)
- ✅ **B.** Many-to-one : analyse de sentiment (Vrai.)
- ✅ **C.** Many-to-many : traduction, sous-titrage (Vrai.)
- ❌ **D.** Many-to-one : traduction mot à mot (Faux : la traduction produit une séquence.)

**Explication.** Le nom indique le type d'entrée et de sortie : une séquence ou une valeur unique.

**Sources :**
- « Génération de texte » : *Deep Learning — Notebook Cours_LSTM_NLP*
- « Analyse de sentiment » : *Deep Learning — Notebook Cours_LSTM_NLP*


### Transformers & BERT


#### DL-27 : réponse **A**

Quel était le problème principal des architectures encodeur–décodeur à base de RNN ? (1 réponse)

- ✅ **A.** Le dernier état de l'encodeur, un vecteur de taille fixe, doit résumer tout le texte, ce qui rend difficiles les longues phrases (Vrai.)
- ❌ **B.** Elles n'avaient pas de décodeur (Faux.)
- ❌ **C.** Elles traitaient tous les tokens en parallèle (Faux.)
- ❌ **D.** Elles n'utilisaient pas d'embeddings (Faux.)

**Explication.** Le goulot d'étranglement du vecteur de contexte est corrigé par l'attention : le décodeur consulte toutes les étapes de l'encodeur.

**Sources :**
- « Le dernier état de l’encodeur (un vecteur de taille fixe) représente la totalité du texte en entrée, ce qui rend difficile la gestion de longues phrases. » : *Deep Learning — Transformers (PDF), p. 7*
- « Toute l’information ne provient pas uniquement de la fin de l’encodeur, mais de toutes les étapes de l’encodeur. » : *Deep Learning — Transformers (PDF), p. 8*


#### DL-28 : réponse **A**

Dans l'attention encodeur–décodeur (cross-attention), d'où viennent Q, K et V ? (1 réponse)

- ✅ **A.** Q du décodeur ; K et V de l'encodeur (Vrai.)
- ❌ **B.** Q, K et V de l'encodeur (Faux.)
- ❌ **C.** Q de l'encodeur ; K et V du décodeur (Faux : c'est inversé.)
- ❌ **D.** Q, K et V du décodeur (Faux : ce serait de la self-attention.)

**Explication.** Le décodeur « interroge » (Q) les représentations de l'encodeur (K, V).

**Sources :**
- « Encodeur : On récupère les keys et les values. » : *Deep Learning — Transformers (PDF), p. 9*
- « Décodeur : On récupère les queries. » : *Deep Learning — Transformers (PDF), p. 9*


#### DL-29 : réponse **A**

Remettez dans l'ordre les étapes de la scaled dot-product attention. (1 réponse)

- ✅ **A.** MatMul(Q,Kᵀ) → normalisation (÷√dₖ) → softmax → MatMul avec V (Vrai.)
- ❌ **B.** Softmax → MatMul(Q,Kᵀ) → MatMul avec V → normalisation (Faux.)
- ❌ **C.** MatMul avec V → softmax → MatMul(Q,Kᵀ) (Faux.)
- ❌ **D.** Normalisation → MatMul(K,V) → softmax(Q) (Faux.)

**Explication.** Attention(Q,K,V) = softmax(QKᵀ/√dₖ)·V.

**Sources :**
- « Matmul : Produit scalaire entre les Q (queries) et les keys. » : *Deep Learning — Transformers (PDF), p. 11*
- « Softmax : Identifier les informations importantes (les poids de l’attention). » : *Deep Learning — Transformers (PDF), p. 11*


#### DL-30 : réponse **A, B, C**

Quelles affirmations sur les Transformers sont correctes ? (3 réponses)

- ✅ **A.** Ils traitent les mots simultanément plutôt que séquentiellement (Vrai.)
- ✅ **B.** La multi-head attention permet d'apprendre plusieurs facteurs de décision indépendants (Vrai.)
- ✅ **C.** Le positional encoding est indispensable car les tokens sont traités simultanément (Vrai.)
- ❌ **D.** Le « vecteur de contexte » unique est une composante centrale du Transformer (Faux.)

**Explication.** Le vecteur de contexte unique appartient aux encodeurs–décodeurs RNN classiques. C'est d'ailleurs la réponse au QCM de la slide 28 : « lequel n'est pas une composante du Transformer ? ».

**Sources :**
- « Les Transformers traitent simultanément les mots au lieu de les traiter séquentiellement. » : *Deep Learning — Transformers (PDF), p. 12*
- « Cela permet au système d’apprendre plusieurs facteurs de décision indépendants, au lieu de tout moyenner dans une seule attention. » : *Deep Learning — Transformers (PDF), p. 14*


#### DL-31 : réponse **A**

À quoi sert la Masked Multi-Head Attention du décodeur ? (1 réponse)

- ✅ **A.** Empêcher les tokens de voir les positions futures, ce qui est utile pour la génération (Vrai.)
- ❌ **B.** Masquer 15 % des mots comme dans BERT (Faux : ça, c'est le MLM de BERT (pré-entraînement).)
- ❌ **C.** Supprimer les tokens de padding du vocabulaire (Faux.)
- ❌ **D.** Accélérer la tokenisation (Faux.)

**Explication.** Le masque causal garantit que la prédiction du token t ne dépend que des tokens < t.

**Sources :**
- « Un mécanisme d’attention qui empêche certains tokens de "voir" ceux qui suivent, en masquant les positions futures » : *Deep Learning — Transformers (PDF), p. 16*


#### DL-32 : réponse **A, B, C**

Quelles affirmations sur BERT sont correctes ? (3 réponses)

- ✅ **A.** C'est la partie encodeur d'un Transformer (Vrai.)
- ✅ **B.** Il est pré-entraîné à prédire des mots masqués (15 %) et à dire si deux phrases se suivent (Vrai.)
- ✅ **C.** On peut l'adapter à une tâche par fine-tuning (NER, classification, question-réponse) (Vrai.)
- ❌ **D.** Il est très performant en traduction automatique car il possède un décodeur (Faux : le cours dit l'inverse.)

**Explication.** BERT = encodeur, donc il n'est pas fait pour générer : la traduction lui réussit mal. Variantes : CamemBERT (français), BART et T5 (encodeur–décodeur).

**Sources :**
- « Réseau formé de la partie encodeur d’un transformer » : *Deep Learning — Transformers (PDF), p. 18*
- « BERT = encodeur : pas d’utilisation très concluantes en traduction automatique. » : *Deep Learning — Transformers (PDF), p. 19*


#### DL-33 : réponse **A**

Avec Hugging Face, que fait AutoModel.from_pretrained('bert-base-cased') ? (1 réponse)

- ✅ **A.** Il crée automatiquement un BertModel pré-entraîné à partir du nom du modèle (Vrai.)
- ❌ **B.** Il entraîne BERT à partir de zéro (Faux.)
- ❌ **C.** Il tokenise un texte (Faux : c'est le rôle d'AutoTokenizer.)
- ❌ **D.** Il lance une pipeline de sentiment (Faux : c'est le rôle de pipeline().)

**Explication.** Les AutoClasses déduisent l'architecture à partir du nom ou du chemin du modèle. Pour une tâche clé en main, on utilise pipeline('sentiment-analysis').

**Sources :**
- « Crée automatiquement un BertModel » : *Deep Learning — Transformers (PDF), p. 26*


### Projet UniMER / MELD


#### DL-34 : réponse **A, B**

Dans MELD, la classe « neutral » représente environ 47 % des énoncés. Quelles conclusions sont correctes ? (2 réponses)

- ✅ **A.** Un modèle qui prédit toujours « neutral » obtient environ 47 % d'exactitude sans rien comprendre (Vrai.)
- ✅ **B.** La macro-F1, qui donne le même poids à chaque classe, révèle ce mauvais comportement (Vrai.)
- ❌ **C.** L'exactitude est la meilleure métrique sur des données déséquilibrées (Faux.)
- ❌ **D.** Il faut supprimer le déséquilibre du sous-ensemble de test (Faux : le déséquilibre est conservé volontairement.)

**Explication.** Baseline « toujours neutre » : exactitude ≈ 47 %, mais macro-F1 ≈ 10 %. Le projet garde volontairement le déséquilibre naturel, car c'est le problème étudié.

**Sources :**
- « Un modèle qui répond toujours « neutre » obtient donc environ 47 % d'exactitude sans rien comprendre aux émotions. » : *Deep Learning — Notebook cours_UniMER*
- « Réponse attendue : la macro-F1, qui donne le même poids à chaque classe. » : *Deep Learning — Notebook cours_UniMER*


#### DL-35 : réponse **B**

Une matrice W₀ de taille 3840×3840 est adaptée par LoRA de rang r = 64. Combien de paramètres sont entraînés pour cette matrice ? (1 réponse)

- ❌ **A.** 14 745 600 (soit d×k) (Faux : c'est la matrice complète.)
- ✅ **B.** 491 520 (soit r(d+k)), environ 3 % (Vrai.)
- ❌ **C.** 245 760 (soit r×d) (Faux : on oublie A ou B.)
- ❌ **D.** 64 (Faux.)

**Explication.** ΔW = B·A, avec B ∈ ℝ^(d×r) et A ∈ ℝ^(r×k), soit r(d+k) = 64 × 7680 = 491 520 paramètres, environ 3,3 % de d×k = 14,7 M.

**Sources :**
- « Le nombre de paramètres passe de $d \times k$ à $r(d + k)$. » : *Deep Learning — Notebook cours_UniMER*
- « pour une matrice carrée, LoRA ne garde qu'environ 3 % des paramètres. » : *Deep Learning — Notebook cours_UniMER*


#### DL-36 : réponse **A, B, C**

À propos de LoRA dans le TP MELD, quelles affirmations sont correctes ? (3 réponses)

- ✅ **A.** Le modèle de base est gelé ; seules les matrices A et B sont entraînées (Vrai.)
- ✅ **B.** Avec r = 8 et alpha = 16, l'échelle vaut alpha / r = 2 (Vrai.)
- ✅ **C.** B est initialisée à zéro, si bien qu'au départ ΔW = 0 et le modèle se comporte exactement comme le modèle d'origine (Vrai (justification attendue dans le projet).)
- ❌ **D.** LoRA réentraîne toutes les matrices du modèle (Faux.)

**Explication.** Initialiser B = 0 garantit que l'adaptation part du modèle pré-entraîné intact (question de l'étape 4 du projet).

**Sources :**
- « Seules les matrices A et B sont entraînées. » : *Deep Learning — Notebook TP_CPU_MELD*
- « donc l'échelle vaut `alpha / r = 2` » : *Deep Learning — Notebook TP_CPU_MELD*
- « Expliquer en quelques lignes pourquoi B est initialisé à zéro. » : *Deep Learning — Énoncé projet UniMER (DOCX)*


#### DL-37 : réponse **A, B**

Que fait le pooling d'attention par prototypes de classe (UniMER) ? (2 réponses)

- ✅ **A.** Chaque classe a une tête d'attention dédiée, pilotée par un vecteur prototype pₖ (Vrai.)
- ✅ **B.** Il évite que toutes les têtes regardent les mêmes tokens, souvent liés aux émotions majoritaires (Vrai.)
- ❌ **C.** Il remplace le modèle de langue par un CNN (Faux.)
- ❌ **D.** Si tous les prototypes sont identiques, les têtes restent bien différenciées (Faux : c'est justement le cas d'effondrement.)

**Explication.** αₜ⁽ᵏ⁾ = softmax(pₖᵀ tanh(Wₕhₜ + b)) et cₖ = Σ αₜ⁽ᵏ⁾hₜ. Si les prototypes sont identiques, toutes les têtes donnent les mêmes poids : c'est l'« effondrement des têtes ».

**Sources :**
- « L'article attribue à chaque classe une tête dédiée, pilotée par un vecteur prototype » : *Deep Learning — Notebook cours_UniMER*
- « Ce cas illustre l'effondrement des têtes que l'article cherche à éviter. » : *Deep Learning — Notebook cours_UniMER*


#### DL-38 : réponse **A, B**

Pondération par « nombre effectif d'exemples » : wₖ = (1−β)/(1−β^nₖ) avec β = 0,9999. Quelles affirmations sont correctes ? (2 réponses)

- ✅ **A.** Les classes rares (peur, dégoût) reçoivent un poids plus élevé (Vrai.)
- ✅ **B.** Une erreur sur « fear » coûte plus cher qu'une erreur sur « neutral » (Vrai.)
- ❌ **C.** Toutes les classes reçoivent le même poids (Faux.)
- ❌ **D.** Cette pondération remplace la fonction de perte (Faux : elle pondère la cross-entropy.)

**Explication.** Quand nₖ est petit, 1−β^nₖ est petit, donc wₖ est grand. On l'utilise avec une cross-entropy pondérée, un lissage des étiquettes (ε = 0,15) et une régularisation KL (λ = 0,02).

**Sources :**
- « Les émotions rares reçoivent un poids plus élevé. » : *Deep Learning — Notebook cours_UniMER*


#### DL-39 : réponse **A, B, C**

Quelles précautions d'analyse sont soulignées dans le cours UniMER ? (3 réponses)

- ✅ **A.** Les petits effectifs de test rendent le F1 par classe très instable (Vrai.)
- ✅ **B.** Les moyennes sur plusieurs graines sont plus fiables que la meilleure graine (Vrai.)
- ✅ **C.** Les méthodes antérieures n'ont pas été réentraînées dans les mêmes conditions (Vrai.)
- ❌ **D.** Un écart de 2 points sur une seule graine prouve la supériorité d'une méthode (Faux.)

**Explication.** Il faut toujours donner la moyenne ± l'écart-type sur au moins 3 graines, et éventuellement faire un test de Welch.

**Sources :**
- « Un seul exemple change le F1 de plusieurs points. » : *Deep Learning — Notebook cours_UniMER*
- « Les moyennes sur cinq graines sont plus fiables, même si elles sont plus basses. » : *Deep Learning — Notebook cours_UniMER*


#### DL-40 : réponse **A**

Pourquoi l'ablation « sans captioning multimodal » fait-elle perdre 14,1 points sur AkaCE mais seulement 2,7 sur MELD ? (1 réponse)

- ✅ **A.** En akan, les données textuelles sont limitées : la prosodie et les expressions apportent davantage d'information (Vrai.)
- ❌ **B.** MELD ne contient pas de texte (Faux.)
- ❌ **C.** AkaCE est en anglais (Faux.)
- ❌ **D.** Le captioning n'est pas utilisé sur AkaCE (Faux.)

**Explication.** L'apport d'une modalité dépend de ce que le texte seul ne capture pas. Ce point se rattache à l'idée du « langage comme interface universelle ».

**Sources :**
- « en akan, les données textuelles sont limitées, et la prosodie et les expressions apportent davantage d'information. » : *Deep Learning — Notebook cours_UniMER*

