# Deep Learning : fiches de révision

> **Pas d'annale disponible.** Le QCM d'entraînement couvre les cinq supports de cours (introduction, perceptron, CNN, RNN/LSTM, Transformers), le notebook LSTM, le TP MELD et le projet UniMER. Le nombre de bonnes réponses est indiqué entre parenthèses dans chaque question.
> Références : `Cours1 p.N` = introduction ; `Cours2 p.N` = perceptron ; `CNN slide N` (PPTX) ; `RNN p.N` = RNN-LSTM ; `TRF p.N` = Transformers.
> **Méthode conseillée** : lire d'abord le glossaire ; les sections suivent l'ordre du cours, du neurone seul jusqu'au projet. Chaque formule est accompagnée d'un exemple chiffré.

---

## 0. Glossaire (sigles et termes clés)

**Sigles**

| Sigle | Développé | En clair |
|---|---|---|
| **DL** | Deep Learning | Apprentissage avec des réseaux de neurones à plusieurs couches. |
| **RNA / ANN** | Réseau de Neurones Artificiel / Artificial Neural Network | Couches de neurones reliées par des poids. |
| **MLP** | Multi-Layer Perceptron | Perceptron multicouche : réseau dense avec couches cachées. |
| **CPU / GPU** | Central / Graphics Processing Unit | Processeur classique / carte graphique, très rapide pour le calcul matriciel. |
| **MSE** | Mean Squared Error | Erreur quadratique moyenne (régression). |
| **CE / LogLoss** | Cross-Entropy | Perte de classification : −log(probabilité donnée à la bonne classe). |
| **SGD** | Stochastic Gradient Descent | Descente de gradient avec une mise à jour par exemple. |
| **ReLU** | Rectified Linear Unit | Activation max(0, z). |
| **tanh** | tangente hyperbolique | Activation à valeurs dans (−1, 1). |
| **CNN** | Convolutional Neural Network | Réseau convolutif, adapté aux images. |
| **RGB** | Red Green Blue | Les 3 canaux de couleur d'une image. |
| **RNN** | Recurrent Neural Network | Réseau récurrent, pour les séquences. |
| **LSTM** | Long Short-Term Memory | RNN avec cellule mémoire et portes. |
| **Q, K, V** | Query, Key, Value | Requête, clé, valeur dans l'attention. |
| **BERT** | Bidirectional Encoder Representations from Transformers | Transformer encodeur seul, bidirectionnel. |
| **GPT** | Generative Pre-trained Transformer | Transformer décodeur seul, génératif. |
| **BART / T5** | — | Transformers encodeur–décodeur. |
| **NER** | Named Entity Recognition | Repérer les noms de personnes, lieux, organisations. |
| **MLM / NSP** | Masked Language Modeling / Next Sentence Prediction | Les deux tâches de pré-entraînement de BERT. |
| **HF** | Hugging Face | Bibliothèque et plateforme de modèles pré-entraînés (`transformers`). |
| **MELD** | Multimodal EmotionLines Dataset | Dialogues de la série *Friends* annotés en émotions (texte, audio, vidéo). |
| **UniMER** | — | Méthode de l'article étudié en projet pour la reconnaissance multimodale d'émotions. |
| **AkaCE** | — | Corpus d'émotions en langue **akan** (Ghana), utilisé dans l'article. |
| **LoRA** | Low-Rank Adaptation | Fine-tuning économe : on apprend une petite correction de rang faible. |
| **F1 / macro-F1** | — | Moyenne harmonique précision/rappel ; macro = moyenne des F1 de chaque classe. |
| **KL** | divergence de Kullback-Leibler | Écart entre deux lois de probabilité. |

**Termes clés**

| Terme | Définition |
|---|---|
| **Poids w / biais b** | Paramètres appris d'un neurone : z = w·x + b. |
| **Fonction d'activation** | Fonction non linéaire appliquée à z ; sans elle, empiler des couches ne servirait à rien. |
| **Fonction de coût (perte)** | Mesure de l'erreur à minimiser. |
| **Gradient** | Vecteur des dérivées de la perte par rapport aux poids : indique la direction de plus forte montée. |
| **Taux d'apprentissage α** | Taille du pas de chaque mise à jour. |
| **Époque** | Un passage complet du jeu d'entraînement dans le réseau. |
| **Batch / mini-batch** | Groupe d'exemples traités avant une mise à jour. |
| **Surapprentissage** | Le modèle apprend par cœur le train et généralise mal. |
| **Régularisation** | Technique qui limite le surapprentissage (dropout, weight decay). |
| **Convexe** | Fonction « en bol », avec un seul minimum. |
| **Kernel / filtre** | Petite matrice de poids qui glisse sur l'image dans une convolution. |
| **Stride / padding** | Pas de déplacement du filtre / bordure de zéros ajoutée autour de l'image. |
| **Feature map** | Carte de caractéristiques : sortie d'une convolution. |
| **État caché hₜ** | Mémoire d'un RNN au pas t. |
| **Embedding** | Vecteur dense appris qui représente un mot (ou un token). |
| **Padding de séquence** | Ajout de 0 pour que toutes les séquences aient la même longueur. |
| **Fine-tuning** | Continuer l'entraînement d'un modèle pré-entraîné sur sa propre tâche. |
| **Graine (seed)** | Nombre qui fixe le hasard (initialisation, ordre des données) pour reproduire une expérience. |
| **Ablation** | Retirer un composant pour mesurer ce qu'il apporte. |

---

## 1. Introduction et histoire (Cours1)

**Pourquoi le deep learning maintenant ?** Trois moteurs (p.6) :
- une **grande quantité de données** ;
- la **puissance de calcul** (CPU, et surtout GPU) ;
- la **puissance des algorithmes**.

**Repères historiques**

| Date | Événement | À retenir |
|---|---|---|
| 1949 | **Hebb** | « Deux neurones excités ensemble renforcent leur lien » : plasticité synaptique (p.11). |
| 1957 | **Perceptron** (Rosenblatt) | S'appuie sur la règle de Hebb ; premier neurone qui apprend. |
| 1969 | **Minsky et Papert** | Le perceptron ne peut pas représenter les problèmes **non linéairement séparables** (ex. **XOR**) → « long silence » (p.9). |
| 1982 | Hopfield | Réseaux récurrents comme mémoire associative. |
| 1986 | **Rétropropagation** | Les perceptrons **multicouches** résolvent les problèmes non linéairement séparables (p.10). |

**XOR en une ligne** : (0,0)→0, (1,1)→0, (0,1)→1, (1,0)→1. Aucune droite ne sépare les 1 des 0 : il faut au moins une couche cachée.

## 2. Réseau de neurones et entraînement (Cours1)

### 2.1 Architecture (p.15)

| Couche | Rôle |
|---|---|
| **Entrée** | reçoit les données brutes x (aucun calcul) |
| **Cachées** | transformations **non linéaires** via les poids, les biais et les fonctions d'activation |
| **Sortie** | produit la prédiction finale ŷ |

### 2.2 Fonction de coût (p.17)

| Tâche | Perte | Exemple |
|---|---|---|
| **Régression** (prédire un nombre) | **MSE** = moyenne de (y − ŷ)² | prix d'une maison en euros |
| **Classification** (binaire ou multiclasse) | **Cross-entropy** (LogLoss) | chat / chien, émotion |

### 2.3 Boucle d'entraînement (p.24)

1. **Initialiser** les poids au hasard, à de **petites valeurs proches de 0 mais pas à 0** (des poids tous nuls donneraient des neurones identiques qui apprendraient tous la même chose).
2. **Propagation avant** (de gauche à droite) : calculer ŷ.
3. **Calculer l'erreur** entre ŷ et y.
4. **Rétropropagation** (de droite à gauche) : calculer le gradient et **mettre à jour chaque poids selon sa responsabilité dans l'erreur**.
5. Mise à jour après chaque exemple ou après chaque lot.
6. Répéter sur plusieurs **époques** (une époque = tout le jeu d'entraînement est passé une fois).

### 2.4 Variantes de la descente de gradient

| Variante | Mise à jour | Caractère |
|---|---|---|
| **SGD** (stochastique) | **après chaque exemple** | rapide mais bruitée |
| **Batch** | après tout le jeu d'entraînement | stable mais lente |
| **Mini-batch** | après un petit lot (32, 64…) | le compromis utilisé en pratique |

⚠️ La slide appelle par erreur la mise à jour par observation « apprentissage par renforcement » : il s'agit en réalité d'apprentissage **en ligne** (stochastique).

### 2.5 Taux d'apprentissage α (p.25)

- **Trop petit** : la convergence est **lente**.
- **Trop grand** : on **oscille** autour du minimum, voire on **diverge**.
- Aucun α ne « garantit » le minimum global.

### 2.6 Régularisation (p.25)

- **Dropout** : désactiver **aléatoirement** un pourcentage de neurones **pendant l'entraînement** ; le réseau ne peut pas dépendre d'un seul neurone.
- **Weight decay** (L2) : ajouter à la perte une **pénalité sur la taille des poids** ; les poids restent petits, le modèle est plus simple.
- Les deux limitent le **surapprentissage**. (Augmenter α ou ajouter des couches n'est pas une régularisation.)

## 3. Perceptron, activations, coût (Cours2)

### 3.1 Le neurone

- **z = w₁x₁ + w₂x₂ + b**, puis **ŷ = σ(z) = 1 / (1 + e⁻ᶻ)** : la sigmoïde transforme z en probabilité entre 0 et 1.
- **Frontière de décision** : là où **z = 0** (σ = 0,5). Plus on s'en éloigne, plus σ tend vers 0 ou 1 (p.4).
- Exemples (p.5) : σ(1,4) ≈ **0,80** ; σ(−2,1) ≈ **0,10** ; σ(0) = 0,5.

### 3.2 Fonctions d'activation (p.6)

| Activation | Sortie | Avantage | Inconvénient |
|---|---|---|---|
| **Sigmoïde** | (0, 1) | donne une probabilité | **gradient qui disparaît** (saturation aux extrémités) |
| **Tanh** | (−1, 1) | **centrée en 0** | sature aussi |
| **ReLU** = max(0, z) | [0, +∞), **non bornée** en haut | converge vite | **« ReLU mourant »** : un neurone toujours négatif ne se met plus à jour |

### 3.3 Fonction de coût du perceptron

- **Vraisemblance** = produit des probabilités données aux bonnes réponses. Problème : un produit de nombreuses probabilités < 1 **tend vers 0** (problème numérique).
- On passe au **log** : il transforme le **produit en somme** et, étant croissant, **conserve l'ordre** → maximiser la vraisemblance = maximiser la log-vraisemblance (p.9).
- On minimise la **LogLoss** = −1/M · Σ [y·log ŷ + (1 − y)·log(1 − ŷ)].
  - Exemple : y = 1 et ŷ = 0,8 → perte = −log 0,8 ≈ 0,22 ; si ŷ = 0,1 → −log 0,1 ≈ 2,3 (grosse pénalité).

### 3.4 Descente de gradient (p.13)

- Mise à jour : **w ← w − α · ∂L/∂w**.
- Si la dérivée est **négative**, w **augmente** ; si elle est positive, w diminue : on descend toujours la pente.
  - Exemple : w = 1, α = 0,1, ∂L/∂w = −2 → w = 1 − 0,1 × (−2) = **1,2**.
- Il faut une fonction **convexe** (un seul minimum) pour être sûr de l'atteindre : c'est le cas de la LogLoss du perceptron. Les réseaux profonds ont une perte **non convexe**, avec des minima locaux.

## 4. CNN (PPTX CNN)

### 4.1 Pourquoi un CNN ? (slide 2)

- Une image 1000×1000 entièrement connectée à 1000 neurones demande ≈ **10⁹ poids** : énorme, lent, et sujet au surapprentissage.
- Un CNN exploite la **structure locale** de l'image (les pixels voisins sont liés) et **partage ses poids**.

### 4.2 Convolution (slides 5-7)

- Un **filtre (kernel)**, par exemple 3×3, **glisse** sur l'image ; à chaque position on fait un **produit terme à terme** (Hadamard) puis une **somme** → une valeur de la feature map.
- Le **même** filtre sert sur toute l'image (**partage de poids**) : il détecte le même motif (bord, coin…) partout.
- **Stride** : le pas de déplacement du filtre. **Padding** : bordure de zéros qui permet de garder la taille.
- Images couleur : le filtre a aussi 3 canaux (convolution 3D sur RGB).

**Taille de sortie** = (n + 2p − f) / s + 1 (formule hors slides) ; n = taille de l'image, p = padding, f = taille du filtre, s = stride.

| Image | Filtre | p | s | Sortie |
|---|---|---|---|---|
| 32×32 | 5×5 | 0 | 1 | (32 − 5)/1 + 1 = **28×28** |
| 32×32 | 5×5 | 2 (« same ») | 1 | **32×32** |
| 32×32 | 5×5 | 0 | 2 | ⌊27/2⌋ + 1 = **14×14** |

**Exemple de convolution** : patch [[1, 0], [0, 1]] et filtre [[2, 1], [0, 3]] → 1×2 + 0×1 + 0×0 + 1×3 = **5**.

### 4.3 Pooling (slide 12)

- **Max pooling** : garder la **valeur maximale** de chaque fenêtre (souvent 2×2, ce qui divise la taille par 2).
  - Exemple : fenêtre [[1, 3], [2, 0]] → **3**.
- Rôle : **réduire la taille** des feature maps, donc le calcul ; donner une certaine **invariance aux petites translations**.
- Le pooling n'a **aucun paramètre** à apprendre.

### 4.4 Architecture type

[Conv → ReLU → Pool] × n → Flatten → Dense → Softmax.

## 5. RNN et LSTM (RNN-LSTM, notebook LSTM)

### 5.1 RNN (p.5)

- Une **chaîne de cellules répétées** ; un **état caché** hₜ transmis d'un pas au suivant :
  **hₜ = f(W·xₜ + U·hₜ₋₁ + b)**, avec les **mêmes poids** W, U, b à chaque pas.
- Limites :
  - traitement **séquentiel** (impossible de paralléliser sur les mots) ;
  - **gradient qui s'évanouit** sur les longues séquences : le réseau oublie le début.

### 5.2 LSTM (p.9-12)

**Nouveauté** : une variable **cₜ (état de cellule)** qui permet de se souvenir sur de **longues périodes**, contrôlée par **trois portes** sigmoïdes (valeurs entre 0 et 1).

| Porte | Rôle (formulation du cours) |
|---|---|
| **Oubli fₜ** | **pondère la mémoire passée** cₜ₋₁ (ce qu'on garde) |
| **Entrée iₜ** | **utilise, ignore ou module** les nouvelles informations selon leur importance |
| **Sortie oₜ** | **pondère la mise à jour de l'état caché** hₜ (ce qu'on expose) |

- **cₜ = fₜ ⊙ cₜ₋₁ + iₜ ⊙ c̃ₜ** (c̃ₜ = candidat, en tanh) et **hₜ = oₜ ⊙ tanh(cₜ)** (⊙ = produit terme à terme).
- Exemple : fₜ = 0,9 et cₜ₋₁ = 0,2 → **0,18** de mémoire conservée.
- Ce n'est **pas** la porte de sortie qui choisit le mot suivant : c'est la couche Dense + softmax placée après le LSTM.

### 5.3 Pratique Keras (notebook)

**Préparer le texte**
1. `Tokenizer` : chaque mot reçoit un indice entier (`word_index`).
2. `pad_sequences` : toutes les séquences ont la **même longueur** (le LSTM attend une matrice rectangulaire). Zéros au début (`padding='pre'`) ou à la fin (`'post'`).
3. L'indice **0 est réservé au padding**, d'où `vocab_size = len(word_index) + 1`.

**Embedding**
- Les indices entiers **n'ont pas de sens mathématique** (le mot 12 n'est pas « deux fois » le mot 6).
- La couche `Embedding` est une **table apprise** de taille vocab_size × embedding_dim : elle donne des vecteurs **denses** de petite dimension, où des mots similaires deviennent proches. (Le one-hot, lui, est creux et de grande dimension.)

**Types de tâches** (nommés par l'entrée et la sortie)

| Type | Exemple |
|---|---|
| **One-to-many** | génération de texte |
| **Many-to-one** | analyse de sentiment |
| **Many-to-many** | traduction, sous-titrage, étiquetage mot à mot |

## 6. Attention, Transformers et BERT (TRF)

### 6.1 Le problème de l'encodeur–décodeur RNN (p.7-8)

- L'encodeur lit la phrase ; son **dernier état** (un **vecteur de taille fixe**) doit **résumer tout le texte** → goulot d'étranglement, difficile pour les longues phrases.
- **Attention** : le décodeur consulte **toutes** les étapes de l'encodeur, pas seulement la dernière.

### 6.2 Q, K, V et cross-attention (p.9)

- **Cross-attention** (encodeur–décodeur) : **Q vient du décodeur** ; **K et V viennent de l'encodeur**. Le décodeur « interroge » la phrase source.
- **Self-attention** : Q, K et V viennent de la **même** séquence.

### 6.3 Scaled dot-product attention (p.11)

**Attention(Q, K, V) = softmax(QKᵀ / √dₖ) · V**
1. **MatMul** Q·Kᵀ : score de compatibilité entre chaque paire de tokens.
2. **Mise à l'échelle** : diviser par √dₖ (évite des scores trop grands qui saturent le softmax).
3. **Softmax** : transforme les scores en **poids d'attention** (somme = 1).
4. **MatMul avec V** : moyenne pondérée des valeurs.

### 6.4 Le Transformer (p.12-16)

- Traite les mots **simultanément** (en parallèle) au lieu de séquentiellement : beaucoup plus rapide à entraîner.
- **Multi-head attention** : plusieurs attentions en parallèle → plusieurs **facteurs de décision indépendants**, au lieu de tout moyenner dans une seule attention.
- **Encodage positionnel** : indispensable, car les tokens étant traités en même temps, le modèle ne connaît pas leur ordre sans lui.
- Autres briques : **Add & Norm** (connexion résiduelle + normalisation), **feed-forward**, empilement de N couches.
- ❌ Pas de **vecteur de contexte unique** : c'est la limite des RNN encodeur–décodeur (réponse du QCM de la slide 28).
- **Attention masquée** (décodeur) : empêche chaque token de « voir » les positions **futures** → le token t ne dépend que des tokens < t ; indispensable pour générer (p.16).

### 6.5 Les familles de modèles (p.18-19)

| Famille | Exemples | Fait pour |
|---|---|---|
| **Encodeur seul** | **BERT**, CamemBERT (français) | **comprendre** : classification, NER, question-réponse |
| **Décodeur seul** | **GPT** | **générer** |
| **Encodeur–décodeur** | **BART, T5** | traduire, résumer |

**BERT**
- Partie **encodeur** d'un Transformer, **bidirectionnel**.
- Pré-entraîné à prédire des **mots masqués (15 %)** et à dire si **deux phrases se suivent**.
- S'adapte à une tâche par **fine-tuning**.
- Pas de décodeur → **peu concluant en traduction automatique**.

### 6.6 Hugging Face (p.26)

- `AutoTokenizer.from_pretrained(nom)` : charge le tokenizer associé.
- `AutoModel.from_pretrained('bert-base-cased')` : **crée automatiquement un BertModel pré-entraîné** ; l'architecture est déduite du nom.
- `pipeline('sentiment-analysis')` : une tâche **clé en main**.

## 7. TP MELD et projet UniMER

### 7.1 Les données MELD et le choix de la métrique

- Reconnaissance d'**émotions** dans des dialogues (7 classes : neutre, joie, surprise, colère, tristesse, dégoût, peur), avec des classes très **déséquilibrées** : « neutral » ≈ **47 %**.
- Un modèle qui répond **toujours « neutre »** obtient ≈ **47 % d'exactitude** sans rien comprendre, mais une **macro-F1 ≈ 10 %**.
- **Macro-F1** = moyenne des F1 de chaque classe, **chaque classe pesant pareil** → elle révèle ce mauvais comportement. C'est la métrique retenue.
- Le **déséquilibre est conservé** volontairement dans le test : c'est le problème étudié.

### 7.2 LoRA (fine-tuning économe)

**Idée** : au lieu de modifier une grande matrice W₀ (d × k), on la **gèle** et on apprend une petite correction **ΔW = B·A**, avec B ∈ ℝ^(d×r), A ∈ ℝ^(r×k) et un **rang r ≪ d, k**. La matrice utilisée devient W₀ + (alpha / r) · B·A.

- **Paramètres entraînés** : r(d + k) au lieu de d × k.
  - Exemple : d = k = 3840, r = 64 → 64 × 7680 = **491 520** paramètres, contre 3840² ≈ **14,7 M** : environ **3 %**.
- **Échelle** = alpha / r. Exemple du TP : r = 8, alpha = 16 → **2**.
- **B est initialisée à 0** : au départ ΔW = 0, donc le modèle se comporte **exactement** comme le modèle pré-entraîné ; l'adaptation part d'un modèle intact.
- Le modèle de base est **gelé** : seules A et B sont entraînées.

### 7.3 Pooling d'attention par prototypes de classe (multi-têtes)

- Chaque classe k a **sa propre tête d'attention**, pilotée par un **vecteur prototype pₖ** :
  - αₜ⁽ᵏ⁾ = softmax(pₖᵀ · tanh(Wₕhₜ + b)) : poids donné au token t par la tête k ;
  - cₖ = Σₜ αₜ⁽ᵏ⁾ hₜ : résumé de la phrase « vu par » la classe k.
- Intérêt : éviter que toutes les têtes regardent les **mêmes tokens**, souvent ceux des émotions majoritaires.
- Si tous les prototypes sont **identiques**, toutes les têtes donnent les mêmes poids : c'est l'**effondrement des têtes**.

### 7.4 Gérer le déséquilibre des classes

- **Poids par « nombre effectif d'exemples »** : wₖ = (1 − β) / (1 − β^nₖ), avec β = 0,9999 et nₖ = nombre d'exemples de la classe k.
  - nₖ petit → 1 − β^nₖ petit → **wₖ grand**. Les classes rares (peur, dégoût) reçoivent un poids **élevé** : une erreur sur « fear » coûte plus cher qu'une erreur sur « neutral ».
- Ces poids **pondèrent la cross-entropy** (ils ne la remplacent pas). On ajoute un **lissage des étiquettes** (ε = 0,15) et une **régularisation KL** (λ = 0,02).

### 7.5 Rigueur expérimentale

- Les petits effectifs de test rendent le **F1 par classe instable** : un seul exemple change le F1 de plusieurs points.
- Toujours donner la **moyenne ± l'écart-type sur au moins 3 graines** (idéalement 5), éventuellement avec un **test de Welch** pour comparer deux méthodes. La moyenne sur plusieurs graines est plus fiable que la meilleure graine, même si elle est plus basse.
- Les méthodes antérieures n'ont pas forcément été **réentraînées dans les mêmes conditions** : comparer avec prudence.
- **Ablation** : retirer un composant mesure ce qu'il apporte. Exemple : sans captioning multimodal, −14,1 points sur **AkaCE** mais seulement −2,7 sur MELD, car en **akan les données textuelles sont limitées** : la prosodie et les expressions apportent davantage. L'apport d'une modalité dépend de ce que le texte seul ne capture pas.
