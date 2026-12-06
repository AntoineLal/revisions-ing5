# Graph Analytics : fiches de révision

> **Format des DS** (2024 et 2025) : 20 QCM, **une seule bonne réponse**. Questions de définitions et de raisonnement court. Le DS 2025 contient aussi de l'**ordonnancement (MPM, chemin critique, marges)** et du **Neo4j** : le cours n'en parle presque pas, voir la section 8.
> Références : `C1 slide N` = chapitre 1 (PPTX, numéro de slide) ; `C2 p.N`, `C3 p.N` = pages des PDF des chapitres 2 et 3.
> **Méthode conseillée** : lire d'abord le glossaire. Beaucoup de questions jouent sur des **paires de mots proches** (arête/arc, chaîne/chemin, simple/élémentaire, connexité/connectivité, robustesse/résilience) : les tableaux comparatifs sont faits pour ça.

---

## 0. Glossaire (sigles, notations et termes clés)

**Sigles et notations**

| Sigle / notation | Développé | En clair |
|---|---|---|
| **G = (S, A)** ou **G = (V, E)** | Sommets, Arêtes / Vertices, Edges | Un graphe = un ensemble de sommets et un ensemble de liens. |
| **n = \|V\|, m = \|E\|** | — | Nombre de sommets (ordre du graphe) et nombre d'arêtes. |
| **d(v)** | degré | Nombre de liens qui touchent v. |
| **d⁺(v) / d⁻(v)** | degré sortant / entrant | Nombre d'arcs qui partent de v / qui arrivent à v. |
| **CFC** | Composante Fortement Connexe | Groupe de sommets tous mutuellement atteignables en respectant le sens des arcs. |
| **DAG** | Directed Acyclic Graph | Graphe orienté sans circuit. |
| **BFS** | Breadth-First Search | Parcours en largeur : niveau par niveau depuis un sommet. |
| **DFS** | Depth-First Search | Parcours en profondeur : on va le plus loin possible puis on revient. |
| **A\*** | « A étoile » | Plus court chemin guidé par une heuristique. |
| **O(…)** | notation « grand O » | Ordre de grandeur du temps de calcul quand le graphe grandit. |
| **MPM** | Méthode des Potentiels Métra | Ordonnancement de projet : tâches = sommets. |
| **PERT** | Program Evaluation and Review Technique | Ordonnancement de projet : tâches = arcs. |
| **CPM** | Critical Path Method | Méthode du chemin critique. |
| **Max-Flow / Min-Cut** | flot maximal / coupe minimale | Débit maximal d'un réseau = capacité de sa plus petite coupe. |
| **L = D − A** | Laplacien | Matrice des degrés moins matrice d'adjacence. |
| **Q** | modularité | Qualité d'un découpage en communautés. |
| **ζ** | stationnarité | Stabilité moyenne d'une communauté dans le temps. |
| **Neo4j / Cypher** | — | Base de données orientée graphe / son langage de requête. |

**Termes clés**

| Terme | Définition |
|---|---|
| **Sommet (nœud)** | Un objet du graphe (une ville, une personne…). |
| **Arête** | Lien **non orienté** entre deux sommets : paire **non ordonnée** {u, v}. |
| **Arc** | Lien **orienté** de u vers v : paire **ordonnée** (u, v). |
| **Boucle** | Lien d'un sommet vers lui-même. |
| **Adjacents (voisins)** | Deux sommets reliés par un lien. |
| **Graphe simple** | Sans boucle ni lien multiple. |
| **Graphe complet** | Tous les sommets sont reliés deux à deux. |
| **Graphe valué (pondéré)** | Chaque lien porte une valeur (distance, coût, durée, probabilité…). |
| **Source / puits** | Sommet sans arc entrant / sans arc sortant. |
| **Chaîne / chemin** | Suite de sommets adjacents reliés par des arêtes / par des arcs. |
| **Cycle / circuit** | Chaîne / chemin qui revient à son point de départ. |
| **Connexe** | Il existe une chaîne entre toute paire de sommets. |
| **Point d'articulation** | Sommet dont la suppression déconnecte le graphe. |
| **Pont (isthme)** | Arête dont la suppression déconnecte le graphe. |
| **Arbre** | Graphe connexe sans cycle. |
| **Heuristique** | Estimation rapide (pas forcément exacte) qui guide une recherche. |
| **Relâchement** | Mise à jour d'une distance : si passer par u est plus court, on remplace. |
| **Circuit absorbant** | Circuit de poids total négatif (on pourrait faire baisser la distance à l'infini). |
| **Centralité** | Mesure de l'importance d'un nœud. |
| **Communauté** | Groupe de nœuds plus connectés entre eux qu'avec le reste. |
| **Clique** | Groupe de nœuds tous reliés deux à deux. |
| **Valeur propre** | Nombre λ tel que Mx = λx pour un vecteur x non nul. |

---

## 1. Vocabulaire de base (C1)

### 1.1 Non orienté vs orienté

| Notion | Non orienté | Orienté |
|---|---|---|
| Lien | **arête** = paire **non ordonnée** {u, v} (C1 slide 14) | **arc** = paire **ordonnée** (u, v) (C1 slide 15) |
| Suite de liens | **chaîne** | **chemin** |
| Suite qui se referme | **cycle** | **circuit** |
| Degré | d(v) = nombre d'arêtes incidentes (une boucle compte 2) | d(v) = d⁺(v) (sortant) + d⁻(v) (entrant) |
| Connexité | connexe | fortement connexe |

> ⚠️ Piège : c'est l'**arête** qui est non ordonnée et l'**arc** qui est ordonné, pas l'inverse.

### 1.2 Degrés

- **Lemme des poignées de mains** : **Σ d(v) = 2·|E|** (C1 slide 18). Chaque arête a deux extrémités, donc elle est comptée deux fois.
  - Exemple : 7 arêtes → somme des degrés = **14**, quel que soit le nombre de sommets.
- Conséquence : le nombre de sommets de degré **impair est toujours pair**.
  - Exemple : une suite de degrés 3, 3, 2, 1 est **impossible** (trois degrés impairs, somme 9 impaire).
- **Puits** : d⁺ = 0 (on y entre, on n'en sort pas). **Source** : d⁻ = 0 (C1 slide 17).
- ⚠️ Le degré n'est égal au **nombre de voisins** que dans un graphe **simple**.

### 1.3 Chaînes et cycles (C1 slides 19-20)

| Type | Condition | Moyen mnémotechnique |
|---|---|---|
| **Simple** | aucune **arête** répétée | « simple » → s'intéresse aux liens |
| **Élémentaire** | aucun **sommet** répété | « élémentaire » → plus fort : pas de sommet répété (donc pas d'arête non plus) |
| **Fermée** | départ = arrivée | — |
| **Cycle élémentaire** | aucun sommet répété sauf le sommet de départ, qui est aussi celui d'arrivée | — |

### 1.4 Eulérien vs hamiltonien

| | Passe une et une seule fois par… | Image |
|---|---|---|
| **Eulérien** (C1 slide 27) | **toutes les arêtes** | dessiner la figure sans lever le crayon |
| **Hamiltonien** (C1 slide 24) | **tous les sommets** | visiter chaque ville une fois (voyageur de commerce) |

Astuce : **E**ulérien ↔ **E**dges (arêtes) ; **H**amiltonien ↔ sommets (**h**ôtes à visiter).

### 1.5 Graphes particuliers

- **Arbre** : graphe **non orienté**, **connexe** et **sans cycle**. Avec n sommets, il a exactement **n − 1** arêtes ; retirer n'importe quelle arête le déconnecte.
- **DAG** : graphe **orienté** sans circuit (ce n'est pas un « arbre orienté » en général).
- **Graphe valué** : chaque arête porte une valeur (C1 slide 51). Un graphe dont toutes les arêtes valent 1 est un cas particulier sans intérêt.
- **Graphe complet** : à n sommets, il a n(n−1)/2 arêtes.

> ⚠️ DS 2024 Q4 (« chaîne vs chemin ») est mal posée. **Selon le cours**, la différence est l'**orientation**. La réponse attendue suit probablement la convention anglaise walk / path (un « path » ne répète pas de sommet).

## 2. Représentations (C1)

### 2.1 Matrice d'adjacence

- M(i, j) = 1 (ou le poids) s'il existe un lien i → j, sinon 0.
- **Non orienté** : M est **symétrique**. **Orienté** : en général **non symétrique**, car i → j n'implique pas j → i (C1 slide 32).
- Diagonale nulle, sauf s'il y a des boucles.
- Somme d'une ligne = degré (sortant en orienté). La matrice **représente les liens** ; le degré s'en **déduit**.

**Puissances de la matrice** : **Mᵏ(i, j) = nombre de chemins de longueur k** de i vers j (chemins pas forcément élémentaires).
- Exemple du cours : M³(1, 4) = 7 → il existe **7 chemins de longueur 3** entre A et D (C1 slide 37).
- Exemple illustratif : triangle A–B–C. M²(A, A) = 2 (A→B→A et A→C→A).
- ⚠️ Mᵏ ne donne **pas** de distance.

### 2.2 Autres représentations

- **Listes d'adjacence** : pour chaque sommet, la liste de ses voisins (économe pour les graphes peu denses).
- **Matrice d'incidence** : lignes = sommets, colonnes = arêtes.

## 3. Graphes probabilistes (C1)

- Graphe **valué par des probabilités** de transition entre états (chaîne de Markov) (C1 slide 55).
- **Matrice de transition** M : M(i, j) = probabilité de passer de i à j. **Chaque ligne somme à 1** (on est forcément quelque part à l'étape suivante). La diagonale peut être non nulle (rester dans le même état).
- **État après n périodes** : **Pₙ = P₀ × Mⁿ** (P₀ = état initial, vecteur ligne). On **élève la matrice à la puissance n**.
- Quand n grandit, Pₙ converge vers un **état stable** P tel que **P = P × M**.

**Exemple illustratif** : deux états, M = [[0,9 ; 0,1], [0,5 ; 0,5]], P₀ = (1 ; 0).
- P₁ = (0,9 ; 0,1).
- P₂ = (0,9×0,9 + 0,1×0,5 ; 0,9×0,1 + 0,1×0,5) = (0,86 ; 0,14).
- État stable : p₁ = 0,9p₁ + 0,5p₂ → 0,1p₁ = 0,5p₂ → p = (5/6 ; 1/6) ≈ (0,83 ; 0,17).

## 4. Plus courts chemins et analyse de trajectoire (C1, C2)

**Analyse de trajectoire** (C2 p.7) : comprendre, représenter et **optimiser les parcours** entre nœuds ; trouver la **séquence optimale de nœuds** entre un départ et une arrivée selon un critère (distance, temps, coût…). C'est l'« exploration des relations séquentielles ».

**Étiquettes** : la meilleure distance **connue** depuis la source pour chaque sommet. Au départ : 0 pour la source, ∞ ailleurs. On les améliore par **relâchement** : si d(u) + w(u, v) < d(v), alors d(v) ← d(u) + w(u, v).

### 4.1 Les trois algorithmes

| Algorithme | Idée | Poids négatifs | Complexité |
|---|---|---|---|
| **Dijkstra** | glouton : traiter le sommet **non traité de plus petite étiquette**, relâcher ses arcs ; s'arrête quand **tous** les sommets sont traités | ❌ (valuations ≥ 0) | O((V+E) log V) avec un tas |
| **Bellman-Ford** | relâcher **tous** les arcs, \|S\|−1 fois, puis une étape de contrôle | ✅ et **détecte les circuits absorbants** | O(V × E), plus lent |
| **A\*** | f(n) = **g(n)** (coût réel déjà parcouru) + **h(n)** (estimation du coût restant) | — | plus rapide sur les graphes spatiaux |

Références : C1 slides 63-114, C2 p.13.

### 4.2 Dijkstra pas à pas (exemple illustratif)

Arêtes : A–B = 4, A–C = 2, C–B = 1, B–D = 5, C–D = 8. Source A.

| Étape | Sommet traité | A | B | C | D |
|---|---|---|---|---|---|
| Départ | — | 0 | ∞ | ∞ | ∞ |
| 1 | A (0) | ✔ | 4 | 2 | ∞ |
| 2 | C (2) | ✔ | **3** (2+1) | ✔ | 10 (2+8) |
| 3 | B (3) | ✔ | ✔ | ✔ | **8** (3+5) |
| 4 | D (8) | ✔ | ✔ | ✔ | ✔ |

Résultat : A→C→B→D de longueur 8. On garde aussi le **prédécesseur** de chaque sommet pour reconstruire le chemin.

**Exemple du cours** : M → N (4) → L (6) → S (11), soit **11 min** ; le passage direct N → S donnait 12 min, et M → L direct (7) + L → S (5) aussi 12 min (C1 slides 85-90).

### 4.3 Pièges sur Dijkstra

- Il **s'arrête quand tous les sommets ont été traités** (version du cours : une source vers **tous** les sommets). S'arrêter dès que la cible est atteinte est une variante possible, pas la définition du cours.
- Il exige des poids **positifs ou nuls** ; il marche en orienté **et** en non orienté ; sur un graphe **non pondéré**, il fonctionne mais un BFS suffit.
- Ce n'est **pas** de la force brute (essayer tous les chemins est exponentiel ; Dijkstra est polynomial).

### 4.4 A\*

- **g(n)** = coût réel déjà parcouru depuis le départ ; **h(n)** = **estimation du coût restant** jusqu'à l'objectif (par exemple la distance à vol d'oiseau) ; **f(n) = g(n) + h(n)** = coût total estimé d'un chemin passant par n (C1 slide 114).
- Particulièrement utile sur les **graphes spatiaux** (réseaux routiers) : l'heuristique fait explorer d'abord les directions prometteuses (C2 p.13).

### 4.5 Variantes (C2 p.14-15)

- **K plus courts chemins** (k-shortest paths) ou **chemins disjoints** : pour la *diversité de chemins* ; on peut rediriger le trafic en cas de panne (fiabilité).
- **Contraintes d'exclusion** : interdire un nœud ou une arête (route fermée). **D'inclusion** : imposer un passage.
- **Chemin critique** (MPM / CPM) : voir la section 8.

## 5. Connexité, robustesse, résilience, flots (C1, C2)

### 5.1 Connexité

- **Connexe** : une chaîne relie **chaque paire** de sommets, directement ou via des intermédiaires (C1 slide 41).
  - ⚠️ Connexe ≠ complet (pas besoin d'arête directe) ; connexe n'implique pas de cycle (un arbre est connexe).
- **Composantes connexes** : on lance un **BFS ou DFS** depuis un sommet, il atteint toute sa composante ; on relance depuis un sommet non visité pour trouver les autres (C1 slide 48).
- **Fortement connexe** (orienté) : pour toute paire u, v, un chemin u → v **et** un chemin v → u, en respectant les flèches (C1 slide 45).
  - **Faiblement connexe** : connexe si on ignore le sens des arcs.
  - Le **graphe des CFC** (chaque CFC contractée en un sommet) est toujours **acyclique** (un DAG) : s'il y avait un circuit entre deux CFC, elles n'en formeraient qu'une (C1 slide 47).
- **Point d'articulation** : sommet dont la suppression déconnecte le graphe → **point unique de défaillance**, signe de **vulnérabilité** (C1 slide 42).
- **Pont (isthme)** : arête dont la suppression augmente le nombre de composantes (C1 slide 43).

### 5.2 Connexité vs connectivité

| | Connexité | Connectivité |
|---|---|---|
| Nature | propriété **binaire** (connexe ou non) | **nombre** |
| Question | « est-il relié ? » | « combien faut-il en retirer pour le déconnecter ? » |
| Exemple | — | s'il faut retirer 2 arêtes, la connectivité (en arêtes) vaut **2** (C2 p.19) |

### 5.3 Robustesse vs résilience (C2 p.23-29)

| | Robustesse | Résilience |
|---|---|---|
| Définition | capacité à **résister** à une perturbation en gardant ses propriétés (connexité…) | capacité à **maintenir ou retrouver** son fonctionnement après une perturbation |
| Mot-clé | résister | résister **et récupérer** |

- **Résilience des nœuds** : maintien de la connectivité quand on **supprime des nœuds**. **Résilience des bords** : quand on supprime des **arêtes** (C2 p.25).
- L'effet d'une suppression **dépend** du graphe : il peut rester connecté ou perdre de la connectivité.
- **Attaque ciblée** : supprimer un **hub** (nœud très connecté) ou un nœud à forte betweenness peut isoler des parties entières (C2 p.29). Les réseaux résistent bien aux pannes **aléatoires**, moins aux attaques **ciblées**.

### 5.4 Flots : Max-Flow / Min-Cut (C2 p.27)

- Chaque arc a une **capacité** ; on veut faire passer le plus grand **flux** possible d'une **source** vers un **puits**.
- **Théorème** : le **flot maximal** est égal à la capacité de la **coupe minimale** (le plus petit ensemble d'arcs à couper pour séparer source et puits).
- Usage : dimensionner un réseau, repérer les **goulots d'étranglement**.
- Applications : réseaux électriques, trafic routier, réseaux informatiques, canalisations, logistique.

## 6. Centralités (C2 p.30-33)

| Centralité | Ce qu'elle mesure | Formule / idée | Un nœud élevé est… |
|---|---|---|---|
| **Degré** | nombre de **liens directs** | d(v), parfois normalisé par (n − 1) | très connecté (hub) |
| **Betweenness** (intermédiarité) | combien de fois le nœud est sur le **plus court chemin** entre deux autres | Σ (nb de plus courts chemins s→t passant par v) / (nb de plus courts chemins s→t) | un **pont** entre groupes |
| **Closeness** (proximité) | **distance moyenne** aux autres nœuds | 1 / Σ d(v, u), ou (n − 1) / Σ d(v, u) | proche de tout le monde |
| **Vecteur propre** | importance **héritée de ses voisins** | score ∝ somme des scores des voisins | relié à des nœuds importants |
| **Katz** | comme le vecteur propre, mais compte aussi les **chemins plus longs**, avec une atténuation | — | — |
| PageRank (hors cours) | variante du vecteur propre pour le web | — | pointé par des pages importantes |

> ⚠️ Piège : « proche de tous » = closeness ; « sur beaucoup de plus courts chemins » = betweenness ; « relié à des nœuds importants » = vecteur propre ; « beaucoup de liens directs » = degré.

## 7. Communautés, évolution temporelle, spectral (C2, C3)

### 7.1 Densités (C3 p.9-10)

- **Densité d'un groupe** de n nœuds et m arêtes internes : **2m / [n(n − 1)]** = m / (nombre de paires possibles).
  - Exemple : n = 4, m = 5 → 10 / 12 ≈ **0,83** : le groupe a 83 % des liens possibles (il en manque un pour être une clique).
- **Densité inter-communautés** = m₁₂ / (n₁ × n₂), avec m₁₂ = nombre de liens entre les deux groupes.
  - Exemple : 3 et 4 nœuds, 2 liens → 2 / (3 × 4) ≈ **0,167**.
- Densité **intra forte** et **inter faible** : groupes bien séparés.

### 7.2 Sous-structures (C3 p.15-16)

| Structure | Définition |
|---|---|
| **Clique** | tous les nœuds reliés deux à deux (densité 1) |
| **k-core** | sous-graphe **maximal** où chaque nœud a **au moins k voisins dans le sous-graphe** |
| **k-clique** | tous les nœuds à distance ≤ k, les chemins pouvant passer **par le reste du graphe** |
| **k-clan** | k-clique où les chemins de longueur ≤ k restent **à l'intérieur du sous-graphe** |
| **Quasi-clique** | densité au-dessus d'un seuil |

Pour k = 1, une k-clique est une clique.

### 7.3 Modularité (C3 p.17)

**Q = 1/(2m) · Σᵢⱼ [Aᵢⱼ − kᵢkⱼ/(2m)] · δ(cᵢ, cⱼ)**
- Aᵢⱼ = 1 s'il y a un lien entre i et j ; kᵢ = degré de i ; m = nombre total de liens ;
- kᵢkⱼ/(2m) = nombre de liens **attendus au hasard** entre i et j (modèle aléatoire qui garde les degrés) ;
- δ(cᵢ, cⱼ) = 1 si i et j sont dans la même communauté, 0 sinon.

Lecture : Q compare les liens **observés à l'intérieur** des communautés aux liens **attendus au hasard**. Q élevé = partition bien structurée. Ce n'est pas une vérité absolue : Q dépend de la **résolution** (il peut rater les petites communautés).

### 7.4 Louvain (C3 p.19, 33)

Méthode **heuristique** rapide qui **maximise la modularité** :
1. Chaque nœud forme sa propre communauté.
2. **Optimisation locale** : on déplace chaque nœud dans la communauté voisine qui augmente le plus Q, tant que Q s'améliore.
3. **Agrégation** : chaque communauté devient un **super-nœud**.
4. On répète 2 et 3 jusqu'à ce que Q ne s'améliore plus.

> Ne pas confondre avec : Dijkstra (plus court chemin), PageRank (importance), Kruskal (arbre couvrant minimal), Girvan-Newman (suppression des arêtes de forte betweenness), clustering spectral (valeurs propres).

### 7.5 Évolution temporelle (C3 p.24-30)

**Six événements** d'une communauté entre t et t + 1 :

| Événement | Ce qui se passe |
|---|---|
| Croissance | la communauté **gagne** des membres |
| Contraction | elle **perd** des membres |
| **Fusion** | **deux** communautés deviennent **une** |
| Division | **une** communauté se scinde en **plusieurs** |
| Naissance | une nouvelle communauté apparaît |
| Disparition | une communauté disparaît |

**Autocorrélation (indice de Jaccard)** : C(t, t+1) = |A ∩ B| / |A ∪ B|.
- Exemple : {A, B, C, D} → {A, B, C, E} : intersection {A, B, C} = 3, union {A, B, C, D, E} = 5 → **0,60**.
- Exemple : {A, B, C, E} → {A, C, E, F} : intersection 3, union 5 → **0,60**.
- ⚠️ On divise par l'**union**, pas par la taille d'un des ensembles (3/4 serait faux).
- **Stationnarité ζ** = moyenne des C(t, t+1) sur la période : proche de 1 = communauté stable.

### 7.6 Analyse spectrale (C2 p.35-36)

- **Laplacien** **L = D − A** (D = matrice diagonale des degrés, A = matrice d'adjacence) : degrés sur la diagonale, −1 pour chaque arête. En pondéré : **Lw = Dw − W**.
- On étudie ses **valeurs propres** (le « spectre ») ; la **distribution spectrale pondérée** est donnée par les valeurs propres de Lw.
- Exemple illustratif : chaîne A–B–C → D = diag(1, 2, 1), L = [[1, −1, 0], [−1, 2, −1], [0, −1, 1]], valeurs propres 0, 1, 3.
- Le nombre de valeurs propres **nulles** = nombre de **composantes connexes** (hors support). Ici une seule → graphe connexe.

## 8. Hors cours mais tombé au DS 2025 ⚠️

### 8.1 Ordonnancement MPM

**Représentation**
- **MPM** : **tâche = nœud**, contraintes d'antériorité = arcs.
- **PERT** : l'inverse, **tâche = arc** (flèche), les nœuds sont des étapes.
- **Gantt** : les tâches sont des **barres horizontales** sur un axe de temps.

**Définitions**
- **Date au plus tôt** d'une tâche : le plus tôt où elle peut commencer = max (date au plus tôt + durée) de ses prédécesseurs.
- **Date au plus tard** : le plus tard où elle peut commencer sans retarder la fin du projet = min (date au plus tard des successeurs) − sa durée.
- **Chemin critique** = chemin le **plus long** en **durée** du début à la fin. Il fixe la **durée minimale** du projet ; ses tâches ont une **marge nulle**.
- **Marge totale** = date au plus tard − date au plus tôt : retard possible **sans repousser la fin du projet**.
- **Marge libre** = retard possible **sans décaler le début au plus tôt d'aucun successeur**. Toujours **marge libre ≤ marge totale**.

**Exemple illustratif** : A (3 j) ; B (2 j) après A ; C (4 j) après A ; D (1 j) après B et C.

| Tâche | Au plus tôt | Au plus tard | Marge totale | Marge libre |
|---|---|---|---|---|
| A | 0 | 0 | 0 | 0 |
| B | 3 | 5 | **2** | 7 − (3 + 2) = **2** |
| C | 3 | 3 | 0 | 0 |
| D | 7 | 7 | 0 | 0 |

Fin du projet : 7 + 1 = **8 jours**. Chemin critique : **A → C → D** (3 + 4 + 1 = 8).

### 8.2 Neo4j

- Modèle **property graph** : les **nœuds et les relations** portent des **propriétés** (clé → valeur).
- Les relations sont **typées** (`:KNOWS`) et **orientées** (pas symétriques).
- Un nœud peut avoir **0, 1 ou plusieurs labels** (`:Person:Student`).
- `DELETE` simple est **refusé** sur un nœud qui a encore des relations ; `DETACH DELETE` supprime le nœud **avec** ses relations.
- Requête Cypher type : `MATCH (a:Person)-[:KNOWS]->(b:Person) RETURN a.name, b.name`.
