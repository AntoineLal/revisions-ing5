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

- A. Au moins un cycle.
- B. Un chemin entre chaque paire de sommets.
- C. Aucun chemin entre certains sommets.
- D. Un sommet sans arête.


**GRAPH-DS24-06** (1 bonne réponse) : Dans un graphe non orienté, si le graphe est connexe, cela signifie que :

- A. Tous les sommets sont reliés par des arêtes dans les deux sens.
- B. Il existe un chemin entre chaque paire de sommets, mais pas nécessairement directement.
- C. Le graphe contient au moins un cycle.
- D. Le graphe a exactement une arête par sommet.


**GRAPH-DS24-15** (1 bonne réponse) : Dans le contexte de la robustesse, que signifie la connectivité d'un graphe ?

- A. La capacité à relier tous les nœuds du graphe avec le minimum d'arêtes.
- B. La capacité du graphe à rester connecté malgré la suppression d'une partie de ses éléments.
- C. Le nombre d'arêtes dans le graphe.
- D. Le temps nécessaire pour trouver le chemin le plus court entre deux nœuds.


### Représentations


**GRAPH-DS24-05** (1 bonne réponse) : La matrice d'adjacence d'un graphe représente :

- A. Le nombre de cycles dans le graphe.
- B. Les arêtes reliant chaque paire de sommets.
- C. Le degré de chaque sommet dans le graphe.
- D. La distance minimale entre chaque paire de sommets.


### Analyse de trajectoire & plus courts chemins


**GRAPH-DS24-07** (1 bonne réponse) : Qu'est-ce que l'analyse de chemins dans les graphes ?

- A. Mesure de la connectivité
- B. Exploration des relations séquentielles.
- C. Analyse de la centralité.
- D. Identification des clusters.


**GRAPH-DS24-08** (1 bonne réponse) : L'analyse de chemins dans les graphes est utilisée pour :

- A. Déterminer la centralité d'un nœud en fonction de ses connexions directes.
- B. Identifier des sous-ensembles de nœuds fortement interconnectés dans un graphe.
- C. Trouver la séquence optimale de nœuds reliant un point de départ à un point d'arrivée, en minimisant certains critères comme la distance ou le coût.
- D. Analyser le nombre de cycles dans un graphe.


**GRAPH-DS24-09** (1 bonne réponse) : L'algorithme de Dijkstra fonctionne en :

- A. Envisageant tous les chemins possibles et sélectionnant celui avec le poids total minimum.
- B. Assurant que tous les nœuds sont visités dans un ordre aléatoire.
- C. Partant d'un nœud source, en explorant les voisins du nœud à chaque étape, jusqu'à ce que tous les nœuds aient été visités.
- D. Utilisant une méthode récursive pour déterminer le chemin le plus court.


**GRAPH-DS24-11** (1 bonne réponse) : Dans l'algorithme de Dijkstra, quel est le rôle de la « table des distances » ?

- A. Indiquer les poids des arêtes du graphe.
- B. Contenir la distance la plus courte connue entre le sommet de départ et chaque sommet du graphe.
- C. Connaître la structure du graphe.
- D. Identifier les sommets déjà visités.


**GRAPH-DS24-12** (1 bonne réponse) : Quand l'algorithme de Dijkstra s'arrête-t-il ?

- A. Lorsque tous les sommets ont été visités.
- B. Lorsque tous les sommets ont une distance infinie.
- C. Lorsque le sommet final est atteint.
- D. Lorsque l'algorithme ne peut plus réduire la distance des sommets.


**GRAPH-DS24-13** (1 bonne réponse) : L'algorithme de Dijkstra ne peut être utilisé que pour des graphes avec :

- A. Des arêtes ayant des poids négatifs.
- B. Des graphes orientés uniquement.
- C. Des graphes pondérés avec des arêtes ayant des poids non négatifs.
- D. Des graphes non pondérés.


### Graphes valués & probabilistes


**GRAPH-DS24-10** (1 bonne réponse) : Un graphe probabiliste est un graphe où :

- A. Les sommets sont choisis aléatoirement.
- B. Les arêtes sont présentes avec une probabilité déterminée par une fonction de distribution.
- C. Les arêtes sont toutes équidistantes les unes des autres.
- D. Chaque sommet est connecté à tous les autres sommets.


### Robustesse, résilience & flots


**GRAPH-DS24-14** (1 bonne réponse) : Quel est l'impact d'une suppression de nœuds ou d'arêtes sur la robustesse d'un graphe ?

- A. Le graphe devient toujours déconnecté.
- B. Le graphe peut rester connecté ou perdre de la connectivité, selon sa robustesse.
- C. Le graphe conserve toujours sa connectivité quelle que soit la suppression.
- D. La suppression de nœuds ou d'arêtes n'a aucun effet sur la robustesse.


**GRAPH-DS24-16** (1 bonne réponse) : La résilience des nœuds d'un réseau fait référence à :

- A. La capacité des nœuds à supporter un grand nombre d'arêtes.
- B. La capacité du réseau à maintenir la connectivité même après la suppression de certains nœuds.
- C. La vitesse de traitement des informations entre les nœuds.


**GRAPH-DS24-17** (1 bonne réponse) : Quel est le principal avantage du théorème Max-Flow Min-Cut en pratique ?

- A. Il permet de trouver le plus court chemin dans un graphe.
- B. Il aide à déterminer la capacité maximale de flux à travers un réseau, ce qui est essentiel pour la gestion des ressources dans les réseaux de transport ou de communication.
- C. Il permet de calculer le degré de chaque nœud dans un réseau.
- D. Il aide à minimiser le nombre de nœuds dans un graphe.


**GRAPH-DS24-18** (1 bonne réponse) : Le théorème Max-Flow Min-Cut peut être appliqué dans quel domaine ?

- A. La gestion des réseaux électriques.
- B. L'optimisation des routes de transport dans un réseau de trafic.
- C. La distribution de ressources dans un réseau informatique.
- D. Toutes les réponses ci-dessus.


### Centralités


**GRAPH-DS24-19** (1 bonne réponse) : Un nœud ayant une haute centralité de degré est :

- A. Peu connecté et donc peu important dans le réseau.
- B. Très central, avec de nombreux liens directs avec d'autres nœuds.
- C. Un nœud qui ne joue aucun rôle dans les chemins les plus courts.
- D. Un nœud situé à l'extrémité du réseau.


**GRAPH-DS24-20** (1 bonne réponse) : La centralité de betweenness mesure :

- A. La quantité de flux entre les nœuds du réseau.
- B. Combien de fois un nœud apparaît sur le chemin le plus court entre deux autres nœuds.
- C. Le nombre total de nœuds dans un réseau.
- D. La proximité d'un nœud par rapport à tous les autres nœuds.


## DS déc. 2025


### Bases : graphes, degrés, chaînes


**GRAPH-DS25-01** (1 bonne réponse) : Dans un graphe orienté, le degré d'un nœud est :

- A. Toujours égal à sa centralité de degré
- B. La somme de son in-degree et son out-degree
- C. Son nombre de voisins distincts
- D. Le nombre d'arêtes du graphe


**GRAPH-DS25-04** (1 bonne réponse) : Un arbre est :

- A. Un graphe orienté sans cycle
- B. Un graphe connexe non orienté sans cycles
- C. Un sous-graphe contenant tous les cycles
- D. Un graphe complet où tous les sommets sont connectés


**GRAPH-DS25-16** (1 bonne réponse) : Dans un graphe orienté, un cycle simple est :

- A. Un cycle où chaque arête est parcourue deux fois
- B. Un cycle où aucun sommet n'est répété sauf le premier/dernier
- C. Un cycle contenant exactement trois nœuds
- D. Un cycle où les arêtes n'ont pas de poids


### Graphes valués & probabilistes


**GRAPH-DS25-02** (1 bonne réponse) : Lequel des éléments suivants représente un graphe pondéré ?

- A. Un graphe dont toutes les arêtes ont le même poids
- B. Un graphe dont les arêtes sont étiquetées avec une valeur numérique
- C. Un graphe sans cycles
- D. Un graphe contenant uniquement des arêtes orientées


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
- B. Au retard possible sans modifier la durée du chemin critique
- C. Au retard possible sans retarder la date au plus tôt de la tâche suivante
- D. Au retard possible tout en gardant la même marge totale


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

- A. Une arête dont la suppression crée un cycle
- B. Une arête qui relie deux communautés
- C. Une arête reliant deux nœuds fortement connectés
- D. Une arête dont la suppression augmente le nombre de composantes connexes


**GRAPH-DS25-20** (1 bonne réponse) : Une composante fortement connexe dans un graphe orienté est :

- A. Un sous-graphe où l'on peut aller d'un nœud à un autre dans les deux sens
- B. Un sous-graphe contenant des cycles
- C. Un ensemble où tous les nœuds ont un in-degree > 2
- D. Un ensemble dont toutes les arêtes ont le même poids


### Analyse spectrale


**GRAPH-DS25-17** (1 bonne réponse) : La matrice laplacienne d'un graphe est définie par (A = matrice d'adjacence ; D = matrice des degrés) :

- A. A − D
- B. D − A
- C. W + A
- D. Une matrice identité appliquée au graphe


### Robustesse, résilience & flots


**GRAPH-DS25-19** (1 bonne réponse) : Lequel de ces éléments indique une vulnérabilité structurelle dans un graphe ?

- A. Une forte densité
- B. Un point d'articulation
- C. Un degré moyen élevé
- D. Une connectivité forte


## Cours


### Bases : graphes, degrés, chaînes


**GRAPH-C01** (1 bonne réponse) : Un graphe non orienté possède 7 arêtes. Que vaut la somme des degrés de ses sommets ?

- A. 7
- B. 14
- C. 21
- D. Impossible à savoir sans le nombre de sommets


**GRAPH-C02** (1 bonne réponse) : Peut-on construire un graphe dont les degrés des sommets sont 3, 3, 2, 1 ?

- A. Oui, n'importe quelle suite de degrés est réalisable
- B. Non, car il y aurait 3 sommets de degré impair
- C. Oui, car la somme des degrés vaut 9
- D. Non, car un graphe ne peut pas avoir deux sommets de même degré


**GRAPH-C03** (1 bonne réponse) : Dans un graphe orienté, un sommet dont le degré sortant est nul est appelé :

- A. Une source
- B. Un puits
- C. Un point d'articulation
- D. Une boucle


**GRAPH-C04** (1 bonne réponse) : Une chaîne qui passe une et une seule fois par TOUTES LES ARÊTES d'un graphe est dite :

- A. Hamiltonienne
- B. Eulérienne
- C. Élémentaire
- D. Critique


**GRAPH-C05** (1 bonne réponse) : Une chaîne dans laquelle chaque ARÊTE apparaît au plus une fois est dite :

- A. Élémentaire
- B. Simple
- C. Fermée
- D. Eulérienne


### Représentations


**GRAPH-C06** (1 bonne réponse) : Pour un graphe ORIENTÉ, la matrice d'adjacence :

- A. Est toujours symétrique
- B. N'est en général pas symétrique
- C. Contient des 1 partout sur la diagonale
- D. Contient la distance minimale entre chaque paire de sommets


**GRAPH-C07** (1 bonne réponse) : Si M est la matrice d'adjacence d'un graphe, que représente le coefficient (i, j) de M³ ?

- A. La distance entre i et j
- B. Le nombre de chemins de longueur 3 entre i et j
- C. Le nombre de cycles passant par i
- D. Le degré de i à la puissance 3


### Graphes valués & probabilistes


**GRAPH-C08** (1 bonne réponse) : Dans la matrice de transition d'un graphe probabiliste, quelle propriété est toujours vérifiée ?

- A. Elle est symétrique
- B. La somme de chaque ligne vaut 1
- C. Sa diagonale est nulle
- D. La somme de chaque colonne vaut 0


**GRAPH-C09** (1 bonne réponse) : Comment obtient-on la répartition d'un graphe probabiliste après n périodes ?

- A. En additionnant n fois la matrice de transition
- B. En élevant la matrice de transition à la puissance n
- C. En inversant la matrice de transition
- D. En appliquant Dijkstra n fois


### Analyse de trajectoire & plus courts chemins


**GRAPH-C10** (1 bonne réponse) : Dans l'exemple du cours (Dijkstra depuis M), quel est le plus court trajet de M à S et sa durée ?

- A. M → N → S, 12 minutes
- B. M → N → L → S, 11 minutes
- C. M → E → S, 20 minutes
- D. M → L → S, 12 minutes


**GRAPH-C11** (1 bonne réponse) : Quelle caractéristique distingue Bellman-Ford de Dijkstra ?

- A. Bellman-Ford est plus rapide
- B. Bellman-Ford accepte des poids négatifs et détecte les circuits absorbants
- C. Bellman-Ford ne fonctionne que sur des graphes non orientés
- D. Bellman-Ford ne calcule qu'un seul plus court chemin


**GRAPH-C12** (1 bonne réponse) : Quelle est la complexité classique de Bellman-Ford (V sommets, E arêtes) ?

- A. O((V+E) log V)
- B. O(V × E)
- C. O(log V)
- D. O(V!)


**GRAPH-C13** (1 bonne réponse) : Dans A*, la fonction d'évaluation est f(n) = g(n) + h(n). Que représente h(n) ?

- A. Le coût réel depuis le départ jusqu'à n
- B. Une estimation du coût restant entre n et l'objectif
- C. Le degré du sommet n
- D. Le nombre de sommets déjà visités


**GRAPH-C14** (1 bonne réponse) : Dans quel contexte l'algorithme A* est-il particulièrement adapté ?

- A. Les graphes à poids négatifs
- B. Les graphes spatiaux (réseaux routiers) avec une heuristique comme la distance à vol d'oiseau
- C. La détection de communautés
- D. Le calcul du flot maximal


**GRAPH-C15** (1 bonne réponse) : Pour augmenter la fiabilité d'un réseau, on cherche plusieurs chemins redondants entre deux points. Quels algorithmes utilise-t-on ?

- A. Louvain et la modularité
- B. K-shortest paths et chemins disjoints
- C. BFS uniquement
- D. Le calcul du laplacien


**GRAPH-C16** (1 bonne réponse) : Interdire le passage par une route fermée lors d'une recherche de chemin est un exemple de :

- A. Contrainte d'inclusion
- B. Contrainte d'exclusion
- C. Centralité de proximité
- D. Résilience des bords


### Connexité & connectivité


**GRAPH-C17** (1 bonne réponse) : Il faut supprimer au minimum 2 arêtes pour déconnecter un graphe connexe. Que peut-on dire ?

- A. Sa connexité vaut 2
- B. Sa connectivité (en arêtes) vaut 2
- C. Il possède 2 composantes connexes
- D. Il possède 2 points d'articulation


**GRAPH-C18** (1 bonne réponse) : Le graphe des composantes fortement connexes d'un graphe orienté (chaque CFC contractée en un sommet) est toujours :

- A. Complet
- B. Acyclique
- C. Non orienté
- D. Fortement connexe


**GRAPH-C19** (1 bonne réponse) : Quels algorithmes d'exploration permettent de déterminer si un graphe est connexe et d'identifier ses composantes ?

- A. Dijkstra et A*
- B. DFS et BFS
- C. Louvain et Katz
- D. Bellman-Ford et MPM


### Robustesse, résilience & flots


**GRAPH-C20** (1 bonne réponse) : Quelle est la différence entre robustesse et résilience d'un réseau ?

- A. Aucune, ce sont des synonymes
- B. La robustesse est la capacité à résister à une perturbation ; la résilience inclut en plus la capacité à retrouver son fonctionnement après
- C. La robustesse concerne les arêtes, la résilience concerne les nœuds
- D. La résilience se mesure avec la modularité


**GRAPH-C21** (1 bonne réponse) : Un attaquant veut fragmenter un réseau en supprimant un seul nœud. Quelle cible est la plus efficace selon le cours ?

- A. Un nœud de degré 1 en périphérie
- B. Un nœud fortement connecté, ayant beaucoup de liens vers d'autres nœuds
- C. Un nœud choisi au hasard
- D. Le nœud ayant le plus petit identifiant


### Centralités


**GRAPH-C22** (1 bonne réponse) : Quelle centralité attribue un score élevé à un nœud parce qu'il est connecté à des nœuds eux-mêmes importants ?

- A. Centralité de degré
- B. Centralité du vecteur propre
- C. Centralité de proximité
- D. Densité


### Communautés


**GRAPH-C23** (1 bonne réponse) : Une communauté de 4 nœuds contient 5 arêtes internes (graphe non orienté). Quelle est sa densité ?

- A. 5/16 ≈ 0,31
- B. 10/12 ≈ 0,83
- C. 5/12 ≈ 0,42
- D. 1


**GRAPH-C24** (1 bonne réponse) : Groupe A : 3 nœuds, groupe B : 4 nœuds, 2 liens entre les deux groupes. Quelle est la densité inter-communautés ?

- A. 2/7 ≈ 0,29
- B. 2/12 ≈ 0,167
- C. 2/21 ≈ 0,095
- D. 12/2 = 6


**GRAPH-C25** (1 bonne réponse) : Quelle notion correspond à « un sous-graphe maximal dans lequel chaque nœud a au moins k voisins dans ce sous-graphe » ?

- A. k-clique
- B. k-clan
- C. k-core
- D. Quasi-clique


**GRAPH-C26** (1 bonne réponse) : Quelle est la différence entre un k-clique et un k-clan ?

- A. Aucune
- B. Dans un k-clan, les chemins de longueur ≤ k doivent passer À L'INTÉRIEUR du sous-graphe ; dans un k-clique, ils peuvent passer par le reste du graphe
- C. Un k-clan exige que chaque nœud ait k voisins
- D. Un k-clique a toujours une densité de 1


**GRAPH-C27** (1 bonne réponse) : Que mesure la modularité Q d'une partition ?

- A. Le nombre de communautés
- B. Si les liens sont plus concentrés à l'intérieur des communautés que ce qu'on attendrait au hasard
- C. La distance moyenne entre les nœuds
- D. La taille de la plus grande clique


**GRAPH-C28** (1 bonne réponse) : Quelles sont les deux phases que l'algorithme de Louvain répète ?

- A. Tri topologique puis relâchement
- B. Optimisation locale de la modularité puis agrégation des communautés en super-nœuds
- C. Calcul des valeurs propres puis seuillage
- D. BFS puis DFS


### Évolution temporelle


**GRAPH-C29** (1 bonne réponse) : C(t) = {A, B, C, D} et C(t+1) = {A, B, C, E}. Quelle est l'autocorrélation (indice de Jaccard) ?

- A. 3/4 = 0,75
- B. 3/5 = 0,60
- C. 1/5 = 0,20
- D. 4/5 = 0,80


**GRAPH-C30** (1 bonne réponse) : Semaine 2 : {A, B, C, E} ; semaine 3 : {A, C, E, F}. Quelle est l'autocorrélation entre les semaines 2 et 3 ?

- A. 3/5 = 0,60
- B. 3/4 = 0,75
- C. 2/6 ≈ 0,33
- D. 4/6 ≈ 0,67


**GRAPH-C31** (1 bonne réponse) : Deux communautés distinctes à l'instant t n'en forment plus qu'une à t+1. Comment s'appelle cet événement ?

- A. Croissance
- B. Fusion
- C. Division
- D. Naissance


### Analyse spectrale


**GRAPH-C32** (1 bonne réponse) : Sur quoi s'appuie la distribution spectrale pondérée d'un graphe ?

- A. Sur les degrés uniquement
- B. Sur les valeurs propres de la matrice laplacienne (ou d'adjacence) pondérée
- C. Sur le nombre de cliques
- D. Sur l'algorithme de Dijkstra

