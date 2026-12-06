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


#### GRAPH-DS24-03 : réponse **C**

Dans un graphe connexe, il existe :

- ❌ **A.** Au moins un cycle passant par chaque sommet. (Faux : un arbre est connexe et acyclique.)
- ❌ **B.** Au moins un sommet relié à tous les autres. (Faux : la chaîne A–B–C–D est connexe, aucun sommet n'est relié à tous.)
- ✅ **C.** Une chaîne entre chaque paire de sommets. (Vrai.)
- ❌ **D.** Une arête entre chaque paire de sommets. (Faux : c'est un graphe complet (cas particulier de graphe connexe).)

**Explication.** Connexe = il existe une chaîne (un « chemin ») entre toute paire de sommets. Un arbre est connexe sans aucun cycle, et une chaîne A–B–C est connexe sans qu'aucun sommet soit relié à tous les autres.

**Sources :**
- « Un graphe (non orienté) est connexe s’il existe toujours une chaîne entre tous les couples de sommets distincts. » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 41*


#### GRAPH-DS24-06 : réponse **D**

Dans un graphe non orienté, si le graphe est connexe, cela signifie que :

- ❌ **A.** Chaque sommet est relié directement à tous les autres par une arête. (Faux : ça décrit un graphe complet.)
- ❌ **B.** Il contient au moins un cycle qui passe par tous les sommets. (Faux : c'est un cycle hamiltonien ; un arbre est connexe sans cycle.)
- ❌ **C.** Chaque sommet a au moins deux voisins, donc aucun n'est isolé. (Faux : les feuilles d'un arbre n'ont qu'un voisin.)
- ✅ **D.** Il existe une chaîne entre chaque paire de sommets, directe ou non. (Vrai : connexe ≠ complet.)

**Explication.** Connexe ≠ complet : deux sommets peuvent être reliés via des intermédiaires.

**Sources :**
- « Ici, on ne peut pas aller de A à D : le graphe est donc non connexe. » : *Graph Analytics — Chapitre 2 (PDF), p. 18*


#### GRAPH-DS24-15 : réponse **D**

Dans le contexte de la robustesse, que signifie la connectivité d'un graphe ?

- ❌ **A.** Le nombre minimal d'arêtes nécessaires pour relier tous les nœuds. (Faux : c'est la taille d'un arbre couvrant (n − 1).)
- ❌ **B.** Le fait que le graphe soit connexe ou non, sans autre nuance. (Faux : c'est la connexité, propriété binaire.)
- ❌ **C.** Le nombre moyen de voisins directs de chaque nœud du graphe. (Faux : c'est le degré moyen.)
- ✅ **D.** La capacité du graphe à rester connecté malgré des suppressions. (Vrai : la connectivité MESURE la résistance à la déconnexion.)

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


#### GRAPH-DS24-07 : réponse **C**

Qu'est-ce que l'analyse de chemins dans les graphes ?

- ❌ **A.** Mesure de la connectivité du graphe. (Faux : c'est l'analyse de connectivité.)
- ❌ **B.** Identification des clusters de nœuds. (Faux : c'est la détection de communautés.)
- ✅ **C.** Exploration des relations séquentielles. (Vrai.)
- ❌ **D.** Analyse de la centralité des nœuds. (Faux : c'est l'analyse de centralité.)

**Explication.** L'analyse de chemins (de trajectoire) étudie les parcours, c'est-à-dire les suites de nœuds, pour trouver le « meilleur » chemin.

**Sources :**
- « L'analyse de la trajectoire dans les graphes se concentre sur la compréhension, la représentation et l'optimisation des parcours entre différents nœuds d'un graphe. » : *Graph Analytics — Chapitre 2 (PDF), p. 7*


#### GRAPH-DS24-08 : réponse **A**

L'analyse de chemins dans les graphes est utilisée pour :

- ✅ **A.** Trouver la suite de nœuds optimale entre un départ et une arrivée. (Vrai : en minimisant un critère (distance, temps, coût…).)
- ❌ **B.** Déterminer l'importance d'un nœud d'après ses connexions directes. (Faux : centralité de degré.)
- ❌ **C.** Identifier des groupes de nœuds fortement interconnectés. (Faux : communautés.)
- ❌ **D.** Mesurer la résistance du réseau à la suppression de nœuds. (Faux : robustesse.)

**Explication.** L'objectif est d'identifier le meilleur chemin selon un critère : distance, temps, coût…

**Sources :**
- « L'objectif de l'analyse de la trajectoire est d'identifier le meilleur chemin, c'est-à-dire celui qui optimise certains critères comme la distance, le temps, le coût » : *Graph Analytics — Chapitre 2 (PDF), p. 7*


#### GRAPH-DS24-09 : réponse **C**

L'algorithme de Dijkstra fonctionne en :

- ❌ **A.** Envisageant tous les chemins possibles et gardant celui de poids minimal. (Faux : c'est la force brute (exponentielle), alors que Dijkstra est polynomial.)
- ❌ **B.** Relâchant tous les arcs du graphe |S|−1 fois, dans n'importe quel ordre. (Faux : c'est Bellman-Ford.)
- ✅ **C.** Partant de la source et traitant à chaque étape le sommet non traité le plus proche. (Vrai : choix glouton de la plus petite étiquette.)
- ❌ **D.** Explorant les sommets niveau par niveau, sans tenir compte des poids. (Faux : c'est un BFS.)

**Explication.** Dijkstra est glouton : à chaque étape il traite le sommet non traité de plus petite étiquette, relâche ses arcs sortants et met à jour les étiquettes des voisins, jusqu'à ce que tous les sommets soient traités.

**Sources :**
- « Le sommet suivant c’est un sommet non encore traité (non vert) qui a la plus petite étiquette » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 69*
- « Complexité algorithmique : polynomiale » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 63*


#### GRAPH-DS24-11 : réponse **A**

Dans l'algorithme de Dijkstra, quel est le rôle de la « table des distances » ?

- ✅ **A.** Garder la plus courte distance connue depuis la source pour chaque sommet. (Vrai : mise à jour à chaque relâchement.)
- ❌ **B.** Stocker le poids de chaque arête du graphe, lu une fois au départ. (Faux : c'est la matrice d'adjacence valuée.)
- ❌ **C.** Mémoriser l'ordre dans lequel les sommets ont été traités. (Faux : c'est l'ensemble des sommets traités (« verts »).)
- ❌ **D.** Indiquer pour chaque sommet son prédécesseur sur le meilleur chemin. (Faux : c'est la table des prédécesseurs, qui sert à reconstruire le chemin.)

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


#### GRAPH-DS24-13 : réponse **D**

L'algorithme de Dijkstra ne peut être utilisé que pour des graphes avec :

- ❌ **A.** Des arêtes de poids quelconques, même négatifs. (Faux : c'est le cas de Bellman-Ford.)
- ❌ **B.** Des graphes orientés uniquement, sans cycle. (Faux : il marche aussi en non orienté et avec des cycles.)
- ❌ **C.** Des graphes non pondérés, où chaque arête vaut 1. (Faux : il fonctionne (poids = 1), mais un BFS suffit dans ce cas.)
- ✅ **D.** Des poids positifs ou nuls sur les arêtes. (Vrai.)

**Explication.** Dijkstra suppose des valuations positives ou nulles. Avec des poids négatifs, on utilise Bellman-Ford, qui détecte aussi les circuits absorbants.

**Sources :**
- « Cheminement optimal –Cas des valuations positives (Dijkstra) » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 63*


### Graphes valués & probabilistes


#### GRAPH-DS24-10 : réponse **D**

Un graphe probabiliste est un graphe où :

- ❌ **A.** Les sommets sont tirés au hasard parmi un ensemble de sommets possibles. (Faux.)
- ❌ **B.** Les arêtes ont toutes le même poids, égal à 1 divisé par leur nombre. (Faux : les probabilités ne sont pas forcément égales ; ce sont les lignes qui somment à 1.)
- ❌ **C.** Chaque sommet est relié à tous les autres sommets du graphe. (Faux : c'est un graphe complet.)
- ✅ **D.** Les arêtes sont associées à des probabilités de transition. (Vrai.)

**Explication.** Graphe probabiliste = graphe valué par des probabilités (de transition). Sa matrice de transition a des lignes qui somment à 1, et sa puissance n donne l'état après n périodes.

**Sources :**
- « Un graphe valué par des probabilités est dit probabiliste ou aléatoire. » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 55*
- « La somme de chacune de ses lignes est égale à 1. » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 55*


### Robustesse, résilience & flots


#### GRAPH-DS24-14 : réponse **B**

Quel est l'impact d'une suppression de nœuds ou d'arêtes sur la robustesse d'un graphe ?

- ❌ **A.** Le graphe devient toujours déconnecté dès la première suppression. (Faux : « toujours ».)
- ✅ **B.** Il peut rester connecté ou perdre de la connectivité, selon sa robustesse. (Vrai.)
- ❌ **C.** Le graphe conserve toujours sa connectivité s'il possède un cycle. (Faux : un cycle ne protège pas de toutes les suppressions.)
- ❌ **D.** Seule la suppression de nœuds a un effet, pas celle d'arêtes. (Faux : supprimer un pont (une arête) peut déconnecter le graphe.)

**Explication.** La robustesse est justement la capacité à conserver ses propriétés (connexité…) malgré des suppressions. Le résultat dépend du graphe.

**Sources :**
- « La robustesse d'un graphe est un concept fondamental dans la théorie des graphes qui est liée à sa capacité à maintenir certaines propriétés (comme la connexité) » : *Graph Analytics — Chapitre 2 (PDF), p. 23*


#### GRAPH-DS24-16 : réponse **A**

La résilience des nœuds d'un réseau fait référence à :

- ✅ **A.** Le maintien de la connectivité quand des nœuds sont supprimés. (Vrai.)
- ❌ **B.** La capacité du réseau à rester connecté quand on retire des arêtes. (Faux : c'est la résilience des bords (arêtes).)
- ❌ **C.** La capacité d'un nœud à supporter un grand nombre d'arêtes. (Faux.)

**Explication.** Résilience des nœuds = maintien de la connectivité quand on supprime des nœuds (résilience des bords = quand on supprime des arêtes).

**Sources :**
- « Il s'agit de la capacité d'un réseau à maintenir la connectivité même lorsque certains nœuds sont supprimés. » : *Graph Analytics — Chapitre 2 (PDF), p. 25*


#### GRAPH-DS24-17 : réponse **B**

Quel est le principal avantage du théorème Max-Flow Min-Cut en pratique ?

- ❌ **A.** Trouver le plus court chemin entre une source et un puits. (Faux : c'est Dijkstra / Bellman-Ford.)
- ✅ **B.** Déterminer le flux maximal qu'un réseau peut acheminer. (Vrai : utile pour dimensionner un réseau et repérer les goulots.)
- ❌ **C.** Calculer le degré de chaque nœud à partir des capacités. (Faux.)
- ❌ **D.** Minimiser le nombre de nœuds pour relier la source au puits. (Faux.)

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


#### GRAPH-DS24-19 : réponse **C**

Un nœud ayant une haute centralité de degré est :

- ❌ **A.** Un nœud situé sur beaucoup de plus courts chemins entre d'autres nœuds. (Faux : c'est la betweenness (souvent élevée aussi, mais ce n'est pas la définition).)
- ❌ **B.** Un nœud proche, en moyenne, de tous les autres nœuds du réseau. (Faux : c'est la centralité de proximité.)
- ✅ **C.** Un nœud avec de nombreux liens directs vers d'autres nœuds. (Vrai.)
- ❌ **D.** Un nœud relié à des nœuds eux-mêmes très bien connectés. (Faux : c'est la centralité du vecteur propre.)

**Explication.** Centralité de degré = nombre de liens directs.

**Sources :**
- « Centralité de degré : Mesure le nombre de liens directs d'un nœud. » : *Graph Analytics — Chapitre 2 (PDF), p. 30*


#### GRAPH-DS24-20 : réponse **D**

La centralité de betweenness mesure :

- ❌ **A.** La quantité de flux qui transite entre deux nœuds voisins. (Faux.)
- ❌ **B.** La distance moyenne entre un nœud et tous les autres nœuds. (Faux : c'est la centralité de proximité (closeness).)
- ❌ **C.** Le nombre de liens directs d'un nœud, divisé par n − 1. (Faux : c'est la centralité de degré normalisée.)
- ✅ **D.** Combien de fois un nœud est sur le plus court chemin entre deux autres. (Vrai.)

**Explication.** Betweenness (interdépendance / intermédiarité) = fréquence de passage sur les plus courts chemins. Un nœud à forte betweenness joue le rôle de « pont ».

**Sources :**
- « Mesure combien de fois un nœud se trouve sur le chemin le plus court entre deux autres nœuds. » : *Graph Analytics — Chapitre 2 (PDF), p. 30*


## DS déc. 2025


### Bases : graphes, degrés, chaînes


#### GRAPH-DS25-01 : réponse **A**

Dans un graphe orienté, le degré d'un nœud est :

- ✅ **A.** La somme de son degré entrant et de son degré sortant (Vrai : d(v) = d⁺(v) + d⁻(v).)
- ❌ **B.** Son degré sortant, c'est-à-dire le nombre d'arcs qui en partent (Faux : ce n'est que d⁺(v).)
- ❌ **C.** Son nombre de voisins distincts, quelle que soit l'orientation (Faux : différent dès qu'il y a des arcs dans les deux sens (u→v et v→u).)
- ❌ **D.** Le maximum entre son degré entrant et son degré sortant (Faux.)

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

- ❌ **A.** Un cycle où chaque arc est parcouru exactement deux fois (Faux.)
- ✅ **B.** Un cycle sans sommet répété, sauf le premier/dernier (Vrai.)
- ❌ **C.** Un cycle qui passe une fois par chaque sommet du graphe (Faux : c'est un cycle hamiltonien.)
- ❌ **D.** Un cycle qui contient exactement trois sommets distincts (Faux : c'est un triangle.)

**Explication.** Un cycle (ou circuit, en orienté) élémentaire ne repasse par aucun sommet, sauf le sommet de départ, qui est aussi le sommet d'arrivée.

**Sources :**
- « Cycle est une chaîne fermée où seul le sommet de départ apparaît deux fois . » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 20*


### Graphes valués & probabilistes


#### GRAPH-DS25-02 : réponse **C**

Lequel des éléments suivants représente un graphe pondéré ?

- ❌ **A.** Un graphe dont toutes les arêtes ont le même poids (Cas particulier sans intérêt, ce n'est pas la définition.)
- ❌ **B.** Un graphe dont les sommets sont numérotés de 1 à n (Faux : numéroter les sommets ne pondère rien.)
- ✅ **C.** Un graphe dont chaque arête porte une valeur numérique (Vrai.)
- ❌ **D.** Un graphe orienté dont chaque arc a un sens unique (Faux : c'est un graphe orienté.)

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


#### GRAPH-DS25-11 : réponse **D**

La marge libre d'une tâche correspond :

- ❌ **A.** Au retard possible sans retarder la date de fin du projet (Faux : c'est la marge totale.)
- ❌ **B.** Au retard possible sans allonger la durée totale du chemin critique (Faux : idem, c'est la marge totale.)
- ❌ **C.** À la marge totale de la tâche, diminuée de sa propre durée (Faux : formule inventée.)
- ✅ **D.** Au retard possible sans retarder le début au plus tôt des successeurs (Vrai.)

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


#### GRAPH-DS25-15 : réponse **B**

Un « bridge » (arête critique) est :

- ❌ **A.** Une arête dont la suppression crée un cycle dans le graphe (Faux : supprimer une arête ne crée jamais de cycle.)
- ✅ **B.** Une arête dont la suppression augmente le nombre de composantes (Vrai.)
- ❌ **C.** Une arête qui relie deux communautés distinctes du graphe (Pas forcément : une arête entre communautés n'est pas forcément un pont.)
- ❌ **D.** Une arête dont les deux extrémités sont des points d'articulation (Faux : deux points d'articulation peuvent être reliés par une arête d'un cycle.)

**Explication.** Pont (bridge) = isthme : retirer cette arête déconnecte le graphe. C'est l'équivalent, pour les arêtes, du point d'articulation.

**Sources :**
- « Dans un graphe connexe un isthme est une arête dont la suppression créé deux composantes » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 43*


#### GRAPH-DS25-20 : réponse **B**

Une composante fortement connexe dans un graphe orienté est :

- ❌ **A.** Un sous-graphe qui contient au moins un circuit orienté (Incomplet : contenir un circuit ne suffit pas.)
- ✅ **B.** Un sous-graphe où tout nœud atteint tout autre, dans les deux sens (Vrai.)
- ❌ **C.** Un sous-graphe connexe quand on ignore le sens des arcs (Faux : c'est la connexité FAIBLE.)
- ❌ **D.** Un sous-graphe où tous les nœuds ont un degré entrant ≥ 1 (Faux.)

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


#### GRAPH-DS25-19 : réponse **D**

Lequel de ces éléments indique une vulnérabilité structurelle dans un graphe ?

- ❌ **A.** Une forte densité de liens (Faux : signe de robustesse.)
- ❌ **B.** Un degré moyen très élevé (Faux : signe de robustesse.)
- ❌ **C.** Une connectivité en arêtes de 3 (Faux : il faut supprimer 3 arêtes pour déconnecter : signe de robustesse.)
- ✅ **D.** Un point d'articulation (Vrai.)

**Explication.** Point d'articulation = sommet dont la suppression déconnecte le graphe : c'est un point unique de défaillance.

**Sources :**
- « Dans un graphe connexe, un sommet est dit point d’articulation si le sous-graphe obtenu en le supprimant n’est pas connexe. » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 42*


## Cours


### Bases : graphes, degrés, chaînes


#### GRAPH-C01 : réponse **D**

Un graphe non orienté possède 7 arêtes. Que vaut la somme des degrés de ses sommets ?

- ❌ **A.** 7 (Faux : chaque arête est comptée deux fois.)
- ❌ **B.** 21 (Faux.)
- ❌ **C.** Impossible à savoir sans le nombre de sommets (Faux : le résultat ne dépend pas du nombre de sommets.)
- ✅ **D.** 14 (Vrai : 2 × 7.)

**Explication.** Lemme des poignées de mains : Σ deg(v) = 2|E| = 2 × 7 = 14. Chaque arête compte une fois pour chacune de ses deux extrémités.

**Sources :**
- « La somme des degrés des sommets d’un graphe (orienté ou non) est égale à deux fois le nombre de ses arcs (ou arêtes). » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 18*


#### GRAPH-C02 : réponse **A**

Peut-on construire un graphe dont les degrés des sommets sont 3, 3, 2, 1 ?

- ✅ **A.** Non, car il y aurait 3 sommets de degré impair (Vrai : la somme 9 est impaire, alors qu'elle doit valoir 2|E|.)
- ❌ **B.** Oui, car on peut relier le premier sommet aux trois autres (Faux : il resterait des degrés impossibles à compléter ; la somme impaire l'interdit de toute façon.)
- ❌ **C.** Oui, à condition d'autoriser une boucle sur un sommet (Faux : une boucle ajoute 2 au degré, la somme resterait impaire.)
- ❌ **D.** Non, car deux sommets ne peuvent pas avoir le même degré (Faux : deux sommets peuvent tout à fait avoir le même degré.)

**Explication.** Le nombre de sommets de degré impair est toujours pair. Ici 3, 3 et 1 font trois sommets impairs, et la somme 9 est impaire alors qu'elle doit valoir 2|E|. C'est donc impossible.

**Sources :**
- « Dans un graphe, le nombre de sommets de degré impair est toujours pair » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 18*


#### GRAPH-C03 : réponse **C**

Dans un graphe orienté, un sommet dont le degré sortant est nul est appelé :

- ❌ **A.** Une source (Faux : la source a un degré ENTRANT nul.)
- ❌ **B.** Un point d'articulation (Faux : un point d'articulation déconnecte le graphe si on le retire.)
- ✅ **C.** Un puits (Vrai.)
- ❌ **D.** Une feuille (Faux : terme employé pour les arbres (sommet de degré 1).)

**Explication.** Puits : degré sortant = 0 (on y entre, on n'en sort pas). Source : degré entrant = 0.

**Sources :**
- « Un puits est un sommet d'un graphe orienté dont le degré sortant est égal à 0. » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 17*


#### GRAPH-C04 : réponse **D**

Une chaîne qui passe une et une seule fois par TOUTES LES ARÊTES d'un graphe est dite :

- ❌ **A.** Hamiltonienne (Faux : hamiltonien concerne les SOMMETS.)
- ❌ **B.** Élémentaire (Faux : élémentaire = aucun sommet répété.)
- ❌ **C.** Simple (Faux : simple = chaque arête AU PLUS une fois, pas forcément toutes.)
- ✅ **D.** Eulérienne (Vrai.)

**Explication.** Eulérien = toutes les ARÊTES une fois (le problème du dessin sans lever le crayon). Hamiltonien = tous les SOMMETS une fois.

**Sources :**
- « Chaîne Eulérienne : Chaîne passant une et une seule fois par toutes les arêtes d’un graphe. » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 27*
- « Chaîne Hamiltonienne : Chaîne passant une et une seule fois par tous les sommets d’un graphe » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 24*


#### GRAPH-C05 : réponse **A**

Une chaîne dans laquelle chaque ARÊTE apparaît au plus une fois est dite :

- ✅ **A.** Simple (Vrai.)
- ❌ **B.** Élémentaire (Faux : élémentaire concerne les sommets.)
- ❌ **C.** Fermée (Faux : fermée = départ et arrivée confondus.)
- ❌ **D.** Eulérienne (Faux : eulérienne = TOUTES les arêtes exactement une fois.)

**Explication.** Chaîne simple : chaque arête au plus une fois. Chaîne élémentaire : chaque sommet au plus une fois. Chaîne fermée : départ = arrivée.

**Sources :**
- « Chaîne simple si chaque arête apparaît au plus une fois » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 19*


### Représentations


#### GRAPH-C06 : réponse **B**

Pour un graphe ORIENTÉ, la matrice d'adjacence :

- ❌ **A.** Est toujours symétrique, comme pour un graphe non orienté (Faux : c'est le cas des graphes non orientés.)
- ✅ **B.** N'est en général pas symétrique (Vrai : i → j n'implique pas j → i.)
- ❌ **C.** Est symétrique si et seulement si le graphe est sans boucle (Faux : les boucles ne concernent que la diagonale, pas la symétrie.)
- ❌ **D.** A une diagonale remplie de 1, un par sommet (Faux : la diagonale est nulle sauf boucle.)

**Explication.** M(i,j) = 1 si i → j. L'arc i → j n'implique pas l'arc j → i, donc la matrice n'est pas symétrique. La diagonale est nulle sauf en cas de boucle.

**Sources :**
- « La matrice n’est pas symétrique » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 32*


#### GRAPH-C07 : réponse **C**

Si M est la matrice d'adjacence d'un graphe, que représente le coefficient (i, j) de M³ ?

- ❌ **A.** La longueur du plus court chemin entre i et j, si elle vaut 3 (Faux : Mᵏ compte des chemins, il ne donne pas de distance.)
- ❌ **B.** Le nombre de chemins élémentaires de longueur ≤ 3 entre i et j (Faux : longueur EXACTEMENT 3, et les chemins ne sont pas forcément élémentaires.)
- ✅ **C.** Le nombre de chemins de longueur 3 entre i et j (Vrai.)
- ❌ **D.** Le nombre de cycles de longueur 3 passant par i et j (Faux : seuls les coefficients diagonaux M³(i,i) concernent des circuits.)

**Explication.** M^k(i,j) compte les chemins (non forcément élémentaires) de longueur k de i vers j. Exemple du cours : M³(1,4) = 7 chemins de longueur 3 entre A et D.

**Sources :**
- « M(1,4)=7 signifie qu’il existe 7 chemins de longueur 3 entre A et D » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 37*


### Graphes valués & probabilistes


#### GRAPH-C08 : réponse **D**

Dans la matrice de transition d'un graphe probabiliste, quelle propriété est toujours vérifiée ?

- ❌ **A.** Elle est symétrique (Faux.)
- ❌ **B.** Sa diagonale est nulle (Faux : rester dans le même état est possible.)
- ❌ **C.** La somme de chaque colonne vaut 1 (Faux : ce sont les LIGNES (transitions depuis un état) qui somment à 1.)
- ✅ **D.** La somme de chaque ligne vaut 1 (Vrai.)

**Explication.** Chaque ligne donne la loi de probabilité des transitions depuis un état : elle somme à 1. On élève la matrice à la puissance n pour obtenir l'état après n périodes ; elle finit par se stabiliser (état stable).

**Sources :**
- « La somme de chacune de ses lignes est égale à 1. » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 55*
- « Elle représente alors l’état stable du graphe. » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 55*


#### GRAPH-C09 : réponse **A**

Comment obtient-on la répartition d'un graphe probabiliste après n périodes ?

- ✅ **A.** En élevant la matrice de transition à la puissance n (Vrai : Pₙ = P₀ × Mⁿ.)
- ❌ **B.** En multipliant n fois l'état initial par la transposée de la matrice (Faux : on utilise M, pas sa transposée (P₀ est un vecteur ligne).)
- ❌ **C.** En additionnant n fois la matrice de transition à l'état initial (Faux : on multiplie, on n'additionne pas.)
- ❌ **D.** En inversant la matrice de transition puis en l'élevant au carré (Faux.)

**Explication.** État après n périodes : Pₙ = P₀ × Mⁿ.

**Sources :**
- « Il suffit pour cela d’élever la matrice de transition à la puissance n. » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 55*


### Analyse de trajectoire & plus courts chemins


#### GRAPH-C10 : réponse **C**

Dans l'exemple du cours (Dijkstra depuis M), quel est le plus court trajet de M à S et sa durée ?

- ❌ **A.** M → N → S, 12 minutes (Faux : 12 > 11.)
- ❌ **B.** M → L → S, 12 minutes (Faux : M→L direct coûte 7, donc 7 + 5 = 12.)
- ✅ **C.** M → N → L → S, 11 minutes (Vrai.)
- ❌ **D.** M → N → L → S, 10 minutes (Faux : 4 + 2 + 5 = 11.)

**Explication.** M→N = 4, N→L = 2 (L atteint en 6 min), L→S = 5, soit 11 minutes. Le passage direct N→S donnait 12 minutes.

**Sources :**
- « On a trouvé le trajet le plus court menant à S : il dure 11 minutes. » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 90*
- « On mettra 5 minutes pour aller de L à S et 6 minutes pour aller de M à L soit au total 11 minutes. » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 85*


#### GRAPH-C11 : réponse **B**

Quelle caractéristique distingue Bellman-Ford de Dijkstra ?

- ❌ **A.** Bellman-Ford est plus rapide, car il évite d'utiliser une file de priorité (Faux : il est plus lent, O(V×E).)
- ✅ **B.** Bellman-Ford accepte des poids négatifs et détecte les circuits absorbants (Vrai.)
- ❌ **C.** Bellman-Ford trouve les chemins en ignorant les poids, comme un BFS (Faux : il tient compte des poids.)
- ❌ **D.** Bellman-Ford ne calcule le plus court chemin que vers un seul sommet cible (Faux : il calcule les plus courts chemins vers TOUS les sommets.)

**Explication.** Bellman-Ford (correction d'étiquettes) relâche tous les arcs à chaque itération, |S|−1 fois. Il tolère les poids négatifs et détecte un circuit de poids total négatif lors d'une étape de contrôle. Il est plus lent : O(V×E) contre O((V+E) log V) pour Dijkstra.

**Sources :**
- « Contrairement à l'algorithme de Dijkstra, l'algorithme de Bellman-Ford autorise la présence de certains arcs de poids négatif » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 93*


#### GRAPH-C12 : réponse **C**

Quelle est la complexité classique de Bellman-Ford (V sommets, E arêtes) ?

- ❌ **A.** O((V+E) log V) (Faux : c'est Dijkstra avec un tas.)
- ❌ **B.** O(V + E) (Faux : c'est un simple parcours BFS/DFS.)
- ✅ **C.** O(V × E) (Vrai.)
- ❌ **D.** O(V²) (Faux : c'est Dijkstra sans tas.)

**Explication.** Bellman-Ford : O(V×E). Dijkstra avec un tas : O((V+E) log V).

**Sources :**
- « Complexité classique | O((V+E) log V) avec un tas | O(V × E) » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 113*


#### GRAPH-C13 : réponse **B**

Dans A*, la fonction d'évaluation est f(n) = g(n) + h(n). Que représente h(n) ?

- ❌ **A.** Le coût réel parcouru depuis le départ jusqu'à n (Faux : ça, c'est g(n).)
- ✅ **B.** Une estimation du coût restant entre n et l'objectif (Vrai.)
- ❌ **C.** Le coût total estimé d'un chemin passant par n (Faux : ça, c'est f(n).)
- ❌ **D.** La pénalité appliquée aux nœuds déjà visités (Faux.)

**Explication.** g(n) = coût réel déjà parcouru ; h(n) = heuristique, c'est-à-dire l'estimation du coût restant (par exemple la distance à vol d'oiseau). A* guide la recherche et accélère le calcul, notamment sur des graphes spatiaux.

**Sources :**
- « h(n) = estimation du coût restant entre n et l’objectif » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 114*


#### GRAPH-C14 : réponse **B**

Dans quel contexte l'algorithme A* est-il particulièrement adapté ?

- ❌ **A.** Les graphes avec des arcs de poids négatif (Faux : c'est Bellman-Ford.)
- ✅ **B.** Les graphes spatiaux, avec une heuristique de distance (Vrai : par exemple la distance à vol d'oiseau sur un réseau routier.)
- ❌ **C.** Les graphes sans poids, où tous les arcs se valent (Faux : un simple BFS suffit.)
- ❌ **D.** Les graphes denses où il faut toutes les paires de chemins (Faux : ce n'est pas l'objectif d'A*, qui cherche un chemin vers UN objectif.)

**Explication.** A* exploite une heuristique géométrique pour explorer d'abord les directions prometteuses.

**Sources :**
- « L'algorithme A* est particulièrement utile lorsque vous avez un graphe spatial » : *Graph Analytics — Chapitre 2 (PDF), p. 13*


#### GRAPH-C15 : réponse **D**

Pour augmenter la fiabilité d'un réseau, on cherche plusieurs chemins redondants entre deux points. Quels algorithmes utilise-t-on ?

- ❌ **A.** Dijkstra relancé en doublant le poids des arêtes (Faux : pas une méthode du cours.)
- ❌ **B.** Louvain, pour regrouper les chemins en communautés (Faux : Louvain détecte des communautés, pas des chemins.)
- ❌ **C.** Bellman-Ford, pour détecter les circuits absorbants (Faux : sans rapport avec la redondance.)
- ✅ **D.** K-shortest paths et chemins disjoints (Vrai.)

**Explication.** Diversité de chemins (path diversity) : on calcule les k plus courts chemins, ou des chemins disjoints, pour pouvoir rediriger le trafic en cas de panne.

**Sources :**
- « L'algorithme K-shortest paths ou les algorithmes de chemins disjoints (disjoint paths) peuvent être utilisés pour trouver plusieurs chemins entre deux points du réseau » : *Graph Analytics — Chapitre 2 (PDF), p. 14*


#### GRAPH-C16 : réponse **C**

Interdire le passage par une route fermée lors d'une recherche de chemin est un exemple de :

- ❌ **A.** Contrainte d'inclusion (Faux : l'inclusion IMPOSE un passage.)
- ❌ **B.** Contrainte de capacité (Faux : la capacité concerne les flots.)
- ✅ **C.** Contrainte d'exclusion (Vrai.)
- ❌ **D.** Contrainte de résilience (Faux.)

**Explication.** Exclusion : interdire des nœuds ou des arêtes. Inclusion : imposer le passage par un nœud ou une arête.

**Sources :**
- « Exclusion : Interdire le passage par certains nœuds ou arêtes » : *Graph Analytics — Chapitre 2 (PDF), p. 15*


### Connexité & connectivité


#### GRAPH-C17 : réponse **A**

Il faut supprimer au minimum 2 arêtes pour déconnecter un graphe connexe. Que peut-on dire ?

- ✅ **A.** Sa connectivité (en arêtes) vaut 2 (Vrai.)
- ❌ **B.** Sa connexité vaut 2 (Faux : la connexité n'est pas un nombre (connexe ou non).)
- ❌ **C.** Il possède 2 composantes connexes (Faux : il est connexe, donc une seule composante.)
- ❌ **D.** Il possède 2 ponts (Faux : un pont suffirait à lui seul à déconnecter le graphe.)

**Explication.** La connexité est binaire (connexe ou non). La connectivité est un nombre : la résistance à la déconnexion.

**Sources :**
- « Il faut supprimer 2 arêtes pour déconnecter le graphe → connectivité = 2 » : *Graph Analytics — Chapitre 2 (PDF), p. 19*


#### GRAPH-C18 : réponse **D**

Le graphe des composantes fortement connexes d'un graphe orienté (chaque CFC contractée en un sommet) est toujours :

- ❌ **A.** Complet (Faux.)
- ❌ **B.** Fortement connexe (Faux (sauf s'il n'y a qu'une seule CFC).)
- ❌ **C.** Non orienté (Faux.)
- ✅ **D.** Acyclique (Vrai : c'est un DAG.)

**Explication.** S'il y avait un circuit entre deux CFC, elles ne formeraient qu'une seule CFC. Le graphe des composantes est donc un DAG.

**Sources :**
- « Le graphe des composantes est toujours » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 47*


#### GRAPH-C19 : réponse **C**

Quels algorithmes d'exploration permettent de déterminer si un graphe est connexe et d'identifier ses composantes ?

- ❌ **A.** Dijkstra et A* (Faux : plus courts chemins.)
- ❌ **B.** Louvain et Katz (Faux : communautés et centralité.)
- ✅ **C.** DFS et BFS (Vrai.)
- ❌ **D.** Bellman-Ford et Floyd (Faux : plus courts chemins.)

**Explication.** Un parcours en profondeur (DFS) ou en largeur (BFS) depuis un sommet atteint toute sa composante connexe. On relance le parcours depuis un sommet non visité pour trouver les autres composantes.

**Sources :**
- « Déterminer si les sommets du graphe sont reliés entre eux et identifier les différentes composantes connexes. » : *Graph Analytics — Chapitre 1 : théorie des graphes (PPTX), slide 48*


### Robustesse, résilience & flots


#### GRAPH-C20 : réponse **B**

Quelle est la différence entre robustesse et résilience d'un réseau ?

- ❌ **A.** La robustesse concerne les arêtes, la résilience concerne les nœuds (Faux : les deux notions concernent nœuds et arêtes.)
- ✅ **B.** La résilience inclut en plus la capacité à retrouver son fonctionnement (Vrai : robustesse = résister ; résilience = résister ET récupérer.)
- ❌ **C.** La robustesse est mesurée après la panne, la résilience avant (Faux : c'est plutôt l'inverse, la résilience inclut l'après.)
- ❌ **D.** Ce sont des synonymes, employés selon le domaine d'application (Faux : le cours les distingue.)

**Explication.** Robustesse : résister sans perdre ses propriétés. Résilience : maintenir ou RÉCUPÉRER son fonctionnement (continuité et récupération).

**Sources :**
- « Capacité à maintenir ou retrouver son fonctionnement après une perturbation. » : *Graph Analytics — Chapitre 2 (PDF), p. 24*


#### GRAPH-C21 : réponse **C**

Un attaquant veut fragmenter un réseau en supprimant un seul nœud. Quelle cible est la plus efficace selon le cours ?

- ❌ **A.** Un nœud de degré 1 situé en périphérie du réseau (Faux : sa suppression n'isole que lui-même.)
- ❌ **B.** Un nœud choisi au hasard, pour ne pas être détecté (Faux : les réseaux résistent bien aux pannes aléatoires.)
- ✅ **C.** Un nœud ayant beaucoup de liens vers d'autres nœuds (Vrai : un hub.)
- ❌ **D.** Le nœud le plus éloigné du centre du réseau (Faux : un nœud périphérique a peu d'impact.)

**Explication.** Supprimer un nœud très connecté (un hub, ou un nœud à forte betweenness) peut isoler plusieurs parties du réseau. Les mesures de centralité servent à repérer ces nœuds critiques.

**Sources :**
- « Cibler un nœud avec plusieurs connexions vers d'autres nœuds peut être une tactique efficace pour perturber la connectivité du réseau. » : *Graph Analytics — Chapitre 2 (PDF), p. 29*


### Centralités


#### GRAPH-C22 : réponse **D**

Quelle centralité attribue un score élevé à un nœud parce qu'il est connecté à des nœuds eux-mêmes importants ?

- ❌ **A.** Centralité de degré (Faux : seul le nombre de liens compte.)
- ❌ **B.** Centralité d'intermédiarité (Faux : elle compte le passage sur les plus courts chemins.)
- ❌ **C.** Centralité de proximité (Faux : c'est une question de distance.)
- ✅ **D.** Centralité du vecteur propre (Vrai.)

**Explication.** Centralité de vecteur propre : l'importance d'un nœud dépend de celle de ses voisins. Katz l'étend en tenant compte des chemins plus longs, avec une atténuation.

**Sources :**
- « La centralité du vecteur propre attribue des scores aux nœuds en prenant en compte la centralité de leurs voisins. » : *Graph Analytics — Chapitre 2 (PDF), p. 33*


### Communautés


#### GRAPH-C23 : réponse **C**

Une communauté de 4 nœuds contient 5 arêtes internes (graphe non orienté). Quelle est sa densité ?

- ❌ **A.** 5/16 ≈ 0,31 (Faux : n² n'est pas le bon dénominateur.)
- ❌ **B.** 5/12 ≈ 0,42 (Faux : on a oublié le facteur 2 (ou divisé par n(n−1) au lieu de n(n−1)/2).)
- ✅ **C.** 10/12 ≈ 0,83 (Vrai (formule du cours).)
- ❌ **D.** 1 (Faux : il manque un lien pour avoir une clique.)

**Explication.** Densité = 2m / [n(n−1)] = 10 / 12 ≈ 0,83. C'est équivalent à m / (n(n−1)/2) = 5/6. Le groupe a 83 % des liens possibles.

**Sources :**
- « Exemple 4 nœuds et 5 arêtes : densité = 2×5 / (4×3) = 10/12 ≈ 0,83. » : *Graph Analytics — Chapitre 3 (PDF), p. 9*


#### GRAPH-C24 : réponse **A**

Groupe A : 3 nœuds, groupe B : 4 nœuds, 2 liens entre les deux groupes. Quelle est la densité inter-communautés ?

- ✅ **A.** 2/12 ≈ 0,167 (Vrai : 2 / (3×4).)
- ❌ **B.** 2/7 ≈ 0,29 (Faux : on ne divise pas par le nombre de nœuds.)
- ❌ **C.** 2/21 ≈ 0,095 (Faux : 21 = paires possibles entre les 7 nœuds, pas entre les deux groupes.)
- ❌ **D.** 4/12 ≈ 0,33 (Faux : chaque lien ne compte qu'une fois.)

**Explication.** Densité inter = m₁₂ / (n₁ × n₂) = 2 / (3×4) = 0,167. Une densité inter faible et une densité intra forte indiquent des groupes bien séparés.

**Sources :**
- « Densité inter = 2 / (3×4) = 0,167 » : *Graph Analytics — Chapitre 3 (PDF), p. 10*


#### GRAPH-C25 : réponse **A**

Quelle notion correspond à « un sous-graphe maximal dans lequel chaque nœud a au moins k voisins dans ce sous-graphe » ?

- ✅ **A.** k-core (Vrai.)
- ❌ **B.** k-clan (Faux : distance interne ≤ k.)
- ❌ **C.** k-clique (Faux : distance ≤ k dans le graphe.)
- ❌ **D.** Quasi-clique (Faux : densité au-dessus d'un seuil.)

**Explication.** k-core : degré interne ≥ k. k-clique : distance ≤ k dans le graphe. k-clan : distance ≤ k À L'INTÉRIEUR du sous-graphe. Quasi-clique : densité au-dessus d'un seuil.

**Sources :**
- « Un k-core est un sous-graphe maximal dans lequel chaque nœud a au moins k voisins dans ce sous-graphe. » : *Graph Analytics — Chapitre 3 (PDF), p. 15*


#### GRAPH-C26 : réponse **C**

Quelle est la différence entre un k-clique et un k-clan ?

- ❌ **A.** Un k-clan exige que chaque nœud ait au moins k voisins dans le groupe (Faux : c'est la définition du k-core.)
- ❌ **B.** Un k-clique a toujours une densité de 1, contrairement au k-clan (Faux : seulement pour k = 1.)
- ✅ **C.** Un k-clan exige des chemins courts À L'INTÉRIEUR du sous-graphe (Vrai : dans un k-clique, les chemins de longueur ≤ k peuvent passer par le reste du graphe.)
- ❌ **D.** Un k-clique se définit par la distance, un k-clan par la densité (Faux : les deux se définissent par la distance.)

**Explication.** k-clan = distance interne (dans le sous-graphe induit) ≤ k. Pour k = 1, un k-clique est une clique.

**Sources :**
- « k-clan Distance interne au sous-graphe ≤ k. » : *Graph Analytics — Chapitre 3 (PDF), p. 16*


#### GRAPH-C27 : réponse **A**

Que mesure la modularité Q d'une partition ?

- ✅ **A.** Si les liens sont plus concentrés dans les communautés qu'au hasard (Vrai : on compare les liens observés aux liens attendus dans un modèle aléatoire.)
- ❌ **B.** La part des nœuds qui appartiennent à une communauté non triviale (Faux.)
- ❌ **C.** Le rapport entre la taille de la plus grande et de la plus petite communauté (Faux.)
- ❌ **D.** La densité moyenne des communautés, pondérée par leur taille (Faux : la modularité compare à un modèle aléatoire, ce n'est pas une simple densité.)

**Explication.** Q = 1/(2m) Σ [Aᵢⱼ − kᵢkⱼ/(2m)] δ(cᵢ,cⱼ) : on compare les liens observés aux liens attendus dans un modèle aléatoire. Q élevé = partition bien structurée. Ce n'est pas une vérité absolue, Q dépend de la résolution.

**Sources :**
- « La modularité mesure si les liens sont davantage concentrés à l’intérieur des communautés que ce que l’on attendrait au hasard. » : *Graph Analytics — Chapitre 3 (PDF), p. 17*


#### GRAPH-C28 : réponse **C**

Quelles sont les deux phases que l'algorithme de Louvain répète ?

- ❌ **A.** Calcul des valeurs propres du laplacien, puis seuillage (Faux : c'est le clustering spectral.)
- ❌ **B.** Suppression des arêtes les plus intermédiaires, puis recalcul (Faux : c'est Girvan-Newman.)
- ✅ **C.** Optimisation locale de la modularité, puis agrégation (Vrai : les communautés sont contractées en super-nœuds.)
- ❌ **D.** Fusion des deux plus proches communautés, puis mise à jour (Faux : c'est un clustering hiérarchique agglomératif classique.)

**Explication.** Initialisation (chaque nœud forme sa propre communauté), puis on répète : déplacer les nœuds s'ils améliorent Q (optimisation locale), contracter les communautés en super-nœuds (agrégation). On s'arrête quand Q ne s'améliore plus.

**Sources :**
- « 5. Optimisation locale et agrégation du graphe. » : *Graph Analytics — Chapitre 3 (PDF), p. 33*


### Évolution temporelle


#### GRAPH-C29 : réponse **D**

C(t) = {A, B, C, D} et C(t+1) = {A, B, C, E}. Quelle est l'autocorrélation (indice de Jaccard) ?

- ❌ **A.** 3/4 = 0,75 (Faux : on divise par l'union, pas par la taille d'un ensemble.)
- ❌ **B.** 4/5 = 0,80 (Faux.)
- ❌ **C.** 1/5 = 0,20 (Faux.)
- ✅ **D.** 3/5 = 0,60 (Vrai.)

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


#### GRAPH-C31 : réponse **D**

Deux communautés distinctes à l'instant t n'en forment plus qu'une à t+1. Comment s'appelle cet événement ?

- ❌ **A.** Croissance (Faux : un groupe qui gagne des membres.)
- ❌ **B.** Division (Faux : c'est l'inverse.)
- ❌ **C.** Contraction (Faux : un groupe qui perd des membres.)
- ✅ **D.** Fusion (Vrai.)

**Explication.** Les six événements du cours sont : croissance, contraction, fusion, division, naissance et disparition.

**Sources :**
- « Fusion Deux communautés deviennent une. » : *Graph Analytics — Chapitre 3 (PDF), p. 24*


### Analyse spectrale


#### GRAPH-C32 : réponse **B**

Sur quoi s'appuie la distribution spectrale pondérée d'un graphe ?

- ❌ **A.** Sur la distribution des degrés pondérés de chaque nœud (Faux : les degrés ne suffisent pas, on passe par les valeurs propres.)
- ✅ **B.** Sur les valeurs propres du laplacien pondéré (Vrai : valeurs propres de Lw.)
- ❌ **C.** Sur la distribution des poids des plus courts chemins (Faux.)
- ❌ **D.** Sur les vecteurs de centralité de Katz (Faux.)

**Explication.** On pondère le laplacien (Lw) avec une matrice de poids W, puis on calcule ses valeurs propres.

**Sources :**
- « La distribution spectrale pondérée est donnée par les valeurs propres de Lw. » : *Graph Analytics — Chapitre 2 (PDF), p. 36*

