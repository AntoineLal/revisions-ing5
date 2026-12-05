# Deep Learning : fiches de révision

> **Pas d'annale disponible.** Le QCM d'entraînement couvre les cinq supports de cours (introduction, perceptron, CNN, RNN/LSTM, Transformers), le notebook LSTM, le TP MELD et le projet UniMER. Le nombre de bonnes réponses est indiqué entre parenthèses dans chaque question.
> Références : `Cours1 p.N` = introduction ; `Cours2 p.N` = perceptron ; `CNN slide N` (PPTX) ; `RNN p.N` = RNN-LSTM ; `TRF p.N` = Transformers.

---

## 1. Introduction et histoire (Cours1)

- **Trois moteurs** du deep learning : **données, puissance de calcul, algorithmes** (p.6).
- **Hebb (1949)** : plasticité synaptique, les connexions utilisées se renforcent (p.11).
- **Perceptron** : ne sépare que des classes **linéairement séparables**. Il échoue sur **XOR**, ce qui a conduit au « long silence ». En **1986**, les perceptrons multicouches et la **rétropropagation** relancent le domaine (p.9-10).

## 2. Réseau de neurones et entraînement (Cours1)

**Architecture** : entrée x (données brutes) → couches **cachées** (transformations non linéaires) → sortie ŷ (p.15).

**Fonction de coût** (p.17)
- Régression : **MSE**.
- Classification : **cross-entropy** (binaire ou catégorielle).

**Boucle d'entraînement** (p.24)
1. Initialisation aléatoire, avec de petites valeurs.
2. **Propagation avant**, de gauche à droite.
3. Calcul de l'erreur.
4. **Rétropropagation**, de droite à gauche.
5. Mise à jour, par exemple ou par lot.
6. On répète sur plusieurs **époques**.

**Variantes de descente de gradient**
- **SGD** : une mise à jour **par exemple**.
- **Batch** : une mise à jour par passage complet.
- **Mini-batch** : un compromis entre les deux.
- ⚠️ La slide appelle par erreur la mise à jour par observation « apprentissage par renforcement » : il s'agit en réalité d'apprentissage en ligne.

**Taux d'apprentissage α** (p.25) : trop petit, la convergence est lente ; trop grand, on oscille, voire on diverge.

**Régularisation** : **dropout** et **weight decay (L2)** limitent le surapprentissage (p.25).

## 3. Perceptron, activations, coût (Cours2)

**Neurone et sigmoïde**
- z = w·x + b, puis ŷ = σ(z) = 1/(1+e^−z).
- La **frontière** de décision est z = 0, où σ = 0,5 (p.4).
- Exemples : σ(1,4) ≈ **0,80** ; σ(−2,1) ≈ 0,10 (p.5).

**Fonctions d'activation** (p.6)

| Activation | Sortie | À retenir |
|---|---|---|
| Sigmoïde | (0,1) | sert aux probabilités, mais le **gradient s'évanouit** |
| Tanh | (−1,1) | **centrée en 0** |
| ReLU = max(0,z) | [0,+∞) | converge vite, mais risque de **« ReLU mourant »** |

**Fonction de coût et optimisation**
- Maximiser la vraisemblance revient à maximiser la **log-vraisemblance**, ou à minimiser la **LogLoss** = −1/M Σ [y log ŷ + (1−y) log(1−ŷ)] (p.9).
- Mise à jour : **w ← w − α ∂L/∂w**. Si la dérivée est négative, w **augmente** : on descend la pente (p.13).
- La LogLoss du perceptron est **convexe** : un minimum unique. Les réseaux profonds ont une fonction de coût **non convexe**, avec des minima locaux.

## 4. CNN (PPTX CNN)

**Pourquoi un CNN ?** Une image 1000×1000 entièrement connectée à 1000 neurones demande environ **10⁹ poids** (slide 2).

**Convolution**
- Un **filtre (kernel)** glisse sur l'image et **partage ses poids** sur toute l'image, ce qui fait beaucoup moins de paramètres.
- Il détecte des motifs locaux. **Stride** et **padding** règlent la taille de la sortie (slides 5-7).
- **Taille de sortie** = (n + 2p − f)/s + 1. Exemple : 32×32 avec un filtre 5×5, p = 0, s = 1 donne **28×28**. Avec un padding « same » (p = 2), on reste en 32×32. La formule est un complément hors slides.

**Pooling** (max ou moyenne) : sous-échantillonne, réduit le calcul, donne une **invariance aux petites translations**, et n'a **aucun paramètre** (slide 12).

**Architecture type** : [Conv → ReLU → Pool] × n → Flatten → Dense → Softmax.

## 5. RNN et LSTM (RNN-LSTM, notebook LSTM)

**RNN** (p.5)
- **hₜ = f(W·xₜ + U·hₜ₋₁ + b)** : les mêmes poids à chaque pas.
- Limites : traitement **séquentiel** ; **gradient qui s'évanouit** sur les longues séquences.

**LSTM** (p.9-12)
- Une cellule mémoire **cₜ** (long terme), une sortie **hₜ**, et **trois portes sigmoïdes** :
  - **oubli fₜ** : ce qu'on efface de cₜ₋₁ ;
  - **entrée iₜ** : ce qu'on ajoute ;
  - **sortie oₜ** : ce qu'on expose.
- **cₜ = fₜ ⊙ cₜ₋₁ + iₜ ⊙ c̃ₜ** et **hₜ = oₜ ⊙ tanh(cₜ)**.
- Exemple : fₜ = 0,9 et cₜ₋₁ = 0,2 donnent **0,18** de mémoire conservée.

**Pratique Keras** (notebook)
- `Tokenizer` puis `pad_sequences` (padding `'pre'` ou `'post'`).
- L'indice **0 est réservé au padding**, d'où `vocab_size = len(word_index) + 1`.
- **Embedding** = table apprise de taille vocab_size × dim : des vecteurs **denses**, contrairement au one-hot, creux et de grande dimension.
- Types de tâches, nommés par l'entrée et la sortie :
  - **many-to-one** : classification de sentiment ;
  - **one-to-many** : génération ;
  - **many-to-many** : traduction ou étiquetage.

## 6. Attention, Transformers et BERT (TRF)

**Le problème de l'encodeur–décodeur RNN** : un **vecteur de contexte unique** fait goulot d'étranglement. L'**attention** permet au décodeur de consulter **tous** les états de l'encodeur (p.7-8).

**Cross-attention** : **Q vient du décodeur**, **K et V viennent de l'encodeur** (p.9).

**Attention(Q,K,V) = softmax(QKᵀ/√dₖ)·V**
1. Scores QKᵀ.
2. Mise à l'échelle par √dₖ.
3. Softmax.
4. Somme pondérée des V (p.11).

**Composants du Transformer** (p.12-14)
- Multi-head self-attention, **encodage positionnel**, Add & Norm, feed-forward, empilement de N couches.
- ❌ Pas de vecteur de contexte unique : c'est la bonne réponse au QCM de la slide 28.
- Avantage principal : un traitement **parallèle**, contrairement aux RNN.

**Attention masquée** (décodeur) : le token t ne voit que les tokens < t (p.16).

**Modèles**
- **BERT** = **encodeur seul**, bidirectionnel. Il est fait pour comprendre (classification, NER), pas pour générer. Variante française : **CamemBERT**.
- **GPT** = décodeur seul.
- **BART, T5** = encodeur–décodeur (p.18-19).

**Hugging Face** (p.26)
- `AutoTokenizer` / `AutoModel...from_pretrained(nom)` déduisent l'architecture à partir du nom.
- `pipeline('sentiment-analysis')` donne une tâche clé en main.

## 7. TP MELD et projet UniMER

**Données MELD** : reconnaissance d'émotions dans des dialogues, avec des classes **déséquilibrées**. Prédire toujours « neutre » donne **≈ 47 % d'exactitude** mais une **macro-F1 ≈ 10 %**, d'où le choix de la macro-F1 comme métrique.

**LoRA**
- On fige W et on apprend **ΔW = B·A**, avec B ∈ ℝ^(d×r), A ∈ ℝ^(r×k), et r ≪ d, k.
- Paramètres : r(d+k). Exemple : 64 × 7680 = **491 520**, environ 3 % de d×k.
- **B est initialisé à 0**, pour que ΔW = 0 au départ : on part du modèle pré-entraîné intact.

**Prototype pooling (multi-têtes)**
- αₜ⁽ᵏ⁾ = softmax(pₖᵀ tanh(Wₕhₜ + b)), puis cₖ = Σ αₜ⁽ᵏ⁾hₜ.
- Si les prototypes sont identiques, toutes les têtes se ressemblent : c'est l'**effondrement des têtes**.

**Déséquilibre des classes**
- Poids **effective number** : wₖ ∝ (1−β)/(1−β^nₖ). Une classe rare reçoit un **grand** poids.
- À combiner avec une cross-entropy pondérée, un lissage des étiquettes (ε = 0,15) et une régularisation KL (λ = 0,02).

**Rigueur expérimentale**
- Toujours donner la **moyenne ± l'écart-type sur au moins 3 graines**, éventuellement avec un test de **Welch**.
- Une **ablation** (retirer une modalité) mesure ce qu'elle apporte que le texte seul ne capture pas.
