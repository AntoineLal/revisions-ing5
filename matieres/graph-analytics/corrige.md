# Graph Analytics : corrigé commenté

> Chaque réponse est justifiée par une ou plusieurs **citations du support de cours** (fichier et page ou slide) pour que vous puissiez vérifier vous-même. « Hors support » signale une connaissance générale qui ne figure pas dans les supports : à vérifier avec plus de prudence.


## DS 2024


### Bases : graphes, degrés, chaînes


#### GRAPH-DS24-01 : réponse **C**

Quelle affirmation est vraie concernant les arêtes et les arcs ?

- ❌ **A.** Les arêtes sont utilisées uniquement dans les graphes orientés, tandis que les arcs sont utilisés dans les graphes non orientés. (Faux : c'est inversé.)
- ❌ **B.** Les arêtes et les arcs sont exactement les mêmes dans un graphe orienté. (Faux.)
- ✅ **C.** Une arête est non orientée, tandis qu'un arc est orienté. (Vrai.)
- ❌ **D.** Une arête est représentée par une paire ordonnée, tandis qu'un arc est représenté par une paire non ordonnée. (Faux : c'est inversé.)

**Explication.** Arête = paire NON ordonnée {u,v} (graphe non orienté). Arc = paire ORDONNÉE (u,v) (graphe orienté).

**Sources :**
- « Une arête est définie par une paire non-ordonnée de sommets. » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 14*
- « Un arc est définie par une paire ordonnée de sommets. » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 15*


#### GRAPH-DS24-02 : réponse **A**

Quel est le degré d'un sommet dans un graphe ?

- ✅ **A.** Le nombre d'arêtes incidentes à ce sommet. (Vrai.)
- ❌ **B.** Le nombre de cycles passant par ce sommet. (Faux.)
- ❌ **C.** Le nombre de sommets reliés à ce sommet. (Piège : égal au nombre de voisins seulement dans un graphe simple (sans boucle ni arête multiple).)
- ❌ **D.** Le nombre de sommets dans le graphe. (Faux : c'est l'ordre du graphe.)

**Explication.** Degré = nombre d'arêtes incidentes, une boucle comptant 2. C'est différent du nombre de voisins distincts s'il y a des boucles ou des arêtes multiples. Lemme des poignées de mains : Σ degrés = 2 × |E|.

**Sources :**
- « La somme des degrés des sommets d’un graphe (orienté ou non) est égale à deux fois le nombre de ses arcs (ou arêtes). » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 18*


#### GRAPH-DS24-04 : réponse **C**

Quelle est la différence principale entre une chaîne et un chemin dans un graphe ?

- ❌ **A.** Une chaîne ne contient aucun sommet répété, alors qu'un chemin peut avoir des sommets répétés. (Faux (c'est l'inverse de la convention walk/path).)
- ❌ **B.** Une chaîne est un chemin dans un graphe où chaque arête est traversée exactement une fois, tandis qu'un chemin peut traverser plusieurs fois la même arête. (Faux : « chaîne simple » = chaque arête au plus une fois, ce n'est pas la définition de chaîne.)
- ✅ **C.** Un chemin ne contient aucun sommet répété, tandis qu'une chaîne peut avoir des sommets répétés. (Réponse probablement attendue (convention walk/path).)
- ❌ **D.** Une chaîne et un chemin sont la même chose dans tous les graphes. (Faux : ils diffèrent au moins par l'orientation.)

**Explication.** ⚠️ Question mal posée. D'après le COURS, la vraie différence est l'orientation : une chaîne est une suite d'ARÊTES (graphe non orienté), un chemin une suite d'ARCS (graphe orienté). Aucune option ne le dit. La réponse la plus probablement attendue est C, qui suit la convention anglaise walk / path (un « path » ne répète pas de sommet). À l'oral ou en cas de doute, retenez la définition du cours.

**Sources :**
- « Chaîne : Suite de sommets adjacents formant une suite d'arêtes connexes reliant un sommet à un autre » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 19*
- « Chemin : Suite de sommets adjacents formant une suite d’arcs connexes reliant un sommet à un autre » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 22*


### Connexité & connectivité


#### GRAPH-DS24-03 : réponse **B**

Dans un graphe connexe, il existe :

- ❌ **A.** Au moins un cycle. (Faux : un arbre est connexe et acyclique.)
- ✅ **B.** Un chemin entre chaque paire de sommets. (Vrai.)
- ❌ **C.** Aucun chemin entre certains sommets. (Faux : c'est la définition de non connexe.)
- ❌ **D.** Un sommet sans arête. (Faux : un sommet isolé rend le graphe non connexe (sauf graphe à 1 sommet).)

**Explication.** Connexe = il existe une chaîne (un « chemin ») entre toute paire de sommets. Un arbre est connexe sans cycle, donc A est faux.

**Sources :**
- « Un graphe (non orienté) est connexe s’il existe toujours une chaîne entre tous les couples de sommets distincts. » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 41*


#### GRAPH-DS24-06 : réponse **B**

Dans un graphe non orienté, si le graphe est connexe, cela signifie que :

- ❌ **A.** Tous les sommets sont reliés par des arêtes dans les deux sens. (Faux : ça décrirait plutôt un graphe complet.)
- ✅ **B.** Il existe un chemin entre chaque paire de sommets, mais pas nécessairement directement. (Vrai.)
- ❌ **C.** Le graphe contient au moins un cycle. (Faux (cas des arbres).)
- ❌ **D.** Le graphe a exactement une arête par sommet. (Faux.)

**Explication.** Connexe ≠ complet : deux sommets peuvent être reliés via des intermédiaires.

**Sources :**
- « Ici, on ne peut pas aller de A à D : le graphe est donc non connexe. » : *Graph Analytics — Chapitre 2 (PDF), p. 18*


#### GRAPH-DS24-15 : réponse **B**

Dans le contexte de la robustesse, que signifie la connectivité d'un graphe ?

- ❌ **A.** La capacité à relier tous les nœuds du graphe avec le minimum d'arêtes. (Faux : c'est la définition d'un arbre couvrant.)
- ✅ **B.** La capacité du graphe à rester connecté malgré la suppression d'une partie de ses éléments. (Vrai.)
- ❌ **C.** Le nombre d'arêtes dans le graphe. (Faux.)
- ❌ **D.** Le temps nécessaire pour trouver le chemin le plus court entre deux nœuds. (Faux.)

**Explication.** Connexité = propriété binaire (relié ou non). Connectivité = MESURE de la résistance à la déconnexion (par exemple : il faut supprimer 2 arêtes, donc connectivité = 2).

**Sources :**
- « Mesure la résistance d’un graphe à la déconnexion » : *Graph Analytics — Chapitre 2 (PDF), p. 19*


### Représentations


#### GRAPH-DS24-05 : réponse **B**

La matrice d'adjacence d'un graphe représente :

- ❌ **A.** Le nombre de cycles dans le graphe. (Faux.)
- ✅ **B.** Les arêtes reliant chaque paire de sommets. (Vrai.)
- ❌ **C.** Le degré de chaque sommet dans le graphe. (Faux : on peut le déduire, mais ce n'est pas ce qu'elle représente.)
- ❌ **D.** La distance minimale entre chaque paire de sommets. (Faux : c'est une matrice des distances.)

**Explication.** M(i,j) = 1 (ou le poids) s'il existe une arête ou un arc de i vers j, 0 sinon. Le degré se lit en sommant une ligne, ce n'est pas ce que la matrice représente.

**Sources :**
- « M(i,j)=1 signifie que le sommet i est prédécesseur du sommet j. » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 32*


### Analyse de trajectoire & plus courts chemins


#### GRAPH-DS24-07 : réponse **B**

Qu'est-ce que l'analyse de chemins dans les graphes ?

- ❌ **A.** Mesure de la connectivité (Faux : c'est l'analyse de connectivité.)
- ✅ **B.** Exploration des relations séquentielles. (Vrai.)
- ❌ **C.** Analyse de la centralité. (Faux.)
- ❌ **D.** Identification des clusters. (Faux : c'est la détection de communautés.)

**Explication.** L'analyse de chemins (de trajectoire) étudie les parcours, c'est-à-dire les suites de nœuds, pour trouver le « meilleur » chemin.

**Sources :**
- « L'analyse de la trajectoire dans les graphes se concentre sur la compréhension, la représentation et l'optimisation des parcours entre différents nœuds d'un graphe. » : *Graph Analytics — Chapitre 2 (PDF), p. 7*


#### GRAPH-DS24-08 : réponse **C**

L'analyse de chemins dans les graphes est utilisée pour :

- ❌ **A.** Déterminer la centralité d'un nœud en fonction de ses connexions directes. (Faux : centralité de degré.)
- ❌ **B.** Identifier des sous-ensembles de nœuds fortement interconnectés dans un graphe. (Faux : communautés.)
- ✅ **C.** Trouver la séquence optimale de nœuds reliant un point de départ à un point d'arrivée, en minimisant certains critères comme la distance ou le coût. (Vrai.)
- ❌ **D.** Analyser le nombre de cycles dans un graphe. (Faux.)

**Explication.** L'objectif est d'identifier le meilleur chemin selon un critère : distance, temps, coût…

**Sources :**
- « L'objectif de l'analyse de la trajectoire est d'identifier le meilleur chemin, c'est-à-dire celui qui optimise certains critères comme la distance, le temps, le coût » : *Graph Analytics — Chapitre 2 (PDF), p. 7*


#### GRAPH-DS24-09 : réponse **C**

L'algorithme de Dijkstra fonctionne en :

- ❌ **A.** Envisageant tous les chemins possibles et sélectionnant celui avec le poids total minimum. (Faux : c'est la force brute (exponentielle), alors que Dijkstra est polynomial.)
- ❌ **B.** Assurant que tous les nœuds sont visités dans un ordre aléatoire. (Faux : l'ordre est fixé par la plus petite étiquette.)
- ✅ **C.** Partant d'un nœud source, en explorant les voisins du nœud à chaque étape, jusqu'à ce que tous les nœuds aient été visités. (Vrai.)
- ❌ **D.** Utilisant une méthode récursive pour déterminer le chemin le plus court. (Faux.)

**Explication.** Dijkstra est glouton : à chaque étape il traite le sommet non traité de plus petite étiquette, relâche ses arcs sortants et met à jour les étiquettes des voisins, jusqu'à ce que tous les sommets soient traités.

**Sources :**
- « Le sommet suivant c’est un sommet non encore traité (non vert) qui a la plus petite étiquette » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 69*
- « Complexité algorithmique : polynomiale » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 63*


#### GRAPH-DS24-11 : réponse **B**

Dans l'algorithme de Dijkstra, quel est le rôle de la « table des distances » ?

- ❌ **A.** Indiquer les poids des arêtes du graphe. (Faux : c'est la matrice d'adjacence valuée.)
- ✅ **B.** Contenir la distance la plus courte connue entre le sommet de départ et chaque sommet du graphe. (Vrai.)
- ❌ **C.** Connaître la structure du graphe. (Faux.)
- ❌ **D.** Identifier les sommets déjà visités. (Faux : c'est l'ensemble des sommets traités (« verts »).)

**Explication.** Les étiquettes (la table des distances) donnent la meilleure distance CONNUE depuis la source. Elles sont mises à jour à chaque relâchement, et à la fin ce sont les plus courts chemins.

**Sources :**
- « Les étiquettes donnent les distances: les plus courts chemins de a vers chacun des sommets » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 73*


#### GRAPH-DS24-12 : réponse **A**

Quand l'algorithme de Dijkstra s'arrête-t-il ?

- ✅ **A.** Lorsque tous les sommets ont été visités. (Vrai.)
- ❌ **B.** Lorsque tous les sommets ont une distance infinie. (Faux.)
- ❌ **C.** Lorsque le sommet final est atteint. (Variante possible, mais pas la définition du cours.)
- ❌ **D.** Lorsque l'algorithme ne peut plus réduire la distance des sommets. (Faux : ce critère d'arrêt est celui de Bellman-Ford.)

**Explication.** Dans sa version du cours (une source vers tous les sommets), Dijkstra s'arrête quand tous les sommets ont été traités. On obtient alors la distance de s à TOUS les sommets. On peut arrêter plus tôt si on ne cherche qu'une cible, mais ce n'est pas la réponse attendue.

**Sources :**
- « A la fin de l’algorithme, on a la valeur des plus courts chemins de s à tous les autres sommets » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 63*


#### GRAPH-DS24-13 : réponse **C**

L'algorithme de Dijkstra ne peut être utilisé que pour des graphes avec :

- ❌ **A.** Des arêtes ayant des poids négatifs. (Faux : c'est le cas de Bellman-Ford.)
- ❌ **B.** Des graphes orientés uniquement. (Faux : il marche aussi en non orienté.)
- ✅ **C.** Des graphes pondérés avec des arêtes ayant des poids non négatifs. (Vrai.)
- ❌ **D.** Des graphes non pondérés. (Faux : il fonctionne (poids = 1), mais un BFS suffit dans ce cas.)

**Explication.** Dijkstra suppose des valuations positives ou nulles. Avec des poids négatifs, on utilise Bellman-Ford, qui détecte aussi les circuits absorbants.

**Sources :**
- « Cheminement optimal –Cas des valuations positives (Dijkstra) » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 63*


### Graphes valués & probabilistes


#### GRAPH-DS24-10 : réponse **B**

Un graphe probabiliste est un graphe où :

- ❌ **A.** Les sommets sont choisis aléatoirement. (Faux.)
- ✅ **B.** Les arêtes sont présentes avec une probabilité déterminée par une fonction de distribution. (Meilleure réponse (arêtes associées à des probabilités).)
- ❌ **C.** Les arêtes sont toutes équidistantes les unes des autres. (Faux.)
- ❌ **D.** Chaque sommet est connecté à tous les autres sommets. (Faux : graphe complet.)

**Explication.** Graphe probabiliste = graphe valué par des probabilités (de transition). Sa matrice de transition a des lignes qui somment à 1, et sa puissance n donne l'état après n périodes. B est l'option la plus proche.

**Sources :**
- « Un graphe valué par des probabilités est dit probabiliste ou aléatoire. » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 55*
- « La somme de chacune de ses lignes est égale à 1. » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 55*


### Robustesse, résilience & flots


#### GRAPH-DS24-14 : réponse **B**

Quel est l'impact d'une suppression de nœuds ou d'arêtes sur la robustesse d'un graphe ?

- ❌ **A.** Le graphe devient toujours déconnecté. (Faux : « toujours ».)
- ✅ **B.** Le graphe peut rester connecté ou perdre de la connectivité, selon sa robustesse. (Vrai.)
- ❌ **C.** Le graphe conserve toujours sa connectivité quelle que soit la suppression. (Faux : « toujours ».)
- ❌ **D.** La suppression de nœuds ou d'arêtes n'a aucun effet sur la robustesse. (Faux.)

**Explication.** La robustesse est justement la capacité à conserver ses propriétés (connexité…) malgré des suppressions. Le résultat dépend du graphe.

**Sources :**
- « La robustesse d'un graphe est un concept fondamental dans la théorie des graphes qui est liée à sa capacité à maintenir certaines propriétés (comme la connexité) » : *Graph Analytics — Chapitre 2 (PDF), p. 23*


#### GRAPH-DS24-16 : réponse **B**

La résilience des nœuds d'un réseau fait référence à :

- ❌ **A.** La capacité des nœuds à supporter un grand nombre d'arêtes. (Faux.)
- ✅ **B.** La capacité du réseau à maintenir la connectivité même après la suppression de certains nœuds. (Vrai.)
- ❌ **C.** La vitesse de traitement des informations entre les nœuds. (Faux.)

**Explication.** Résilience des nœuds = maintien de la connectivité quand on supprime des nœuds (résilience des bords = quand on supprime des arêtes).

**Sources :**
- « Il s'agit de la capacité d'un réseau à maintenir la connectivité même lorsque certains nœuds sont supprimés. » : *Graph Analytics — Chapitre 2 (PDF), p. 25*


#### GRAPH-DS24-17 : réponse **B**

Quel est le principal avantage du théorème Max-Flow Min-Cut en pratique ?

- ❌ **A.** Il permet de trouver le plus court chemin dans un graphe. (Faux : c'est Dijkstra / Bellman-Ford.)
- ✅ **B.** Il aide à déterminer la capacité maximale de flux à travers un réseau, ce qui est essentiel pour la gestion des ressources dans les réseaux de transport ou de communication. (Vrai.)
- ❌ **C.** Il permet de calculer le degré de chaque nœud dans un réseau. (Faux.)
- ❌ **D.** Il aide à minimiser le nombre de nœuds dans un graphe. (Faux.)

**Explication.** Flot maximal source → puits = capacité de la coupe minimale. Il sert à dimensionner et à repérer les goulots d'étranglement.

**Sources :**
- « la capacité de la coupure minimale du graphe est exactement égale au flux maximum entre le nœud source et le nœud puits » : *Graph Analytics — Chapitre 2 (PDF), p. 27*


#### GRAPH-DS24-18 : réponse **D**

Le théorème Max-Flow Min-Cut peut être appliqué dans quel domaine ?

- ❌ **A.** La gestion des réseaux électriques. (Partiel.)
- ❌ **B.** L'optimisation des routes de transport dans un réseau de trafic. (Partiel.)
- ❌ **C.** La distribution de ressources dans un réseau informatique. (Partiel.)
- ✅ **D.** Toutes les réponses ci-dessus. (Vrai.)

**Explication.** Tout réseau avec des capacités (électricité, trafic, informatique, canalisations…) relève des problèmes de flots.

**Sources :**
- « la quantité maximale de ressources pouvant être transportées à travers un réseau » : *Graph Analytics — Chapitre 2 (PDF), p. 27*


### Centralités


#### GRAPH-DS24-19 : réponse **B**

Un nœud ayant une haute centralité de degré est :

- ❌ **A.** Peu connecté et donc peu important dans le réseau. (Faux.)
- ✅ **B.** Très central, avec de nombreux liens directs avec d'autres nœuds. (Vrai.)
- ❌ **C.** Un nœud qui ne joue aucun rôle dans les chemins les plus courts. (Faux : ça concerne la betweenness, et un hub est souvent sur beaucoup de plus courts chemins.)
- ❌ **D.** Un nœud situé à l'extrémité du réseau. (Faux.)

**Explication.** Centralité de degré = nombre de liens directs.

**Sources :**
- « Centralité de degré : Mesure le nombre de liens directs d'un nœud. » : *Graph Analytics — Chapitre 2 (PDF), p. 30*


#### GRAPH-DS24-20 : réponse **B**

La centralité de betweenness mesure :

- ❌ **A.** La quantité de flux entre les nœuds du réseau. (Faux.)
- ✅ **B.** Combien de fois un nœud apparaît sur le chemin le plus court entre deux autres nœuds. (Vrai.)
- ❌ **C.** Le nombre total de nœuds dans un réseau. (Faux.)
- ❌ **D.** La proximité d'un nœud par rapport à tous les autres nœuds. (Faux : c'est la centralité de proximité (closeness).)

**Explication.** Betweenness (interdépendance / intermédiarité) = fréquence de passage sur les plus courts chemins. Un nœud à forte betweenness joue le rôle de « pont ».

**Sources :**
- « Mesure combien de fois un nœud se trouve sur le chemin le plus court entre deux autres nœuds. » : *Graph Analytics — Chapitre 2 (PDF), p. 30*


## DS déc. 2025


### Bases : graphes, degrés, chaînes


#### GRAPH-DS25-01 : réponse **B**

Dans un graphe orienté, le degré d'un nœud est :

- ❌ **A.** Toujours égal à sa centralité de degré (Faux : la centralité de degré est souvent normalisée (÷(n−1)), donc pas toujours égale.)
- ✅ **B.** La somme de son in-degree et son out-degree (Vrai.)
- ❌ **C.** Son nombre de voisins distincts (Faux.)
- ❌ **D.** Le nombre d'arêtes du graphe (Faux.)

**Explication.** En orienté : d(v) = d⁺(v) + d⁻(v), c'est-à-dire degré sortant + degré entrant. Un puits a d⁺ = 0, une source a d⁻ = 0.

**Sources :**
- « Un puits est un sommet d'un graphe orienté dont le degré sortant est égal à 0. » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 17*


#### GRAPH-DS25-04 : réponse **B**

Un arbre est :

- ❌ **A.** Un graphe orienté sans cycle (Faux : c'est un DAG.)
- ✅ **B.** Un graphe connexe non orienté sans cycles (Vrai.)
- ❌ **C.** Un sous-graphe contenant tous les cycles (Faux.)
- ❌ **D.** Un graphe complet où tous les sommets sont connectés (Faux.)

**Explication.** Arbre = graphe non orienté, connexe et acyclique (avec n sommets, il a n−1 arêtes). Un graphe orienté sans circuit s'appelle un DAG.

**Sources :**
- « Identifier et caractériser les graphes particuliers (arbres, bipartis, planaires, etc.) » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 3*
- *Hors support de cours (connaissance générale / documentation officielle)* : Définition classique de l'arbre (non détaillée dans les slides)


#### GRAPH-DS25-16 : réponse **B**

Dans un graphe orienté, un cycle simple est :

- ❌ **A.** Un cycle où chaque arête est parcourue deux fois (Faux.)
- ✅ **B.** Un cycle où aucun sommet n'est répété sauf le premier/dernier (Vrai.)
- ❌ **C.** Un cycle contenant exactement trois nœuds (Faux : c'est un triangle.)
- ❌ **D.** Un cycle où les arêtes n'ont pas de poids (Faux.)

**Explication.** Un cycle (ou circuit, en orienté) élémentaire ne repasse par aucun sommet, sauf le sommet de départ, qui est aussi le sommet d'arrivée.

**Sources :**
- « Cycle est une chaîne fermée où seul le sommet de départ apparaît deux fois . » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 20*


### Graphes valués & probabilistes


#### GRAPH-DS25-02 : réponse **B**

Lequel des éléments suivants représente un graphe pondéré ?

- ❌ **A.** Un graphe dont toutes les arêtes ont le même poids (Cas particulier sans intérêt, ce n'est pas la définition.)
- ✅ **B.** Un graphe dont les arêtes sont étiquetées avec une valeur numérique (Vrai.)
- ❌ **C.** Un graphe sans cycles (Faux : graphe acyclique.)
- ❌ **D.** Un graphe contenant uniquement des arêtes orientées (Faux : graphe orienté.)

**Explication.** Graphe valué (pondéré) : chaque arête ou arc porte une valeur (distance, coût, durée, probabilité…).

**Sources :**
- « Un graphe G = (S,A) est dit valué (ou pondéré) si on affecte à tous ses arcs » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 51*


### Ordonnancement (MPM / chemin critique)


#### GRAPH-DS25-08 : réponse **B**

Dans la méthode MPM, une tâche est représentée par :

- ❌ **A.** Une flèche (Faux : c'est PERT.)
- ✅ **B.** Un nœud (Vrai.)
- ❌ **C.** Un losange (Faux.)
- ❌ **D.** Une barre horizontale (Faux : c'est Gantt.)

**Explication.** MPM (méthode des potentiels Métra) : tâche = NŒUD, contraintes d'antériorité = arcs. En PERT, c'est l'inverse (tâche = flèche). Barre horizontale = Gantt. ⚠️ Le cours ne fait que citer le « Diagramme MPM CPM » (et le chapitre 1 appelle MPM un algorithme de flot) : c'est donc une connaissance générale.

**Sources :**
- « Calcul du chemin critique avec des tâches: Diagramme MPM CPM) » : *Graph Analytics — Chapitre 2 (PDF), p. 13*
- *Hors support de cours (connaissance générale / documentation officielle)* : Méthode MPM (ordonnancement de projet)


#### GRAPH-DS25-09 : réponse **C**

Le chemin critique dans MPM correspond :

- ❌ **A.** Au chemin ayant le plus grand nombre d'activités (Faux : c'est la durée qui compte, pas le nombre de tâches.)
- ❌ **B.** Au chemin ayant la plus grande marge (Faux : marge nulle.)
- ✅ **C.** Au chemin ayant la durée totale la plus longue (Vrai.)
- ❌ **D.** Au chemin comportant uniquement des tâches parallèles (Faux.)

**Explication.** Chemin critique = chemin le plus LONG (en durée) du début à la fin. Il fixe la durée minimale du projet, et ses tâches ont une marge nulle.

**Sources :**
- « Calcul du chemin critique avec des tâches: Diagramme MPM CPM) » : *Graph Analytics — Chapitre 2 (PDF), p. 13*
- *Hors support de cours (connaissance générale / documentation officielle)* : Méthode MPM (ordonnancement de projet)


#### GRAPH-DS25-10 : réponse **A**

La marge totale d'une tâche correspond :

- ✅ **A.** Au retard possible sans retarder la date de fin du projet (Vrai.)
- ❌ **B.** Au retard possible sans retarder la tâche suivante (Faux : c'est la marge libre.)
- ❌ **C.** À la durée totale de la tâche (Faux.)
- ❌ **D.** À la différence entre dates au plus tôt et dates au plus tard des prédécesseurs (Faux.)

**Explication.** Marge totale = date au plus tard − date au plus tôt : c'est le retard maximal qui ne repousse pas la FIN DU PROJET.

**Sources :**
- *Hors support de cours (connaissance générale / documentation officielle)* : Méthode MPM (ordonnancement de projet)


#### GRAPH-DS25-11 : réponse **C**

La marge libre d'une tâche correspond :

- ❌ **A.** Au retard possible sans retarder la date de fin du projet (Faux : c'est la marge totale.)
- ❌ **B.** Au retard possible sans modifier la durée du chemin critique (Faux : idem.)
- ✅ **C.** Au retard possible sans retarder la date au plus tôt de la tâche suivante (Vrai.)
- ❌ **D.** Au retard possible tout en gardant la même marge totale (Faux.)

**Explication.** Marge libre = retard possible sans décaler le début au plus tôt d'AUCUN successeur. On a toujours marge libre ≤ marge totale.

**Sources :**
- *Hors support de cours (connaissance générale / documentation officielle)* : Méthode MPM (ordonnancement de projet)


### Centralités


#### GRAPH-DS25-12 : réponse **C**

La centralité de proximité mesure :

- ❌ **A.** La capacité d'un nœud à connecter deux parties distantes du graphe (Faux : c'est la betweenness.)
- ❌ **B.** Le degré d'un nœud (Faux.)
- ✅ **C.** L'inverse de la distance totale d'un nœud vers tous les autres (Vrai.)
- ❌ **D.** La densité de son voisinage (Faux : c'est le coefficient de clustering.)

**Explication.** Closeness = 1 / Σ d(v,u), ou (n−1)/Σ d. Plus un nœud est proche des autres en moyenne, plus il est central. Le cours parle de « distance moyenne ».

**Sources :**
- « Centralité de proximité : Mesure la distance moyenne entre un nœud et tous les autres nœuds du réseau. » : *Graph Analytics — Chapitre 2 (PDF), p. 33*


### Neo4j


#### GRAPH-DS25-13 : réponse **A**

Dans Neo4j, les relations :

- ✅ **A.** Peuvent porter des propriétés (Vrai.)
- ❌ **B.** Sont toujours symétriques (Faux : elles sont orientées.)
- ❌ **C.** Sont automatiquement supprimées si elles n'ont pas de propriétés (Faux.)
- ❌ **D.** Ne peuvent exister qu'entre des nœuds du même label (Faux.)

**Explication.** Modèle « property graph » : les nœuds ET les relations portent des propriétés (clé → valeur). Les relations sont typées et orientées.

**Sources :**
- *Hors support de cours (connaissance générale / documentation officielle)* : Documentation Neo4j (property graph model) — non couvert par les slides


#### GRAPH-DS25-18 : réponse **A**

Dans Neo4j, un nœud peut :

- ✅ **A.** Avoir plusieurs labels (Vrai.)
- ❌ **B.** Avoir une seule relation au maximum (Faux.)
- ❌ **C.** Ne jamais contenir de propriétés (Faux.)
- ❌ **D.** Être supprimé sans supprimer les relations associées (Faux : Neo4j refuse un DELETE simple si le nœud a des relations.)

**Explication.** Un nœud peut avoir 0, 1 ou plusieurs labels (:Person:Student). Pour supprimer un nœud qui a des relations, il faut DETACH DELETE.

**Sources :**
- *Hors support de cours (connaissance générale / documentation officielle)* : Documentation Neo4j (labels, DETACH DELETE) — non couvert par les slides


### Communautés


#### GRAPH-DS25-14 : réponse **C**

Quel algorithme est utilisé pour détecter des communautés dans les graphes ?

- ❌ **A.** Dijkstra (Faux : plus court chemin.)
- ❌ **B.** PageRank (Faux : importance des nœuds.)
- ✅ **C.** Louvain (Vrai.)
- ❌ **D.** Kruskal (Faux : arbre couvrant minimal.)

**Explication.** Louvain maximise la modularité de façon heuristique (optimisation locale puis agrégation, que l'on répète).

**Sources :**
- « Une méthode heuristique efficace pour détecter des communautés en maximisant la modularité. » : *Graph Analytics — Chapitre 3 (PDF), p. 19*


### Connexité & connectivité


#### GRAPH-DS25-15 : réponse **D**

Un « bridge » (arête critique) est :

- ❌ **A.** Une arête dont la suppression crée un cycle (Faux : supprimer une arête ne crée jamais de cycle.)
- ❌ **B.** Une arête qui relie deux communautés (Pas forcément : une arête entre communautés n'est pas forcément un pont.)
- ❌ **C.** Une arête reliant deux nœuds fortement connectés (Faux.)
- ✅ **D.** Une arête dont la suppression augmente le nombre de composantes connexes (Vrai.)

**Explication.** Pont (bridge) = isthme : retirer cette arête déconnecte le graphe. C'est l'équivalent, pour les arêtes, du point d'articulation.

**Sources :**
- « Dans un graphe connexe un isthme est une arête dont la suppression créé deux composantes » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 43*


#### GRAPH-DS25-20 : réponse **A**

Une composante fortement connexe dans un graphe orienté est :

- ✅ **A.** Un sous-graphe où l'on peut aller d'un nœud à un autre dans les deux sens (Vrai.)
- ❌ **B.** Un sous-graphe contenant des cycles (Incomplet : contenir un cycle ne suffit pas.)
- ❌ **C.** Un ensemble où tous les nœuds ont un in-degree > 2 (Faux.)
- ❌ **D.** Un ensemble dont toutes les arêtes ont le même poids (Faux.)

**Explication.** CFC : pour tout u, v de la composante, il existe un chemin u → v ET un chemin v → u. Le graphe des composantes (CFC contractées) est acyclique.

**Sources :**
- « Il existe un chemin dans chaque sens entre chaque paire de sommets, en respectant les flèches. » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 45*


### Analyse spectrale


#### GRAPH-DS25-17 : réponse **B**

La matrice laplacienne d'un graphe est définie par (A = matrice d'adjacence ; D = matrice des degrés) :

- ❌ **A.** A − D (Faux : c'est −L.)
- ✅ **B.** D − A (Vrai.)
- ❌ **C.** W + A (Faux.)
- ❌ **D.** Une matrice identité appliquée au graphe (Faux.)

**Explication.** L = D − A : les degrés sur la diagonale, −1 pour chaque arête. En pondéré, Lw = Dw − W. Ses valeurs propres décrivent la structure (nombre de valeurs propres nulles = nombre de composantes connexes).

**Sources :**
- « Elle s'appuie sur les valeurs propres de la matrice du laplacien ou de la matrice d’adjacence » : *Graph Analytics — Chapitre 2 (PDF), p. 35*
- *Hors support de cours (connaissance générale / documentation officielle)* : Formule L = D − A (définition standard)


### Robustesse, résilience & flots


#### GRAPH-DS25-19 : réponse **B**

Lequel de ces éléments indique une vulnérabilité structurelle dans un graphe ?

- ❌ **A.** Une forte densité (Faux : signe de robustesse.)
- ✅ **B.** Un point d'articulation (Vrai.)
- ❌ **C.** Un degré moyen élevé (Faux : signe de robustesse.)
- ❌ **D.** Une connectivité forte (Faux : signe de robustesse.)

**Explication.** Point d'articulation = sommet dont la suppression déconnecte le graphe : c'est un point unique de défaillance.

**Sources :**
- « Dans un graphe connexe, un sommet est dit point d’articulation si le sous-graphe obtenu en le supprimant n’est pas connexe. » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 42*


## Cours


### Bases : graphes, degrés, chaînes


#### GRAPH-C01 : réponse **B**

Un graphe non orienté possède 7 arêtes. Que vaut la somme des degrés de ses sommets ?

- ❌ **A.** 7 (Faux : chaque arête est comptée deux fois.)
- ✅ **B.** 14 (Vrai.)
- ❌ **C.** 21 (Faux.)
- ❌ **D.** Impossible à savoir sans le nombre de sommets (Faux : le résultat ne dépend pas du nombre de sommets.)

**Explication.** Lemme des poignées de mains : Σ deg(v) = 2|E| = 2 × 7 = 14. Chaque arête compte une fois pour chacune de ses deux extrémités.

**Sources :**
- « La somme des degrés des sommets d’un graphe (orienté ou non) est égale à deux fois le nombre de ses arcs (ou arêtes). » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 18*


#### GRAPH-C02 : réponse **B**

Peut-on construire un graphe dont les degrés des sommets sont 3, 3, 2, 1 ?

- ❌ **A.** Oui, n'importe quelle suite de degrés est réalisable (Faux.)
- ✅ **B.** Non, car il y aurait 3 sommets de degré impair (Vrai.)
- ❌ **C.** Oui, car la somme des degrés vaut 9 (Faux : une somme impaire est justement impossible.)
- ❌ **D.** Non, car un graphe ne peut pas avoir deux sommets de même degré (Faux.)

**Explication.** Le nombre de sommets de degré impair est toujours pair. Ici 3, 3 et 1 font trois sommets impairs, et la somme 9 est impaire alors qu'elle doit valoir 2|E|. C'est donc impossible.

**Sources :**
- « Dans un graphe, le nombre de sommets de degré impair est toujours pair » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 18*


#### GRAPH-C03 : réponse **B**

Dans un graphe orienté, un sommet dont le degré sortant est nul est appelé :

- ❌ **A.** Une source (Faux : la source a un degré ENTRANT nul.)
- ✅ **B.** Un puits (Vrai.)
- ❌ **C.** Un point d'articulation (Faux.)
- ❌ **D.** Une boucle (Faux : une boucle est une arête d'un sommet vers lui-même.)

**Explication.** Puits : degré sortant = 0 (on y entre, on n'en sort pas). Source : degré entrant = 0.

**Sources :**
- « Un puits est un sommet d'un graphe orienté dont le degré sortant est égal à 0. » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 17*


#### GRAPH-C04 : réponse **B**

Une chaîne qui passe une et une seule fois par TOUTES LES ARÊTES d'un graphe est dite :

- ❌ **A.** Hamiltonienne (Faux : hamiltonien concerne les sommets.)
- ✅ **B.** Eulérienne (Vrai.)
- ❌ **C.** Élémentaire (Faux : élémentaire = aucun sommet répété.)
- ❌ **D.** Critique (Faux.)

**Explication.** Eulérien = toutes les ARÊTES une fois (le problème du dessin sans lever le crayon). Hamiltonien = tous les SOMMETS une fois.

**Sources :**
- « Chaîne Eulérienne : Chaîne passant une et une seule fois par toutes les arêtes d’un graphe. » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 27*
- « Chaîne Hamiltonienne : Chaîne passant une et une seule fois par tous les sommets d’un graphe » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 24*


#### GRAPH-C05 : réponse **B**

Une chaîne dans laquelle chaque ARÊTE apparaît au plus une fois est dite :

- ❌ **A.** Élémentaire (Faux : élémentaire concerne les sommets.)
- ✅ **B.** Simple (Vrai.)
- ❌ **C.** Fermée (Faux.)
- ❌ **D.** Eulérienne (Faux : eulérienne = TOUTES les arêtes exactement une fois.)

**Explication.** Chaîne simple : chaque arête au plus une fois. Chaîne élémentaire : chaque sommet au plus une fois. Chaîne fermée : départ = arrivée.

**Sources :**
- « Chaîne simple si chaque arête apparaît au plus une fois » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 19*


### Représentations


#### GRAPH-C06 : réponse **B**

Pour un graphe ORIENTÉ, la matrice d'adjacence :

- ❌ **A.** Est toujours symétrique (Faux : c'est le cas des graphes non orientés.)
- ✅ **B.** N'est en général pas symétrique (Vrai.)
- ❌ **C.** Contient des 1 partout sur la diagonale (Faux.)
- ❌ **D.** Contient la distance minimale entre chaque paire de sommets (Faux.)

**Explication.** M(i,j) = 1 si i → j. L'arc i → j n'implique pas l'arc j → i, donc la matrice n'est pas symétrique. La diagonale est nulle sauf en cas de boucle.

**Sources :**
- « La matrice n’est pas symétrique » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 32*


#### GRAPH-C07 : réponse **B**

Si M est la matrice d'adjacence d'un graphe, que représente le coefficient (i, j) de M³ ?

- ❌ **A.** La distance entre i et j (Faux.)
- ✅ **B.** Le nombre de chemins de longueur 3 entre i et j (Vrai.)
- ❌ **C.** Le nombre de cycles passant par i (Faux.)
- ❌ **D.** Le degré de i à la puissance 3 (Faux.)

**Explication.** M^k(i,j) compte les chemins (non forcément élémentaires) de longueur k de i vers j. Exemple du cours : M³(1,4) = 7 chemins de longueur 3 entre A et D.

**Sources :**
- « M(1,4)=7 signifie qu’il existe 7 chemins de longueur 3 entre A et D » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 37*


### Graphes valués & probabilistes


#### GRAPH-C08 : réponse **B**

Dans la matrice de transition d'un graphe probabiliste, quelle propriété est toujours vérifiée ?

- ❌ **A.** Elle est symétrique (Faux.)
- ✅ **B.** La somme de chaque ligne vaut 1 (Vrai.)
- ❌ **C.** Sa diagonale est nulle (Faux : rester dans le même état est possible.)
- ❌ **D.** La somme de chaque colonne vaut 0 (Faux.)

**Explication.** Chaque ligne donne la loi de probabilité des transitions depuis un état : elle somme à 1. On élève la matrice à la puissance n pour obtenir l'état après n périodes ; elle finit par se stabiliser (état stable).

**Sources :**
- « La somme de chacune de ses lignes est égale à 1. » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 55*
- « Elle représente alors l’état stable du graphe. » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 55*


#### GRAPH-C09 : réponse **B**

Comment obtient-on la répartition d'un graphe probabiliste après n périodes ?

- ❌ **A.** En additionnant n fois la matrice de transition (Faux.)
- ✅ **B.** En élevant la matrice de transition à la puissance n (Vrai.)
- ❌ **C.** En inversant la matrice de transition (Faux.)
- ❌ **D.** En appliquant Dijkstra n fois (Faux.)

**Explication.** État après n périodes : Pₙ = P₀ × Mⁿ.

**Sources :**
- « Il suffit pour cela d’élever la matrice de transition à la puissance n. » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 55*


### Analyse de trajectoire & plus courts chemins


#### GRAPH-C10 : réponse **B**

Dans l'exemple du cours (Dijkstra depuis M), quel est le plus court trajet de M à S et sa durée ?

- ❌ **A.** M → N → S, 12 minutes (Faux : 12 > 11.)
- ✅ **B.** M → N → L → S, 11 minutes (Vrai.)
- ❌ **C.** M → E → S, 20 minutes (Faux.)
- ❌ **D.** M → L → S, 12 minutes (Faux : M→L direct coûte 7, donc 7 + 5 = 12.)

**Explication.** M→N = 4, N→L = 2 (L atteint en 6 min), L→S = 5, soit 11 minutes. Le passage direct N→S donnait 12 minutes.

**Sources :**
- « On a trouvé le trajet le plus court menant à S : il dure 11 minutes. » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 90*
- « On mettra 5 minutes pour aller de L à S et 6 minutes pour aller de M à L soit au total 11 minutes. » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 85*


#### GRAPH-C11 : réponse **B**

Quelle caractéristique distingue Bellman-Ford de Dijkstra ?

- ❌ **A.** Bellman-Ford est plus rapide (Faux : il est plus lent.)
- ✅ **B.** Bellman-Ford accepte des poids négatifs et détecte les circuits absorbants (Vrai.)
- ❌ **C.** Bellman-Ford ne fonctionne que sur des graphes non orientés (Faux.)
- ❌ **D.** Bellman-Ford ne calcule qu'un seul plus court chemin (Faux : il calcule les plus courts chemins vers TOUS les sommets.)

**Explication.** Bellman-Ford (correction d'étiquettes) relâche tous les arcs à chaque itération, |S|−1 fois. Il tolère les poids négatifs et détecte un circuit de poids total négatif lors d'une étape de contrôle. Il est plus lent : O(V×E) contre O((V+E) log V) pour Dijkstra.

**Sources :**
- « Contrairement à l'algorithme de Dijkstra, l'algorithme de Bellman-Ford autorise la présence de certains arcs de poids négatif » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 93*


#### GRAPH-C12 : réponse **B**

Quelle est la complexité classique de Bellman-Ford (V sommets, E arêtes) ?

- ❌ **A.** O((V+E) log V) (Faux : c'est Dijkstra avec un tas.)
- ✅ **B.** O(V × E) (Vrai.)
- ❌ **C.** O(log V) (Faux.)
- ❌ **D.** O(V!) (Faux.)

**Explication.** Bellman-Ford : O(V×E). Dijkstra avec un tas : O((V+E) log V).

**Sources :**
- « Complexité classique | O((V+E) log V) avec un tas | O(V × E) » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 113*


#### GRAPH-C13 : réponse **B**

Dans A*, la fonction d'évaluation est f(n) = g(n) + h(n). Que représente h(n) ?

- ❌ **A.** Le coût réel depuis le départ jusqu'à n (Faux : ça, c'est g(n).)
- ✅ **B.** Une estimation du coût restant entre n et l'objectif (Vrai.)
- ❌ **C.** Le degré du sommet n (Faux.)
- ❌ **D.** Le nombre de sommets déjà visités (Faux.)

**Explication.** g(n) = coût réel déjà parcouru ; h(n) = heuristique, c'est-à-dire l'estimation du coût restant (par exemple la distance à vol d'oiseau). A* guide la recherche et accélère le calcul, notamment sur des graphes spatiaux.

**Sources :**
- « h(n) = estimation du coût restant entre n et l’objectif » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 114*


#### GRAPH-C14 : réponse **B**

Dans quel contexte l'algorithme A* est-il particulièrement adapté ?

- ❌ **A.** Les graphes à poids négatifs (Faux : c'est Bellman-Ford.)
- ✅ **B.** Les graphes spatiaux (réseaux routiers) avec une heuristique comme la distance à vol d'oiseau (Vrai.)
- ❌ **C.** La détection de communautés (Faux : Louvain.)
- ❌ **D.** Le calcul du flot maximal (Faux : Max-Flow / MPM (au sens du chapitre 1).)

**Explication.** A* exploite une heuristique géométrique pour explorer d'abord les directions prometteuses.

**Sources :**
- « L'algorithme A* est particulièrement utile lorsque vous avez un graphe spatial » : *Graph Analytics — Chapitre 2 (PDF), p. 13*


#### GRAPH-C15 : réponse **B**

Pour augmenter la fiabilité d'un réseau, on cherche plusieurs chemins redondants entre deux points. Quels algorithmes utilise-t-on ?

- ❌ **A.** Louvain et la modularité (Faux.)
- ✅ **B.** K-shortest paths et chemins disjoints (Vrai.)
- ❌ **C.** BFS uniquement (Faux.)
- ❌ **D.** Le calcul du laplacien (Faux.)

**Explication.** Diversité de chemins (path diversity) : on calcule les k plus courts chemins, ou des chemins disjoints, pour pouvoir rediriger le trafic en cas de panne.

**Sources :**
- « L'algorithme K-shortest paths ou les algorithmes de chemins disjoints (disjoint paths) peuvent être utilisés pour trouver plusieurs chemins entre deux points du réseau » : *Graph Analytics — Chapitre 2 (PDF), p. 14*


#### GRAPH-C16 : réponse **B**

Interdire le passage par une route fermée lors d'une recherche de chemin est un exemple de :

- ❌ **A.** Contrainte d'inclusion (Faux.)
- ✅ **B.** Contrainte d'exclusion (Vrai.)
- ❌ **C.** Centralité de proximité (Faux.)
- ❌ **D.** Résilience des bords (Faux.)

**Explication.** Exclusion : interdire des nœuds ou des arêtes. Inclusion : imposer le passage par un nœud ou une arête.

**Sources :**
- « Exclusion : Interdire le passage par certains nœuds ou arêtes » : *Graph Analytics — Chapitre 2 (PDF), p. 15*


### Connexité & connectivité


#### GRAPH-C17 : réponse **B**

Il faut supprimer au minimum 2 arêtes pour déconnecter un graphe connexe. Que peut-on dire ?

- ❌ **A.** Sa connexité vaut 2 (Faux : la connexité n'est pas un nombre.)
- ✅ **B.** Sa connectivité (en arêtes) vaut 2 (Vrai.)
- ❌ **C.** Il possède 2 composantes connexes (Faux : il est connexe, donc il n'a qu'une composante.)
- ❌ **D.** Il possède 2 points d'articulation (Faux.)

**Explication.** La connexité est binaire (connexe ou non). La connectivité est un nombre : la résistance à la déconnexion.

**Sources :**
- « Il faut supprimer 2 arêtes pour déconnecter le graphe → connectivité = 2 » : *Graph Analytics — Chapitre 2 (PDF), p. 19*


#### GRAPH-C18 : réponse **B**

Le graphe des composantes fortement connexes d'un graphe orienté (chaque CFC contractée en un sommet) est toujours :

- ❌ **A.** Complet (Faux.)
- ✅ **B.** Acyclique (Vrai.)
- ❌ **C.** Non orienté (Faux.)
- ❌ **D.** Fortement connexe (Faux (sauf s'il n'y a qu'une seule CFC).)

**Explication.** S'il y avait un circuit entre deux CFC, elles ne formeraient qu'une seule CFC. Le graphe des composantes est donc un DAG.

**Sources :**
- « Le graphe des composantes est toujours » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 47*


#### GRAPH-C19 : réponse **B**

Quels algorithmes d'exploration permettent de déterminer si un graphe est connexe et d'identifier ses composantes ?

- ❌ **A.** Dijkstra et A* (Faux.)
- ✅ **B.** DFS et BFS (Vrai.)
- ❌ **C.** Louvain et Katz (Faux.)
- ❌ **D.** Bellman-Ford et MPM (Faux.)

**Explication.** Un parcours en profondeur (DFS) ou en largeur (BFS) depuis un sommet atteint toute sa composante connexe. On relance le parcours depuis un sommet non visité pour trouver les autres composantes.

**Sources :**
- « Déterminer si les sommets du graphe sont reliés entre eux et identifier les différentes composantes connexes. » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 48*


### Robustesse, résilience & flots


#### GRAPH-C20 : réponse **B**

Quelle est la différence entre robustesse et résilience d'un réseau ?

- ❌ **A.** Aucune, ce sont des synonymes (Faux : le cours les distingue.)
- ✅ **B.** La robustesse est la capacité à résister à une perturbation ; la résilience inclut en plus la capacité à retrouver son fonctionnement après (Vrai.)
- ❌ **C.** La robustesse concerne les arêtes, la résilience concerne les nœuds (Faux : les deux notions concernent nœuds et arêtes.)
- ❌ **D.** La résilience se mesure avec la modularité (Faux.)

**Explication.** Robustesse : résister sans perdre ses propriétés. Résilience : maintenir ou RÉCUPÉRER son fonctionnement (continuité et récupération).

**Sources :**
- « Capacité à maintenir ou retrouver son fonctionnement après une perturbation. » : *Graph Analytics — Chapitre 2 (PDF), p. 24*


#### GRAPH-C21 : réponse **B**

Un attaquant veut fragmenter un réseau en supprimant un seul nœud. Quelle cible est la plus efficace selon le cours ?

- ❌ **A.** Un nœud de degré 1 en périphérie (Faux.)
- ✅ **B.** Un nœud fortement connecté, ayant beaucoup de liens vers d'autres nœuds (Vrai.)
- ❌ **C.** Un nœud choisi au hasard (Faux : les réseaux résistent bien aux pannes aléatoires, moins aux attaques ciblées.)
- ❌ **D.** Le nœud ayant le plus petit identifiant (Faux.)

**Explication.** Supprimer un nœud très connecté (un hub, ou un nœud à forte betweenness) peut isoler plusieurs parties du réseau. Les mesures de centralité servent à repérer ces nœuds critiques.

**Sources :**
- « Cibler un nœud avec plusieurs connexions vers d'autres nœuds peut être une tactique efficace pour perturber la connectivité du réseau. » : *Graph Analytics — Chapitre 2 (PDF), p. 29*


### Centralités


#### GRAPH-C22 : réponse **B**

Quelle centralité attribue un score élevé à un nœud parce qu'il est connecté à des nœuds eux-mêmes importants ?

- ❌ **A.** Centralité de degré (Faux : seul le nombre de liens compte.)
- ✅ **B.** Centralité du vecteur propre (Vrai.)
- ❌ **C.** Centralité de proximité (Faux : c'est une question de distance.)
- ❌ **D.** Densité (Faux.)

**Explication.** Centralité de vecteur propre : l'importance d'un nœud dépend de celle de ses voisins. Katz l'étend en tenant compte des chemins plus longs, avec une atténuation.

**Sources :**
- « La centralité du vecteur propre attribue des scores aux nœuds en prenant en compte la centralité de leurs voisins. » : *Graph Analytics — Chapitre 2 (PDF), p. 33*


### Communautés


#### GRAPH-C23 : réponse **B**

Une communauté de 4 nœuds contient 5 arêtes internes (graphe non orienté). Quelle est sa densité ?

- ❌ **A.** 5/16 ≈ 0,31 (Faux : n² n'est pas le bon dénominateur.)
- ✅ **B.** 10/12 ≈ 0,83 (Vrai (formule du cours).)
- ❌ **C.** 5/12 ≈ 0,42 (Faux : on a oublié le facteur 2 (ou divisé par n(n−1) au lieu de n(n−1)/2).)
- ❌ **D.** 1 (Faux : il manque un lien pour avoir une clique.)

**Explication.** Densité = 2m / [n(n−1)] = 10 / 12 ≈ 0,83. C'est équivalent à m / (n(n−1)/2) = 5/6. Le groupe a 83 % des liens possibles.

**Sources :**
- « Exemple 4 nœuds et 5 arêtes : densité = 2×5 / (4×3) = 10/12 ≈ 0,83. » : *Graph Analytics — Chapitre 3 (PDF), p. 9*


#### GRAPH-C24 : réponse **B**

Groupe A : 3 nœuds, groupe B : 4 nœuds, 2 liens entre les deux groupes. Quelle est la densité inter-communautés ?

- ❌ **A.** 2/7 ≈ 0,29 (Faux.)
- ✅ **B.** 2/12 ≈ 0,167 (Vrai.)
- ❌ **C.** 2/21 ≈ 0,095 (Faux.)
- ❌ **D.** 12/2 = 6 (Faux.)

**Explication.** Densité inter = m₁₂ / (n₁ × n₂) = 2 / (3×4) = 0,167. Une densité inter faible et une densité intra forte indiquent des groupes bien séparés.

**Sources :**
- « Densité inter = 2 / (3×4) = 0,167 » : *Graph Analytics — Chapitre 3 (PDF), p. 10*


#### GRAPH-C25 : réponse **C**

Quelle notion correspond à « un sous-graphe maximal dans lequel chaque nœud a au moins k voisins dans ce sous-graphe » ?

- ❌ **A.** k-clique (Faux.)
- ❌ **B.** k-clan (Faux.)
- ✅ **C.** k-core (Vrai.)
- ❌ **D.** Quasi-clique (Faux.)

**Explication.** k-core : degré interne ≥ k. k-clique : distance ≤ k dans le graphe. k-clan : distance ≤ k À L'INTÉRIEUR du sous-graphe. Quasi-clique : densité au-dessus d'un seuil.

**Sources :**
- « Un k-core est un sous-graphe maximal dans lequel chaque nœud a au moins k voisins dans ce sous-graphe. » : *Graph Analytics — Chapitre 3 (PDF), p. 15*


#### GRAPH-C26 : réponse **B**

Quelle est la différence entre un k-clique et un k-clan ?

- ❌ **A.** Aucune (Faux.)
- ✅ **B.** Dans un k-clan, les chemins de longueur ≤ k doivent passer À L'INTÉRIEUR du sous-graphe ; dans un k-clique, ils peuvent passer par le reste du graphe (Vrai.)
- ❌ **C.** Un k-clan exige que chaque nœud ait k voisins (Faux : c'est la définition du k-core.)
- ❌ **D.** Un k-clique a toujours une densité de 1 (Faux : seulement pour k = 1.)

**Explication.** k-clan = distance interne (dans le sous-graphe induit) ≤ k. Pour k = 1, un k-clique est une clique.

**Sources :**
- « k-clan Distance interne au sous-graphe ≤ k. » : *Graph Analytics — Chapitre 3 (PDF), p. 16*


#### GRAPH-C27 : réponse **B**

Que mesure la modularité Q d'une partition ?

- ❌ **A.** Le nombre de communautés (Faux.)
- ✅ **B.** Si les liens sont plus concentrés à l'intérieur des communautés que ce qu'on attendrait au hasard (Vrai.)
- ❌ **C.** La distance moyenne entre les nœuds (Faux.)
- ❌ **D.** La taille de la plus grande clique (Faux.)

**Explication.** Q = 1/(2m) Σ [Aᵢⱼ − kᵢkⱼ/(2m)] δ(cᵢ,cⱼ) : on compare les liens observés aux liens attendus dans un modèle aléatoire. Q élevé = partition bien structurée. Ce n'est pas une vérité absolue, Q dépend de la résolution.

**Sources :**
- « La modularité mesure si les liens sont davantage concentrés à l’intérieur des communautés que ce que l’on attendrait au hasard. » : *Graph Analytics — Chapitre 3 (PDF), p. 17*


#### GRAPH-C28 : réponse **B**

Quelles sont les deux phases que l'algorithme de Louvain répète ?

- ❌ **A.** Tri topologique puis relâchement (Faux.)
- ✅ **B.** Optimisation locale de la modularité puis agrégation des communautés en super-nœuds (Vrai.)
- ❌ **C.** Calcul des valeurs propres puis seuillage (Faux.)
- ❌ **D.** BFS puis DFS (Faux.)

**Explication.** Initialisation (chaque nœud forme sa propre communauté), puis on répète : déplacer les nœuds s'ils améliorent Q (optimisation locale), contracter les communautés en super-nœuds (agrégation). On s'arrête quand Q ne s'améliore plus.

**Sources :**
- « 5. Optimisation locale et agrégation du graphe. » : *Graph Analytics — Chapitre 3 (PDF), p. 33*


### Évolution temporelle


#### GRAPH-C29 : réponse **B**

C(t) = {A, B, C, D} et C(t+1) = {A, B, C, E}. Quelle est l'autocorrélation (indice de Jaccard) ?

- ❌ **A.** 3/4 = 0,75 (Faux : on divise par l'union, pas par la taille d'un ensemble.)
- ✅ **B.** 3/5 = 0,60 (Vrai.)
- ❌ **C.** 1/5 = 0,20 (Faux.)
- ❌ **D.** 4/5 = 0,80 (Faux.)

**Explication.** |∩| = |{A,B,C}| = 3 ; |∪| = |{A,B,C,D,E}| = 5, donc C = 3/5 = 0,60. La stationnarité ζ est la moyenne de ces C(t,t+1) sur la période.

**Sources :**
- « Résultat C = 3 / 5 = 0,60 » : *Graph Analytics — Chapitre 3 (PDF), p. 27*


#### GRAPH-C30 : réponse **A**

Semaine 2 : {A, B, C, E} ; semaine 3 : {A, C, E, F}. Quelle est l'autocorrélation entre les semaines 2 et 3 ?

- ✅ **A.** 3/5 = 0,60 (Vrai.)
- ❌ **B.** 3/4 = 0,75 (Faux.)
- ❌ **C.** 2/6 ≈ 0,33 (Faux.)
- ❌ **D.** 4/6 ≈ 0,67 (Faux.)

**Explication.** ∩ = {A, C, E} (3 éléments) ; ∪ = {A, B, C, E, F} (5 éléments), donc 0,60. C'est la même valeur qu'entre les semaines 1 et 2 (mini-TP 3 du cours).

**Sources :**
- « Rappel : indice = taille de l’intersection / taille de l’union. » : *Graph Analytics — Chapitre 3 (PDF), p. 30*


#### GRAPH-C31 : réponse **B**

Deux communautés distinctes à l'instant t n'en forment plus qu'une à t+1. Comment s'appelle cet événement ?

- ❌ **A.** Croissance (Faux : la croissance correspond à un groupe qui gagne des membres.)
- ✅ **B.** Fusion (Vrai.)
- ❌ **C.** Division (Faux : c'est l'inverse.)
- ❌ **D.** Naissance (Faux.)

**Explication.** Les six événements du cours sont : croissance, contraction, fusion, division, naissance et disparition.

**Sources :**
- « Fusion Deux communautés deviennent une. » : *Graph Analytics — Chapitre 3 (PDF), p. 24*


### Analyse spectrale


#### GRAPH-C32 : réponse **B**

Sur quoi s'appuie la distribution spectrale pondérée d'un graphe ?

- ❌ **A.** Sur les degrés uniquement (Faux.)
- ✅ **B.** Sur les valeurs propres de la matrice laplacienne (ou d'adjacence) pondérée (Vrai.)
- ❌ **C.** Sur le nombre de cliques (Faux.)
- ❌ **D.** Sur l'algorithme de Dijkstra (Faux.)

**Explication.** On pondère le laplacien (Lw) avec une matrice de poids W, puis on calcule ses valeurs propres.

**Sources :**
- « La distribution spectrale pondérée est donnée par les valeurs propres de Lw. » : *Graph Analytics — Chapitre 2 (PDF), p. 36*

