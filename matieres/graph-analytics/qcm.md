# Graph Analytics : QCM (68 questions)

> Les réponses, explications et citations sont dans [corrige.md](corrige.md). Version interactive : le site de quiz du dépôt (voir le README).


## DS 2024


### Bases : graphes, degrés, chaînes


**GRAPH-DS24-01** (1 bonne réponse) : Quelle affirmation est vraie concernant les arêtes et les arcs ?

- A. Les arêtes sont utilisées uniquement dans les graphes orientés, tandis que les arcs sont utilisés dans les graphes non orientés.
- B. Les arêtes et les arcs sont exactement les mêmes dans un graphe orienté.
- C. Une arête est non orientée, tandis qu'un arc est orienté.
- D. Une arête est représentée par une paire ordonnée, tandis qu'un arc est représenté par une paire non ordonnée.


**GRAPH-DS24-02** (1 bonne réponse) : Quel est le degré d'un sommet dans un graphe ?

- A. Le nombre d'arêtes incidentes à ce sommet.
- B. Le nombre de cycles passant par ce sommet.
- C. Le nombre de sommets reliés à ce sommet.
- D. Le nombre de sommets dans le graphe.


**GRAPH-DS24-04** (1 bonne réponse) : Quelle est la différence principale entre une chaîne et un chemin dans un graphe ?

- A. Une chaîne ne contient aucun sommet répété, alors qu'un chemin peut avoir des sommets répétés.
- B. Une chaîne est un chemin dans un graphe où chaque arête est traversée exactement une fois, tandis qu'un chemin peut traverser plusieurs fois la même arête.
- C. Un chemin ne contient aucun sommet répété, tandis qu'une chaîne peut avoir des sommets répétés.
- D. Une chaîne et un chemin sont la même chose dans tous les graphes.


### Connexité & connectivité


**GRAPH-DS24-03** (1 bonne réponse) : Dans un graphe connexe, il existe :

- A. Au moins un cycle passant par chaque sommet.
- B. Au moins un sommet relié à tous les autres.
- C. Une chaîne entre chaque paire de sommets.
- D. Une arête entre chaque paire de sommets.


**GRAPH-DS24-06** (1 bonne réponse) : Dans un graphe non orienté, si le graphe est connexe, cela signifie que :

- A. Chaque sommet est relié directement à tous les autres par une arête.
- B. Il contient au moins un cycle qui passe par tous les sommets.
- C. Chaque sommet a au moins deux voisins, donc aucun n'est isolé.
- D. Il existe une chaîne entre chaque paire de sommets, directe ou non.


**GRAPH-DS24-15** (1 bonne réponse) : Dans le contexte de la robustesse, que signifie la connectivité d'un graphe ?

- A. Le nombre minimal d'arêtes nécessaires pour relier tous les nœuds.
- B. Le fait que le graphe soit connexe ou non, sans autre nuance.
- C. Le nombre moyen de voisins directs de chaque nœud du graphe.
- D. La capacité du graphe à rester connecté malgré des suppressions.


### Représentations


**GRAPH-DS24-05** (1 bonne réponse) : La matrice d'adjacence d'un graphe représente :

- A. Le nombre de cycles dans le graphe.
- B. Les arêtes reliant chaque paire de sommets.
- C. Le degré de chaque sommet dans le graphe.
- D. La distance minimale entre chaque paire de sommets.


### Analyse de trajectoire & plus courts chemins


**GRAPH-DS24-07** (1 bonne réponse) : Qu'est-ce que l'analyse de chemins dans les graphes ?

- A. Mesure de la connectivité du graphe.
- B. Identification des clusters de nœuds.
- C. Exploration des relations séquentielles.
- D. Analyse de la centralité des nœuds.


**GRAPH-DS24-08** (1 bonne réponse) : L'analyse de chemins dans les graphes est utilisée pour :

- A. Trouver la suite de nœuds optimale entre un départ et une arrivée.
- B. Déterminer l'importance d'un nœud d'après ses connexions directes.
- C. Identifier des groupes de nœuds fortement interconnectés.
- D. Mesurer la résistance du réseau à la suppression de nœuds.


**GRAPH-DS24-09** (1 bonne réponse) : L'algorithme de Dijkstra fonctionne en :

- A. Envisageant tous les chemins possibles et gardant celui de poids minimal.
- B. Relâchant tous les arcs du graphe |S|−1 fois, dans n'importe quel ordre.
- C. Partant de la source et traitant à chaque étape le sommet non traité le plus proche.
- D. Explorant les sommets niveau par niveau, sans tenir compte des poids.


**GRAPH-DS24-11** (1 bonne réponse) : Dans l'algorithme de Dijkstra, quel est le rôle de la « table des distances » ?

- A. Garder la plus courte distance connue depuis la source pour chaque sommet.
- B. Stocker le poids de chaque arête du graphe, lu une fois au départ.
- C. Mémoriser l'ordre dans lequel les sommets ont été traités.
- D. Indiquer pour chaque sommet son prédécesseur sur le meilleur chemin.


**GRAPH-DS24-12** (1 bonne réponse) : Quand l'algorithme de Dijkstra s'arrête-t-il ?

- A. Lorsque tous les sommets ont été visités.
- B. Lorsque tous les sommets ont une distance infinie.
- C. Lorsque le sommet final est atteint.
- D. Lorsque l'algorithme ne peut plus réduire la distance des sommets.


**GRAPH-DS24-13** (1 bonne réponse) : L'algorithme de Dijkstra ne peut être utilisé que pour des graphes avec :

- A. Des arêtes de poids quelconques, même négatifs.
- B. Des graphes orientés uniquement, sans cycle.
- C. Des graphes non pondérés, où chaque arête vaut 1.
- D. Des poids positifs ou nuls sur les arêtes.


### Graphes valués & probabilistes


**GRAPH-DS24-10** (1 bonne réponse) : Un graphe probabiliste est un graphe où :

- A. Les sommets sont tirés au hasard parmi un ensemble de sommets possibles.
- B. Les arêtes ont toutes le même poids, égal à 1 divisé par leur nombre.
- C. Chaque sommet est relié à tous les autres sommets du graphe.
- D. Les arêtes sont associées à des probabilités de transition.


### Robustesse, résilience & flots


**GRAPH-DS24-14** (1 bonne réponse) : Quel est l'impact d'une suppression de nœuds ou d'arêtes sur la robustesse d'un graphe ?

- A. Le graphe devient toujours déconnecté dès la première suppression.
- B. Il peut rester connecté ou perdre de la connectivité, selon sa robustesse.
- C. Le graphe conserve toujours sa connectivité s'il possède un cycle.
- D. Seule la suppression de nœuds a un effet, pas celle d'arêtes.


**GRAPH-DS24-16** (1 bonne réponse) : La résilience des nœuds d'un réseau fait référence à :

- A. Le maintien de la connectivité quand des nœuds sont supprimés.
- B. La capacité du réseau à rester connecté quand on retire des arêtes.
- C. La capacité d'un nœud à supporter un grand nombre d'arêtes.


**GRAPH-DS24-17** (1 bonne réponse) : Quel est le principal avantage du théorème Max-Flow Min-Cut en pratique ?

- A. Trouver le plus court chemin entre une source et un puits.
- B. Déterminer le flux maximal qu'un réseau peut acheminer.
- C. Calculer le degré de chaque nœud à partir des capacités.
- D. Minimiser le nombre de nœuds pour relier la source au puits.


**GRAPH-DS24-18** (1 bonne réponse) : Le théorème Max-Flow Min-Cut peut être appliqué dans quel domaine ?

- A. La gestion des réseaux électriques.
- B. L'optimisation des routes de transport dans un réseau de trafic.
- C. La distribution de ressources dans un réseau informatique.
- D. Toutes les réponses ci-dessus.


### Centralités


**GRAPH-DS24-19** (1 bonne réponse) : Un nœud ayant une haute centralité de degré est :

- A. Un nœud situé sur beaucoup de plus courts chemins entre d'autres nœuds.
- B. Un nœud proche, en moyenne, de tous les autres nœuds du réseau.
- C. Un nœud avec de nombreux liens directs vers d'autres nœuds.
- D. Un nœud relié à des nœuds eux-mêmes très bien connectés.


**GRAPH-DS24-20** (1 bonne réponse) : La centralité de betweenness mesure :

- A. La quantité de flux qui transite entre deux nœuds voisins.
- B. La distance moyenne entre un nœud et tous les autres nœuds.
- C. Le nombre de liens directs d'un nœud, divisé par n − 1.
- D. Combien de fois un nœud est sur le plus court chemin entre deux autres.


## DS déc. 2025


### Bases : graphes, degrés, chaînes


**GRAPH-DS25-01** (1 bonne réponse) : Dans un graphe orienté, le degré d'un nœud est :

- A. La somme de son degré entrant et de son degré sortant
- B. Son degré sortant, c'est-à-dire le nombre d'arcs qui en partent
- C. Son nombre de voisins distincts, quelle que soit l'orientation
- D. Le maximum entre son degré entrant et son degré sortant


**GRAPH-DS25-04** (1 bonne réponse) : Un arbre est :

- A. Un graphe orienté sans cycle
- B. Un graphe connexe non orienté sans cycles
- C. Un sous-graphe contenant tous les cycles
- D. Un graphe complet où tous les sommets sont connectés


**GRAPH-DS25-16** (1 bonne réponse) : Dans un graphe orienté, un cycle simple est :

- A. Un cycle où chaque arc est parcouru exactement deux fois
- B. Un cycle sans sommet répété, sauf le premier/dernier
- C. Un cycle qui passe une fois par chaque sommet du graphe
- D. Un cycle qui contient exactement trois sommets distincts


### Graphes valués & probabilistes


**GRAPH-DS25-02** (1 bonne réponse) : Lequel des éléments suivants représente un graphe pondéré ?

- A. Un graphe dont toutes les arêtes ont le même poids
- B. Un graphe dont les sommets sont numérotés de 1 à n
- C. Un graphe dont chaque arête porte une valeur numérique
- D. Un graphe orienté dont chaque arc a un sens unique


### Ordonnancement (MPM / chemin critique)


**GRAPH-DS25-08** (1 bonne réponse) : Dans la méthode MPM, une tâche est représentée par :

- A. Une flèche
- B. Un nœud
- C. Un losange
- D. Une barre horizontale


**GRAPH-DS25-09** (1 bonne réponse) : Le chemin critique dans MPM correspond :

- A. Au chemin ayant le plus grand nombre d'activités
- B. Au chemin ayant la plus grande marge
- C. Au chemin ayant la durée totale la plus longue
- D. Au chemin comportant uniquement des tâches parallèles


**GRAPH-DS25-10** (1 bonne réponse) : La marge totale d'une tâche correspond :

- A. Au retard possible sans retarder la date de fin du projet
- B. Au retard possible sans retarder la tâche suivante
- C. À la durée totale de la tâche
- D. À la différence entre dates au plus tôt et dates au plus tard des prédécesseurs


**GRAPH-DS25-11** (1 bonne réponse) : La marge libre d'une tâche correspond :

- A. Au retard possible sans retarder la date de fin du projet
- B. Au retard possible sans allonger la durée totale du chemin critique
- C. À la marge totale de la tâche, diminuée de sa propre durée
- D. Au retard possible sans retarder le début au plus tôt des successeurs


### Centralités


**GRAPH-DS25-12** (1 bonne réponse) : La centralité de proximité mesure :

- A. La capacité d'un nœud à connecter deux parties distantes du graphe
- B. Le degré d'un nœud
- C. L'inverse de la distance totale d'un nœud vers tous les autres
- D. La densité de son voisinage


### Neo4j


**GRAPH-DS25-13** (1 bonne réponse) : Dans Neo4j, les relations :

- A. Peuvent porter des propriétés
- B. Sont toujours symétriques
- C. Sont automatiquement supprimées si elles n'ont pas de propriétés
- D. Ne peuvent exister qu'entre des nœuds du même label


**GRAPH-DS25-18** (1 bonne réponse) : Dans Neo4j, un nœud peut :

- A. Avoir plusieurs labels
- B. Avoir une seule relation au maximum
- C. Ne jamais contenir de propriétés
- D. Être supprimé sans supprimer les relations associées


### Communautés


**GRAPH-DS25-14** (1 bonne réponse) : Quel algorithme est utilisé pour détecter des communautés dans les graphes ?

- A. Dijkstra
- B. PageRank
- C. Louvain
- D. Kruskal


### Connexité & connectivité


**GRAPH-DS25-15** (1 bonne réponse) : Un « bridge » (arête critique) est :

- A. Une arête dont la suppression crée un cycle dans le graphe
- B. Une arête dont la suppression augmente le nombre de composantes
- C. Une arête qui relie deux communautés distinctes du graphe
- D. Une arête dont les deux extrémités sont des points d'articulation


**GRAPH-DS25-20** (1 bonne réponse) : Une composante fortement connexe dans un graphe orienté est :

- A. Un sous-graphe qui contient au moins un circuit orienté
- B. Un sous-graphe où tout nœud atteint tout autre, dans les deux sens
- C. Un sous-graphe connexe quand on ignore le sens des arcs
- D. Un sous-graphe où tous les nœuds ont un degré entrant ≥ 1


### Analyse spectrale


**GRAPH-DS25-17** (1 bonne réponse) : La matrice laplacienne d'un graphe est définie par (A = matrice d'adjacence ; D = matrice des degrés) :

- A. A − D
- B. D − A
- C. W + A
- D. Une matrice identité appliquée au graphe


### Robustesse, résilience & flots


**GRAPH-DS25-19** (1 bonne réponse) : Lequel de ces éléments indique une vulnérabilité structurelle dans un graphe ?

- A. Une forte densité de liens
- B. Un degré moyen très élevé
- C. Une connectivité en arêtes de 3
- D. Un point d'articulation


## Cours


### Bases : graphes, degrés, chaînes


**GRAPH-C01** (1 bonne réponse) : Un graphe non orienté possède 7 arêtes. Que vaut la somme des degrés de ses sommets ?

- A. 7
- B. 21
- C. Impossible à savoir sans le nombre de sommets
- D. 14


**GRAPH-C02** (1 bonne réponse) : Peut-on construire un graphe dont les degrés des sommets sont 3, 3, 2, 1 ?

- A. Non, car il y aurait 3 sommets de degré impair
- B. Oui, car on peut relier le premier sommet aux trois autres
- C. Oui, à condition d'autoriser une boucle sur un sommet
- D. Non, car deux sommets ne peuvent pas avoir le même degré


**GRAPH-C03** (1 bonne réponse) : Dans un graphe orienté, un sommet dont le degré sortant est nul est appelé :

- A. Une source
- B. Un point d'articulation
- C. Un puits
- D. Une feuille


**GRAPH-C04** (1 bonne réponse) : Une chaîne qui passe une et une seule fois par TOUTES LES ARÊTES d'un graphe est dite :

- A. Hamiltonienne
- B. Élémentaire
- C. Simple
- D. Eulérienne


**GRAPH-C05** (1 bonne réponse) : Une chaîne dans laquelle chaque ARÊTE apparaît au plus une fois est dite :

- A. Simple
- B. Élémentaire
- C. Fermée
- D. Eulérienne


### Représentations


**GRAPH-C06** (1 bonne réponse) : Pour un graphe ORIENTÉ, la matrice d'adjacence :

- A. Est toujours symétrique, comme pour un graphe non orienté
- B. N'est en général pas symétrique
- C. Est symétrique si et seulement si le graphe est sans boucle
- D. A une diagonale remplie de 1, un par sommet


**GRAPH-C07** (1 bonne réponse) : Si M est la matrice d'adjacence d'un graphe, que représente le coefficient (i, j) de M³ ?

- A. La longueur du plus court chemin entre i et j, si elle vaut 3
- B. Le nombre de chemins élémentaires de longueur ≤ 3 entre i et j
- C. Le nombre de chemins de longueur 3 entre i et j
- D. Le nombre de cycles de longueur 3 passant par i et j


### Graphes valués & probabilistes


**GRAPH-C08** (1 bonne réponse) : Dans la matrice de transition d'un graphe probabiliste, quelle propriété est toujours vérifiée ?

- A. Elle est symétrique
- B. Sa diagonale est nulle
- C. La somme de chaque colonne vaut 1
- D. La somme de chaque ligne vaut 1


**GRAPH-C09** (1 bonne réponse) : Comment obtient-on la répartition d'un graphe probabiliste après n périodes ?

- A. En élevant la matrice de transition à la puissance n
- B. En multipliant n fois l'état initial par la transposée de la matrice
- C. En additionnant n fois la matrice de transition à l'état initial
- D. En inversant la matrice de transition puis en l'élevant au carré


### Analyse de trajectoire & plus courts chemins


**GRAPH-C10** (1 bonne réponse) : Dans l'exemple du cours (Dijkstra depuis M), quel est le plus court trajet de M à S et sa durée ?

- A. M → N → S, 12 minutes
- B. M → L → S, 12 minutes
- C. M → N → L → S, 11 minutes
- D. M → N → L → S, 10 minutes


**GRAPH-C11** (1 bonne réponse) : Quelle caractéristique distingue Bellman-Ford de Dijkstra ?

- A. Bellman-Ford est plus rapide, car il évite d'utiliser une file de priorité
- B. Bellman-Ford accepte des poids négatifs et détecte les circuits absorbants
- C. Bellman-Ford trouve les chemins en ignorant les poids, comme un BFS
- D. Bellman-Ford ne calcule le plus court chemin que vers un seul sommet cible


**GRAPH-C12** (1 bonne réponse) : Quelle est la complexité classique de Bellman-Ford (V sommets, E arêtes) ?

- A. O((V+E) log V)
- B. O(V + E)
- C. O(V × E)
- D. O(V²)


**GRAPH-C13** (1 bonne réponse) : Dans A*, la fonction d'évaluation est f(n) = g(n) + h(n). Que représente h(n) ?

- A. Le coût réel parcouru depuis le départ jusqu'à n
- B. Une estimation du coût restant entre n et l'objectif
- C. Le coût total estimé d'un chemin passant par n
- D. La pénalité appliquée aux nœuds déjà visités


**GRAPH-C14** (1 bonne réponse) : Dans quel contexte l'algorithme A* est-il particulièrement adapté ?

- A. Les graphes avec des arcs de poids négatif
- B. Les graphes spatiaux, avec une heuristique de distance
- C. Les graphes sans poids, où tous les arcs se valent
- D. Les graphes denses où il faut toutes les paires de chemins


**GRAPH-C15** (1 bonne réponse) : Pour augmenter la fiabilité d'un réseau, on cherche plusieurs chemins redondants entre deux points. Quels algorithmes utilise-t-on ?

- A. Dijkstra relancé en doublant le poids des arêtes
- B. Louvain, pour regrouper les chemins en communautés
- C. Bellman-Ford, pour détecter les circuits absorbants
- D. K-shortest paths et chemins disjoints


**GRAPH-C16** (1 bonne réponse) : Interdire le passage par une route fermée lors d'une recherche de chemin est un exemple de :

- A. Contrainte d'inclusion
- B. Contrainte de capacité
- C. Contrainte d'exclusion
- D. Contrainte de résilience


### Connexité & connectivité


**GRAPH-C17** (1 bonne réponse) : Il faut supprimer au minimum 2 arêtes pour déconnecter un graphe connexe. Que peut-on dire ?

- A. Sa connectivité (en arêtes) vaut 2
- B. Sa connexité vaut 2
- C. Il possède 2 composantes connexes
- D. Il possède 2 ponts


**GRAPH-C18** (1 bonne réponse) : Le graphe des composantes fortement connexes d'un graphe orienté (chaque CFC contractée en un sommet) est toujours :

- A. Complet
- B. Fortement connexe
- C. Non orienté
- D. Acyclique


**GRAPH-C19** (1 bonne réponse) : Quels algorithmes d'exploration permettent de déterminer si un graphe est connexe et d'identifier ses composantes ?

- A. Dijkstra et A*
- B. Louvain et Katz
- C. DFS et BFS
- D. Bellman-Ford et Floyd


### Robustesse, résilience & flots


**GRAPH-C20** (1 bonne réponse) : Quelle est la différence entre robustesse et résilience d'un réseau ?

- A. La robustesse concerne les arêtes, la résilience concerne les nœuds
- B. La résilience inclut en plus la capacité à retrouver son fonctionnement
- C. La robustesse est mesurée après la panne, la résilience avant
- D. Ce sont des synonymes, employés selon le domaine d'application


**GRAPH-C21** (1 bonne réponse) : Un attaquant veut fragmenter un réseau en supprimant un seul nœud. Quelle cible est la plus efficace selon le cours ?

- A. Un nœud de degré 1 situé en périphérie du réseau
- B. Un nœud choisi au hasard, pour ne pas être détecté
- C. Un nœud ayant beaucoup de liens vers d'autres nœuds
- D. Le nœud le plus éloigné du centre du réseau


### Centralités


**GRAPH-C22** (1 bonne réponse) : Quelle centralité attribue un score élevé à un nœud parce qu'il est connecté à des nœuds eux-mêmes importants ?

- A. Centralité de degré
- B. Centralité d'intermédiarité
- C. Centralité de proximité
- D. Centralité du vecteur propre


### Communautés


**GRAPH-C23** (1 bonne réponse) : Une communauté de 4 nœuds contient 5 arêtes internes (graphe non orienté). Quelle est sa densité ?

- A. 5/16 ≈ 0,31
- B. 5/12 ≈ 0,42
- C. 10/12 ≈ 0,83
- D. 1


**GRAPH-C24** (1 bonne réponse) : Groupe A : 3 nœuds, groupe B : 4 nœuds, 2 liens entre les deux groupes. Quelle est la densité inter-communautés ?

- A. 2/12 ≈ 0,167
- B. 2/7 ≈ 0,29
- C. 2/21 ≈ 0,095
- D. 4/12 ≈ 0,33


**GRAPH-C25** (1 bonne réponse) : Quelle notion correspond à « un sous-graphe maximal dans lequel chaque nœud a au moins k voisins dans ce sous-graphe » ?

- A. k-core
- B. k-clan
- C. k-clique
- D. Quasi-clique


**GRAPH-C26** (1 bonne réponse) : Quelle est la différence entre un k-clique et un k-clan ?

- A. Un k-clan exige que chaque nœud ait au moins k voisins dans le groupe
- B. Un k-clique a toujours une densité de 1, contrairement au k-clan
- C. Un k-clan exige des chemins courts À L'INTÉRIEUR du sous-graphe
- D. Un k-clique se définit par la distance, un k-clan par la densité


**GRAPH-C27** (1 bonne réponse) : Que mesure la modularité Q d'une partition ?

- A. Si les liens sont plus concentrés dans les communautés qu'au hasard
- B. La part des nœuds qui appartiennent à une communauté non triviale
- C. Le rapport entre la taille de la plus grande et de la plus petite communauté
- D. La densité moyenne des communautés, pondérée par leur taille


**GRAPH-C28** (1 bonne réponse) : Quelles sont les deux phases que l'algorithme de Louvain répète ?

- A. Calcul des valeurs propres du laplacien, puis seuillage
- B. Suppression des arêtes les plus intermédiaires, puis recalcul
- C. Optimisation locale de la modularité, puis agrégation
- D. Fusion des deux plus proches communautés, puis mise à jour


### Évolution temporelle


**GRAPH-C29** (1 bonne réponse) : C(t) = {A, B, C, D} et C(t+1) = {A, B, C, E}. Quelle est l'autocorrélation (indice de Jaccard) ?

- A. 3/4 = 0,75
- B. 4/5 = 0,80
- C. 1/5 = 0,20
- D. 3/5 = 0,60


**GRAPH-C30** (1 bonne réponse) : Semaine 2 : {A, B, C, E} ; semaine 3 : {A, C, E, F}. Quelle est l'autocorrélation entre les semaines 2 et 3 ?

- A. 3/5 = 0,60
- B. 3/4 = 0,75
- C. 2/6 ≈ 0,33
- D. 4/6 ≈ 0,67


**GRAPH-C31** (1 bonne réponse) : Deux communautés distinctes à l'instant t n'en forment plus qu'une à t+1. Comment s'appelle cet événement ?

- A. Croissance
- B. Division
- C. Contraction
- D. Fusion


### Analyse spectrale


**GRAPH-C32** (1 bonne réponse) : Sur quoi s'appuie la distribution spectrale pondérée d'un graphe ?

- A. Sur la distribution des degrés pondérés de chaque nœud
- B. Sur les valeurs propres du laplacien pondéré
- C. Sur la distribution des poids des plus courts chemins
- D. Sur les vecteurs de centralité de Katz

