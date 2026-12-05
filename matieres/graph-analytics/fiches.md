# Graph Analytics : fiches de révision

> **Format des DS** (2024 et 2025) : 20 QCM, **une seule bonne réponse**. Questions de définitions et de raisonnement court. Le DS 2025 contient aussi de l'**ordonnancement (MPM, chemin critique, marges)** et du **Neo4j** : le cours n'en parle presque pas, voir la section 8.
> Références : `C1 slide N` = chapitre 1 (PPTX, numéro de slide) ; `C2 p.N`, `C3 p.N` = pages des PDF des chapitres 2 et 3.

---

## 1. Vocabulaire de base (C1)

| Notion | Non orienté | Orienté |
|---|---|---|
| Lien | **arête** = paire **non ordonnée** {u,v} (C1 slide 14) | **arc** = paire **ordonnée** (u,v) (C1 slide 15) |
| Suite de liens | **chaîne** | **chemin** |
| Suite qui se referme | **cycle** | **circuit** |
| Degré | d(v) = nombre d'arêtes incidentes (une boucle compte 2) | d(v) = d⁺ (sortant) + d⁻ (entrant) |

**Degrés**
- **Lemme des poignées de mains** : Σ d(v) = **2|E|** (C1 slide 18).
- Conséquence : le nombre de sommets de degré **impair est pair**. Une suite de degrés 3, 3, 2, 1 est donc impossible.
- **Puits** : d⁺ = 0 ; **source** : d⁻ = 0 (C1 slide 17).

**Chaînes**
- **Simple** : aucune **arête** répétée.
- **Élémentaire** : aucun **sommet** répété.
- **Fermée** : départ = arrivée (C1 slide 19).
- **Cycle élémentaire** : aucun sommet répété, sauf le sommet de départ, qui est aussi le sommet d'arrivée (C1 slide 20).

**Eulérien vs hamiltonien**
- **Eulérien** : passe une et une seule fois par **toutes les arêtes** (C1 slide 27).
- **Hamiltonien** : passe une et une seule fois par **tous les sommets** (C1 slide 24).

**Arbre** : graphe connexe **sans cycle**, avec n − 1 arêtes. Un graphe **orienté** sans circuit s'appelle un **DAG**.

**Graphe valué** : chaque arête porte une valeur (distance, coût, durée, probabilité…) (C1 slide 51).

> ⚠️ DS 2024 Q4 (« chaîne vs chemin ») est mal posée. **Selon le cours**, la différence est l'**orientation**. La réponse attendue suit probablement la convention anglaise walk / path.

## 2. Représentations (C1)

**Matrice d'adjacence**
- M(i,j) = 1, ou le poids, s'il existe un lien i → j.
- Symétrique en **non orienté** seulement ; en orienté, i → j n'implique pas j → i (C1 slide 32).
- **M^k(i,j)** = nombre de chemins de longueur k de i vers j. Exemple du cours : M³ donne 7 chemins de longueur 3 (C1 slide 37).

Autres représentations : listes d'adjacence, matrice d'incidence.

## 3. Graphes probabilistes (C1)

- **Matrice de transition** : chaque **ligne somme à 1** (C1 slide 55).
- État après n périodes : **Pₙ = P₀ × Mⁿ**. Quand n grandit, on converge vers un **état stable**.

## 4. Plus courts chemins et analyse de trajectoire (C1, C2)

- **Objectif** : trouver le **meilleur chemin** selon un critère (distance, temps, coût…) (C2 p.7).
- **Étiquettes** = la meilleure distance **connue** depuis la source. On les met à jour à chaque **relâchement**.

| Algorithme | Idée | Poids négatifs | Complexité |
|---|---|---|---|
| **Dijkstra** | glouton : traiter le sommet non traité de plus petite étiquette, relâcher ses arcs ; s'arrête quand **tous** les sommets sont traités | ❌ (valuations ≥ 0) | O((V+E) log V) avec un tas |
| **Bellman-Ford** | relâcher **tous** les arcs, \|S\|−1 fois, puis une étape de contrôle | ✅ et **détecte les circuits absorbants** | O(V×E) |
| **A\*** | f(n) = **g(n)** (coût réel déjà parcouru) + **h(n)** (heuristique, par exemple la distance à vol d'oiseau) | — | plus rapide sur les graphes spatiaux |

Références : C1 slides 63-114, C2 p.13.

**Exemple de Dijkstra du cours** : M → N (4) → L (6) → S (11), soit **11 min**. Le passage direct N → S donnait 12 min (C1 slides 85-90).

**Variantes** (C2 p.14-15)
- **k plus courts chemins** ou chemins disjoints, pour la *diversité de chemins* : rediriger le trafic en cas de panne.
- **Contraintes d'exclusion** (interdire un nœud ou une arête) et **d'inclusion** (imposer un passage).

## 5. Connexité, robustesse, résilience, flots (C1, C2)

**Connexité**
- **Connexe** : une chaîne relie **chaque paire** de sommets (C1 slide 41). ⚠️ Connexe ≠ complet.
- **Composantes** : on les trouve avec un **BFS ou DFS** depuis un sommet, qu'on relance depuis chaque sommet non visité (C1 slide 48).
- **Fortement connexe** (orienté) : un chemin u → v **et** un chemin v → u. Le graphe des CFC contractées est un **DAG** (C1 slides 45-47).
- **Point d'articulation** : sommet dont la suppression déconnecte le graphe (point unique de défaillance).
- **Pont (isthme)** : même idée pour une arête (C1 slides 42-43).

**Connexité vs connectivité**
- **Connexité** = propriété **binaire** (connexe ou non).
- **Connectivité** = **nombre** qui mesure la résistance à la déconnexion. Exemple : s'il faut retirer 2 arêtes pour déconnecter, la connectivité vaut 2 (C2 p.19).

**Robustesse vs résilience**
- **Robustesse** : *résister* (garder ses propriétés malgré des suppressions).
- **Résilience** : *maintenir ou **récupérer*** son fonctionnement (C2 p.23-24).
- **Résilience des nœuds** (on supprime des nœuds) vs **résilience des bords** (on supprime des arêtes) (C2 p.25).
- Attaquer un **hub** ou un nœud à forte betweenness peut isoler des parties entières du réseau (C2 p.29).

**Flots**
- **Flot max** = capacité de la **coupe minimale**. Sert à dimensionner et à repérer les **goulots d'étranglement** (C2 p.27).
- Applications : électricité, trafic, réseaux informatiques, canalisations.

## 6. Centralités (C2 p.30-33)

| Centralité | Ce qu'elle mesure |
|---|---|
| **Degré** | nombre de liens directs |
| **Betweenness** (intermédiarité) | fréquence de passage sur les plus courts chemins : le nœud « pont » |
| **Closeness** (proximité) | 1 / Σ distances, ou (n−1)/Σ d : un nœud proche de tous en moyenne |
| **Vecteur propre** | importance héritée de celle des voisins. **Katz** l'étend aux chemins plus longs, avec une atténuation |

## 7. Communautés, évolution temporelle, spectral (C2, C3)

**Densités**
- Densité d'un groupe = **2m / [n(n−1)]**. Exemple : n = 4, m = 5 donne 10/12 ≈ **0,83** (C3 p.9).
- Densité **inter** = m₁₂ / (n₁·n₂). Exemple : 2/(3×4) ≈ **0,167**. Densité intra forte et inter faible : groupes bien séparés (C3 p.10).

**Sous-structures** (C3 p.15-16)
- **Clique** : tous reliés deux à deux.
- **k-core** : degré interne ≥ k.
- **k-clique** : distance ≤ k **dans le graphe**.
- **k-clan** : distance ≤ k **à l'intérieur du sous-graphe**.
- **Quasi-clique** : densité au-dessus d'un seuil.

**Modularité** (C3 p.17)
- Q = 1/(2m) Σ [Aᵢⱼ − kᵢkⱼ/(2m)] δ(cᵢ,cⱼ) : liens observés comparés aux liens attendus dans un modèle aléatoire.
- Q élevé = bonne partition. Ce n'est pas une vérité absolue : Q dépend de la résolution.

**Louvain** (C3 p.19, 33)
1. Chaque nœud forme sa propre communauté.
2. On **déplace** les nœuds tant que Q s'améliore (optimisation locale).
3. On **agrège** les communautés en super-nœuds.
4. On répète jusqu'à ce que Q ne s'améliore plus.

**Évolution temporelle** (C3 p.24-30)
- Six événements : **croissance, contraction, fusion, division, naissance, disparition**.
- Similarité entre instants : **Jaccard = |A ∩ B| / |A ∪ B|**. Exemple : {A,B,C} vs {A,B,C,D,E} donne 3/5 = **0,60**.
- **Stationnarité ζ** = moyenne des Jaccard successifs.

**Analyse spectrale** (C2 p.35-36)
- **Laplacien** L = D − A ; en pondéré, Lw = Dw − W.
- On étudie ses **valeurs propres**. Le nombre de valeurs propres nulles est égal au nombre de composantes connexes (ce dernier point est hors support).

## 8. Hors cours mais tombé au DS 2025 ⚠️

**Ordonnancement MPM**
- **Tâche = nœud**, antériorités = arcs. En PERT, c'est l'inverse (tâche = arc). Le Gantt représente les tâches par des barres horizontales.
- **Chemin critique** = chemin le **plus long** en durée. Il fixe la durée minimale du projet, et ses tâches ont une marge nulle.
- **Marge totale** = date au plus tard − date au plus tôt : le retard possible sans repousser la fin du projet.
- **Marge libre** = le retard possible sans décaler aucun successeur. On a toujours marge libre ≤ marge totale.

**Neo4j**
- Modèle *property graph* : les nœuds **et** les relations ont des propriétés ; les relations sont **typées et orientées**.
- Un nœud peut avoir 0 à n labels (`:Person:Student`).
- `DETACH DELETE` supprime un nœud avec ses relations.
