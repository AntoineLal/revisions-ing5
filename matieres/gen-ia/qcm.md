# Gen IA (IA générative) : QCM (74 questions)

> Les réponses, explications et citations sont dans [corrige.md](corrige.md). Version interactive : le site de quiz du dépôt (voir le README).


## DS initiaux 2026


### AE & VAE


**GENAI-DS01** (1 bonne réponse) : Un autoencodeur a un code plus grand que son entrée (5 000 valeurs pour une image de 4 096 pixels). Il atteint une erreur de reconstruction quasi nulle, même sur de nouvelles images. Pourquoi ce résultat n'est-il pas utile ?

- A. Une erreur nulle signifie qu'il a surappris, c.-à-d. mémorisé ses images d'entraînement.
- B. Son décodeur devient bien plus lent que son encodeur, ce qui fait perdre du temps.
- C. Des codes plus grands que l'entrée ne peuvent pas être stockés en mémoire à l'entraînement.
- D. Il peut simplement apprendre à copier son entrée : le code n'a aucune structure utile.


**GENAI-DS02** (1 bonne réponse) : Des étudiants ont pris 50 000 photos de plantes sur le campus, mais seulement 500 ont une étiquette (l'espèce). Comment un autoencodeur peut-il aider à construire un classifieur d'espèces ?

- A. L'entraîner sur toutes les photos, puis entraîner un classifieur sur les codes des 500 étiquetées.
- B. L'entraîner sur les 500 photos étiquetées seulement, car un autoencodeur a besoin d'étiquettes.
- C. L'entraîner sur toutes les photos, puis utiliser son erreur de reconstruction comme espèce.
- D. Utiliser son décodeur pour transformer chaque nom d'espèce en nouvelles photos d'entraînement.


**GENAI-DS03** (1 bonne réponse) : Pendant l'entraînement d'un VAE sur des photos de visages, l'erreur de reconstruction baisse tandis que le terme KL monte puis se stabilise. Qu'est-ce que cela montre ?

- A. Le modèle surapprend : un KL qui monte montre qu'il mémorise les images d'entraînement.
- B. Le poids du KL est trop faible : avec un bon poids, les deux termes baisseraient ensemble.
- C. Les codes portent plus d'information sur chaque image, donc ils s'éloignent de la loi a priori.
- D. L'entraînement est instable : les deux termes s'affrontent, comme D et G dans un GAN.


**GENAI-DS04** (1 bonne réponse) : Un VAE a été entraîné sur des photos de visages. L'équipe veut maintenant 1 000 nouveaux visages absents du jeu d'entraînement. Quelle est la bonne procédure ?

- A. Tirer z dans N(0, I) et le passer uniquement dans le décodeur ; l'encodeur ne sert pas.
- B. Encoder 1 000 photos d'entraînement et décoder leurs moyennes μ(x) sans les modifier.
- C. Tirer des images de bruit aléatoire et les passer dans l'encodeur, puis dans le décodeur.
- D. Tirer z dans N(0, I) et le passer dans l'encodeur, qui transforme les codes en images.


**GENAI-DS05** (1 bonne réponse) : Avec un VAE entraîné, un designer veut 8 images qui passent progressivement du visage A au visage B. Quelle est la bonne procédure ?

- A. Mélanger les pixels de A et B avec 8 poids différents, puis passer chaque mélange dans le VAE.
- B. Encoder A et B, prendre 8 points entre μ(A) et μ(B), puis décoder chaque point.
- C. Encoder A et B, puis décoder chaque code 4 fois, avec un nouveau tirage à chaque fois.
- D. Entraîner un nouveau VAE sur A et B seulement, puis décoder 8 codes de son espace latent.


**GENAI-DS06** (1 bonne réponse) : Une équipe utilise l'encodeur d'un VAE entraîné pour construire des features afin de retrouver des photos similaires. Encoder deux fois la même photo donne deux vecteurs z différents. Pourquoi, et que faut-il stocker ?

- A. L'encodeur apprend encore pendant son utilisation ; il faut geler ses poids avant d'encoder.
- B. Le terme KL déplace les codes à chaque passe ; il faut le retirer avant d'encoder les photos.
- C. Deux vecteurs différents révèlent un bug ; il faut réentraîner le VAE avec un KL plus faible.
- D. z est tiré autour de μ(x) à chaque passe ; il faut stocker μ(x), qui ne change pas.


**GENAI-DS07** (1 bonne réponse) : Un autoencodeur est entraîné sur 300 photos du campus. Son erreur de reconstruction vaut 0,01 sur ces photos mais 0,25 sur de nouvelles photos des mêmes lieux. Quelle est la cause la plus probable, et un bon remède ?

- A. Son code est trop petit ; un code plus grand ferait baisser l'erreur sur les nouvelles photos.
- B. Il a mémorisé ses 300 photos ; l'entraîner sur bien plus de photos ou avec un code plus petit.
- C. Les nouvelles photos sont plus dures à reconstruire ; cet écart est normal, rien à corriger.
- D. Son décodeur est trop faible ; lui ajouter des couches ferait baisser l'erreur sur les nouvelles.


**GENAI-DS08** (1 bonne réponse) : Un VAE entraîné crée de nouveaux visages à partir de codes aléatoires. Pour obtenir des images plus nettes, un étudiant tire les codes avec un écart-type de 0,3 au lieu de 1. Les visages sont nets mais très semblables, proches d'un visage moyen. Pourquoi ?

- A. Les codes proches du centre donnent des visages typiques ; un faible écart explore peu l'espace.
- B. Le réseau n'a appris que des codes d'écart 1, donc il ignore les codes proches de 0.
- C. Un écart plus faible donne moins de valeurs dans chaque code, donc moins d'information au réseau.
- D. Le terme KL agit de nouveau à la génération et attire tous les codes vers un seul point.


**GENAI-DS09** (1 bonne réponse) : Dans le code VAE d'un étudiant, le décodeur reçoit z = μ(x) pendant l'entraînement, sans échantillonnage, et le terme KL est conservé. Les reconstructions sont bonnes, mais les nouvelles images générées sont mauvaises. Quelle est la raison principale ?

- A. Sans échantillonnage, le terme KL ne peut pas être calculé, donc il n'a aucun effet.
- B. Sans échantillonnage, aucun gradient n'atteint l'encodeur, donc ses codes restent aléatoires.
- C. Les nouvelles images sont mauvaises dans tout VAE ; seules les reconstructions peuvent être bonnes.
- D. Le décodeur n'a appris que les points exacts μ(x), pas les régions qui les entourent.


**GENAI-DS10** (1 bonne réponse) : Une usine veut repérer les images de pièces inhabituelles. Il lui faut un score indiquant à quel point chaque image est probable sous les données normales, et une génération rapide d'images normales synthétiques pour ses tests. Quel modèle répond le mieux aux deux besoins ?

- A. Un classifieur entraîné sur des pièces normales : sa sortie note chaque image.
- B. Un modèle autorégressif sur les pixels : il est exact et échantillonne vite.
- C. Un VAE : sa perte note les images, et générer demande une passe de décodeur.
- D. Un autoencodeur simple : décoder des codes aléatoires donne de nouvelles images normales.


### GAN


**GENAI-DS11** (1 bonne réponse) : Pourquoi un GAN n'est-il pas entraîné en maximisant la vraisemblance des images d'entraînement, comme un modèle autorégressif ?

- A. Le générateur transforme seulement du bruit en images ; il ne donne aucune formule de p(x).
- B. La vraisemblance est calculée par D, mais bien trop lentement pour servir de perte d'entraînement.
- C. Les images sont continues, donc leur vraisemblance est infinie pour tout modèle.
- D. Le maximum de vraisemblance rendrait les échantillons trop variés pour un GAN.


**GENAI-DS12** (1 bonne réponse) : Après l'entraînement, un générateur de GAN donne exactement la même image quand il reçoit deux fois le même vecteur de bruit z. Pourtant, il peut produire des milliers d'images différentes. D'où vient cette variété ?

- A. De D, qui pousse G vers une image différente à chaque utilisation.
- B. Des photos d'entraînement : G en choisit une au hasard et la modifie un peu.
- C. Du taux d'apprentissage, qui continue de modifier les poids de G après l'entraînement.
- D. De z : G est une fonction fixe, et chaque nouvelle entrée z donne sa propre image.


**GENAI-DS13** (1 bonne réponse) : Un générateur de GAN ne reçoit jamais de vraie photo, ni en entrée ni comme cible. Pourtant, après un entraînement sur des visages, il produit des visages réalistes. Comment l'information sur les vrais visages parvient-elle à G ?

- A. Par D : G suit le gradient de la sortie de D, et D a appris sur de vrais visages.
- B. Par z : les vecteurs de bruit sont tirés selon les statistiques des vrais visages.
- C. Par sa perte, qui compare chaque faux visage à un vrai visage, pixel par pixel.
- D. Par les étiquettes : une fois D entraîné, les vrais visages deviennent les cibles de G.


**GENAI-DS14** (1 bonne réponse) : Dans le code GAN d'un étudiant, l'étape qui entraîne G met aussi à jour les poids de D, avec l'étiquette « réel » pour les images générées. L'étape qui entraîne D est inchangée. Bientôt, D ne sépare plus le réel du généré, et les images générées cessent de s'améliorer. Pourquoi ?

- A. Rien ne devrait changer : D est mis à jour aux deux étapes, il apprend juste deux fois plus vite.
- B. D est aussi entraîné à dire que les faux sont réels, donc il ne peut plus guider G.
- C. G ne reçoit plus de gradient, car les poids de D changent pendant l'étape de G.
- D. D voit trop d'images générées, donc il surapprend sur elles et oublie les vraies.


**GENAI-DS15** (1 bonne réponse) : Un GAN est entraîné sur des photos de 10 sortes de fruits, avec à peu près autant de photos de chaque sorte. Après l'entraînement, presque chaque z donne une pomme ou une banane nette et réaliste, et presque jamais l'un des 8 autres fruits. Que se passe-t-il ?

- A. Surapprentissage : G a mémorisé les photos de pommes et de bananes du jeu d'entraînement.
- B. Convergence normale : G ne dessine plus que les fruits qu'il dessine le mieux.
- C. Le bruit z est trop petit ; un z avec plus de valeurs donnerait les 10 fruits.
- D. Mode collapse : G ne couvre que quelques types d'images que D accepte comme réelles.


**GENAI-DS16** (1 bonne réponse) : Un GAN est entraîné sur 400 photos du campus. Ses échantillons semblent excellents. Un enseignant soupçonne que certains sont des quasi-copies de photos d'entraînement. Quelle vérification répond à cette question ?

- A. Vérifier que la perte de G est basse ; une perte basse montre que les échantillons sont nouveaux.
- B. Vérifier que D sort environ 0,5 sur les échantillons, ce qui prouve qu'ils sont nouveaux.
- C. Pour chaque échantillon, trouver la photo d'entraînement la plus proche, puis les comparer.
- D. Mesurer la netteté des échantillons ; des images copiées seraient moins nettes.


**GENAI-DS17** (1 bonne réponse) : Un étudiant remplace D par un classifieur figé, entraîné une fois pour séparer vraies et fausses photos, et entraîne seulement G contre lui. Bientôt, le classifieur répond « réel » pour 99 % des images générées, mais elles ressemblent à des motifs étranges. Pourquoi ?

- A. G exploite les failles de ce classifieur figé ; un D qui continue d'apprendre les repérerait.
- B. Le classifieur est trop petit ; un classifieur figé plus grand, entraîné sur plus de photos, suffirait.
- C. G a besoin de plus d'étapes : une fois le score à 100 %, les images deviennent réalistes.
- D. Un classifieur figé ne donne aucun gradient à G, donc G ne change qu'au hasard.


**GENAI-DS18** (1 bonne réponse) : Après 20 000 itérations, les pertes de D et de G montent et descendent sans tendance claire. Comment l'équipe doit-elle choisir le checkpoint à garder ?

- A. Garder le checkpoint où la perte de G est la plus basse jusqu'ici.
- B. Garder le checkpoint où les pertes de D et de G sont égales.
- C. Inspecter les échantillons et mesurer qualité et diversité, pas les pertes.
- D. Prendre le dernier, puisque l'entraînement d'un GAN s'améliore à chaque étape.


**GENAI-DS19** (1 bonne réponse) : Dans un GAN conditionné par une étiquette de classe y, le générateur reçoit y mais pas le discriminateur. Quel problème apparaît ?

- A. D ne peut pas atteindre 50 % d'exactitude, donc l'entraînement ne converge jamais.
- B. G peut dessiner une image réaliste de n'importe quelle classe, quel que soit y, et tromper D.
- C. G ne reçoit plus aucun gradient, car la perte de D ne dépend pas du tout de y.
- D. Les images deviennent floues, car D ne peut pas lire l'étiquette, qu'il prend pour du bruit.


**GENAI-DS20** (1 bonne réponse) : Une équipe veut modifier de vraies photos d'étudiants avec un GAN entraîné, par exemple la couleur des cheveux, en changeant le code z qui produit chaque photo. Quel problème se pose en premier ?

- A. D doit être réentraîné pour accepter les photos modifiées avant que G puisse les changer.
- B. G doit être réentraîné sur chaque photo, car il ne connaît que ses images d'entraînement.
- C. La photo doit d'abord être transformée en bruit aléatoire de la même taille que z.
- D. G n'a pas d'encodeur : le z d'une vraie photo est inconnu et doit d'abord être retrouvé.


### Diffusion & CLIP


**GENAI-DS21** (1 bonne réponse) : Un modèle texte-vers-image produit des photos réalistes de personnes, mais les mains ont souvent 4 ou 6 doigts. Quelle est la raison principale ?

- A. Les doigts sont retirés des images d'entraînement pour protéger la vie privée des personnes.
- B. Il apprend à quoi ressemblent les images en général, pas des règles comme « une main a cinq doigts ».
- C. L'échelle de guidage est trop élevée, et un guidage trop fort ajoute des doigts aux mains.
- D. Le décodeur de l'autoencodeur ne sait dessiner qu'une seule main dans chaque image générée.


**GENAI-DS22** (1 bonne réponse) : Avec le prompt « une photo d'un médecin », un modèle texte-vers-image montre un homme d'âge mûr dans environ 9 images sur 10. Quelle est la raison principale ?

- A. Ses images d'entraînement montrent ce type de médecin bien plus souvent que les autres.
- B. Le prompt est trop court, donc le modèle choisit le premier genre de son vocabulaire.
- C. Le guidage est désactivé, donc le modèle ignore le mot « médecin » du prompt.
- D. Le modèle consulte en ligne des statistiques réelles sur les médecins avant chaque image.


**GENAI-DS23** (1 bonne réponse) : Le classifier-free guidance utilise ε̂ = ε∅ + w(εc − ε∅). Pour une valeur à un pas donné, ε∅ = 0,2 et εc = 0,5. Que vaut ε̂ avec w = 3, et que montre ce résultat ?

- A. 0,5 : tout w supérieur à 1 sélectionne simplement εc.
- B. 0,35 : on prend la moyenne de εc et de ε∅.
- C. 1,1 : on dépasse εc, en s'éloignant de ε∅.
- D. 1,5 : on multiplie εc par w et on oublie ε∅.


**GENAI-DS24** (1 bonne réponse) : CLIP est entraîné avec une perte contrastive : chaque image doit retrouver sa propre légende parmi toutes les légendes du batch. Pourquoi les grands batchs (des milliers de paires) aident-ils ?

- A. Chaque légende est vue plusieurs fois dans une étape, ce qui accélère l'apprentissage.
- B. Chaque image affronte beaucoup de mauvaises légendes, donc la tâche apprend davantage.
- C. Les deux encodeurs ne partagent leurs poids que si le batch est assez grand.
- D. Les grands batchs permettent à CLIP d'utiliser 1 000 classes au lieu de légendes.


**GENAI-DS25** (1 bonne réponse) : Une photothèque de 50 000 images doit être interrogée par des requêtes texte comme « des étudiants dans un bus rouge ». Quelle conception est efficace ?

- A. Générer une image à partir de la requête, puis comparer ses pixels à chaque photo.
- B. Écrire une légende pour chaque photo au moment de la requête, puis chercher avec BM25.
- C. Encoder toutes les photos une fois avec CLIP ; encoder chaque requête et prendre les plus proches.
- D. Entraîner un classifieur avec une classe pour chaque requête que les utilisateurs pourraient taper.


**GENAI-DS26** (1 bonne réponse) : Pour gagner du temps, un étudiant entraîne un DDPM (T = 1 000) seulement sur les niveaux de bruit t entre 1 et 100. La génération part de bruit pur à t = 1 000. Les images n'ont aucune forme claire. Quelle est la raison principale ?

- A. Le réseau n'a pas appris les niveaux de bruit élevés, là où la génération commence.
- B. Le planning de bruit doit être refait avec T = 100 niveaux pour correspondre à l'entraînement.
- C. La formule fermée de xₜ ne vaut que pour les niveaux de bruit vus à l'entraînement.
- D. Trop peu de niveaux ont été utilisés, donc le réseau les a mémorisés et a perdu toute variété.


**GENAI-DS27** (1 bonne réponse) : Avec DDIM (η = 0), un étudiant garde le prompt et le bruit de départ, et génère une image en 20 pas, puis en 100 pas. Les deux images ont la même composition ; seuls de petits détails diffèrent. Pourquoi ?

- A. L'exécution à 100 pas part de l'image à 20 pas, donc elle garde la même composition.
- B. DDIM n'ajoute aucun bruit en route : le bruit de départ fixe la composition, plus de pas l'affinent.
- C. Avec DDIM, le prompt seul fixe la composition, donc le bruit de départ n'a presque aucun effet.
- D. Les deux exécutions ajoutent le même bruit aléatoire à chaque pas, car elles ont la même graine.


**GENAI-DS28** (1 bonne réponse) : Une équipe produit des photos 1024 × 1024 avec un modèle de diffusion qui travaille directement sur les pixels. La génération est lente et demande beaucoup de mémoire GPU. Avec la diffusion latente, elle obtient des images de même qualité bien plus vite. D'où vient l'essentiel du gain ?

- A. Le décodeur retire le bruit restant, donc un seul pas de débruitage suffit.
- B. Le bruit est ajouté au vecteur de texte, bien plus petit que l'image.
- C. Le prompt n'est encodé qu'une fois, donc le classifier-free guidance devient inutile.
- D. Tous les pas de débruitage tournent sur un petit latent ; le décodeur ne tourne qu'une fois.


**GENAI-DS29** (1 bonne réponse) : Une équipe entraîne un modèle de diffusion latente. Plus tard, elle réentraîne l'autoencodeur sur de nouvelles images pour améliorer les reconstructions, et garde l'ancien modèle de diffusion. Les images générées ressemblent maintenant à du bruit ou à des taches de couleur. Pourquoi ?

- A. Le nouvel autoencodeur compresse moins, donc ses latents sont trop grands pour le débruiteur.
- B. Réentraîner l'autoencodeur supprime le conditionnement par le texte du pipeline.
- C. La diffusion a appris l'ancien espace latent, et le nouveau décodeur lit les latents autrement.
- D. Le planning de bruit doit être réappris chaque fois que les images d'entraînement changent.


**GENAI-DS30** (1 bonne réponse) : Un modèle texte-vers-image a été entraîné sur 2 millions d'images avec des légendes courtes et vagues (« une photo », « jolie vue »). Il suit mal les prompts longs et détaillés. Quel est le remède le plus efficace ?

- A. Augmenter l'échelle de guidage pour que le modèle suive plus fortement les prompts longs.
- B. Utiliser plus de pas de débruitage, pour que le modèle ait le temps d'ajouter les détails.
- C. Encoder les prompts longs en plusieurs morceaux et faire la moyenne de leurs vecteurs.
- D. Réécrire les légendes d'entraînement en descriptions détaillées, puis réentraîner.


### LLM


**GENAI-DS31** (1 bonne réponse) : Dans un Transformer, que fait la self-attention ?

- A. Elle construit le vecteur de chaque token comme un mélange pondéré des autres tokens.
- B. Elle découpe le texte en petits morceaux appelés tokens avant que le modèle le lise.
- C. Elle lit les tokens un par un, de gauche à droite, en gardant une mémoire du passé.
- D. Elle supprime les mots qui ne sont pas utiles pour la réponse.


**GENAI-DS32** (1 bonne réponse) : Pourquoi un Transformer ajoute-t-il une information de position aux vecteurs des tokens ?

- A. Pour compter combien de tokens contient le texte.
- B. Pour donner plus de poids aux premiers mots du texte.
- C. Pour que l'attention voie l'ordre des mots.
- D. Pour accélérer l'entraînement sur de grands batchs de texte.


**GENAI-DS33** (1 bonne réponse) : Dans un modèle GPT, que fait le masque causal ?

- A. Il permet à chaque token de ne voir que les tokens qui le précèdent.
- B. Il cache des mots au hasard dans le texte, que le modèle doit ensuite deviner.
- C. Il retire les tokens rares du vocabulaire du modèle.
- D. Il cache le prompt au modèle pendant qu'il écrit la réponse.


**GENAI-DS34** (1 bonne réponse) : Que sont les paramètres d'un modèle de langage ?

- A. Les réglages que l'utilisateur choisit pour chaque réponse.
- B. Les mots du vocabulaire utilisé par le tokenizer.
- C. Les textes d'entraînement, stockés dans le modèle.
- D. Les poids du réseau, appris pendant l'entraînement.


**GENAI-DS35** (1 bonne réponse) : Le modèle X a 70 milliards de paramètres et le modèle Y en a 7 milliards. Que peut-on dire ?

- A. X donnera forcément de meilleures réponses que Y sur toutes les tâches, car il en sait plus.
- B. X demande plus de mémoire et de calcul, mais il n'est pas forcément meilleur que Y.
- C. X peut lire des textes plus longs que Y, car chacun de ses paramètres contient un token.
- D. X demande moins de mémoire que Y, car ses paramètres sont des nombres plus petits.


**GENAI-DS36** (1 bonne réponse) : Que se passe-t-il quand on donne quelques exemples dans le prompt (few-shot prompting) ?

- A. Le modèle est réentraîné sur les exemples avant de répondre.
- B. Le modèle garde les exemples pour tous ses futurs utilisateurs.
- C. Le modèle suit les exemples ; ses poids ne changent pas.
- D. Le modèle ignore les exemples et ne lit que la question.


**GENAI-DS37** (1 bonne réponse) : Pourquoi le chain-of-thought (écrire les étapes avant la réponse) aide-t-il souvent sur les problèmes de maths ?

- A. Le modèle modifie un peu ses poids après chaque étape.
- B. Chaque étape écrite devient du contexte pour les suivantes.
- C. Le modèle retrouve plus facilement la réponse dans ses données d'entraînement.
- D. Le modèle bascule sur une calculatrice quand il voit des nombres.


**GENAI-DS38** (1 bonne réponse) : Un modèle écrit des étapes claires et logiques avant sa réponse finale. La réponse est-elle alors forcément correcte ?

- A. Oui : un modèle qui écrit ses étapes ne fait pas d'erreurs.
- B. Oui, si les étapes sont rédigées dans un anglais clair et correct.
- C. Non : le chain-of-thought ne marche que pour des questions sur du texte.
- D. Non : une étape peut contenir une erreur, il faut donc vérifier la réponse.


**GENAI-DS39** (1 bonne réponse) : Qu'apporte Tree of Thoughts par rapport au chain-of-thought ?

- A. Il écrit une seule chaîne d'étapes, plus longue, avant la réponse.
- B. Il essaie plusieurs chemins, les évalue et peut revenir en arrière.
- C. Il entraîne un petit modèle neuf pour chaque branche de l'arbre.
- D. Il utilise un modèle avec plus de paramètres pour les problèmes difficiles.


**GENAI-DS40** (1 bonne réponse) : Qu'est-ce que la fenêtre de contexte d'un modèle de langage ?

- A. Le nombre de paramètres qu'il garde en mémoire pendant qu'il répond.
- B. La période couverte par les textes utilisés pour entraîner le modèle.
- C. Le plus grand nombre de tokens qu'il peut prendre en compte à la fois.
- D. Le nombre de réponses qu'il peut donner dans une conversation.


## Cours


### Modèles génératifs : bases


**GENAI-C01** (1 bonne réponse) : Qu'optimise réellement un modèle génératif selon le cours ?

- A. La vérité factuelle de ses sorties
- B. La plausibilité de ses sorties
- C. La diversité de ses sorties, avant leur qualité
- D. La cohérence logique de son raisonnement


**GENAI-C02** (1 bonne réponse) : Pourquoi un modèle autorégressif évite-t-il la constante de normalisation intraitable ?

- A. Parce qu'il remplace la vraisemblance par un jeu adversarial avec un discriminateur
- B. Parce qu'il maximise une borne inférieure (ELBO) au lieu de calculer p(x) exactement
- C. Parce que chaque facteur est une loi sur un seul élément, normalisée par construction
- D. Parce qu'il apprend à prédire le bruit ajouté, sans jamais modéliser p(x) directement


### AE & VAE


**GENAI-C03** (1 bonne réponse) : Quelle fonction de perte d'un autoencodeur produit des reconstructions floues ?

- A. La perte adversariale fournie par un discriminateur
- B. La cross-entropy entre classes prédites et classes réelles
- C. Le terme KL entre q(z|x) et N(0, I), utilisé seul
- D. La distance L2 entre l'image et sa reconstruction


**GENAI-C04** (1 bonne réponse) : Dans l'astuce de reparamétrisation d'un VAE, comment écrit-on z ?

- A. z = μ(x) ⊙ ε + σ(x), avec ε ~ N(0, I)
- B. z = μ(x) + σ(x) ⊙ ε, avec ε ~ N(0, I)
- C. z = μ(x) + ε, avec ε tiré directement dans N(0, σ(x)²)
- D. z = (x − μ(x)) / σ(x), comme une normalisation


### GAN


**GENAI-C05** (1 bonne réponse) : Quel est l'objectif du discriminateur dans le jeu minimax d'un GAN ?

- A. D(x) proche de 0 pour les vraies images et D(G(z)) proche de 1 pour les fausses
- B. D(G(z)) proche de 1, pour que le générateur reçoive un gradient utile
- C. D(x) proche de 1 pour les vraies images et D(G(z)) proche de 0 pour les fausses
- D. D(x) et D(G(z)) proches de 0,5, pour atteindre l'équilibre de Nash


### Diffusion & CLIP


**GENAI-C06** (1 bonne réponse) : Pourquoi peut-on construire xₜ directement à partir de x₀ pendant l'entraînement d'un modèle de diffusion ?

- A. Parce que le réseau a appris le processus direct et peut donc sauter des étapes
- B. Parce que le planning βₜ est constant, ce qui rend toutes les étapes identiques
- C. Parce qu'on stocke toute la chaîne x₁…x_T de chaque image avant l'entraînement
- D. Parce que plusieurs petits bruits gaussiens s'additionnent en un seul bruit gaussien


**GENAI-C07** (1 bonne réponse) : Que prédit le réseau d'un DDPM, et avec quelle perte ?

- A. Le bruit ε ajouté à x₀, avec une erreur quadratique (MSE)
- B. L'image propre x₀, avec une perte adversariale comme un GAN
- C. Le pas de temps t, avec une cross-entropy sur les T pas
- D. La moyenne et la variance de xₜ, avec une divergence KL


**GENAI-C08** (1 bonne réponse) : Qu'apparaît en premier pendant l'échantillonnage d'un modèle de diffusion ?

- A. Les détails fins (textures, contours)
- B. Les couleurs exactes de chaque pixel
- C. La structure globale de l'image
- D. Les zones citées dans le prompt, une à une


**GENAI-C09** (1 bonne réponse) : Comment une image 512×512×3 est-elle réduite dans la diffusion latente du cours ?

- A. En un latent 64×64×3, soit 64× moins de valeurs
- B. En un latent 128×128×4, soit 12× moins de valeurs
- C. En un latent 32×32×8, soit 96× moins de valeurs
- D. En un latent 64×64×4, soit 48× moins de valeurs


**GENAI-C10** (1 bonne réponse) : Comment un seul réseau fournit-il à la fois les prédictions conditionnelle et non conditionnelle nécessaires au classifier-free guidance ?

- A. On entraîne deux réseaux séparés, l'un avec le prompt et l'autre sans
- B. Un classifieur externe sur images bruitées fournit le gradient du prompt
- C. À l'entraînement, on retire le prompt pour une petite fraction des exemples
- D. À l'inférence, on double le nombre de pas pour obtenir les deux prédictions


### LLM


**GENAI-C11** (1 bonne réponse) : Dans GPT-2 small (V = 50 257, d = 768), quelle part des 124 M paramètres représente la table d'embedding ?

- A. Environ 10 %
- B. Environ 31 %
- C. Environ 50 %
- D. Environ 75 %


**GENAI-C12** (1 bonne réponse) : Lors du pré-entraînement MLM de BERT, que deviennent les 15 % de tokens sélectionnés ?

- A. 80 % → [MASK], 10 % → token aléatoire, 10 % inchangés
- B. 90 % → [MASK], 10 % → supprimés de la séquence
- C. 80 % → [MASK], 10 % → inchangés, 10 % → supprimés
- D. 70 % → [MASK], 15 % → token aléatoire, 15 % inchangés


**GENAI-C13** (1 bonne réponse) : Que fait la self-consistency ?

- A. Elle fait relire sa réponse au modèle, qui la corrige jusqu'à ce qu'elle soit stable
- B. Elle génère plusieurs solutions par échantillonnage et garde la réponse la plus fréquente
- C. Elle explore un arbre de pensées partielles et revient en arrière quand une branche échoue
- D. Elle réentraîne le modèle sur ses raisonnements jugés cohérents par un vérificateur


**GENAI-C14** (1 bonne réponse) : Sur le Game of 24 (GPT-4), quels taux de réussite le cours donne-t-il pour CoT puis ToT (b = 5) ?

- A. 45 % puis 74 %
- B. 4 % puis 45 %
- C. 4 % puis 74 %
- D. 74 % puis 90 %


### RAG


**GENAI-C15** (1 bonne réponse) : Laquelle n'est PAS une des quatre limites d'un LLM seul citées en lecture 5 ?

- A. Des connaissances figées à une date de coupure
- B. Une incapacité à produire un texte fluide
- C. Aucun accès aux documents privés de l'organisation
- D. Des réponses impossibles à vérifier faute de sources


**GENAI-C16** (1 bonne réponse) : Quelle règle pratique de découpage (chunking) le cours donne-t-il ?

- A. 50 à 100 tokens par chunk, sans chevauchement, pour plus de précision
- B. 1 000 à 2 000 tokens par chunk, avec 50 % de chevauchement
- C. Un document entier par chunk, pour ne jamais couper une idée
- D. 200 à 500 tokens par chunk, avec 10 à 20 % de chevauchement


**GENAI-C17** (1 bonne réponse) : Dans un bi-encodeur pour la recherche dense, comment sont encodés la question et les passages ?

- A. Ensemble, dans une seule passe BERT par paire (question, passage)
- B. Séparément, par le même modèle ; les passages une fois, à l'avance
- C. Séparément, par le même modèle ; les passages réencodés à chaque requête
- D. Par BM25 pour la question et par un encodeur dense pour les passages


**GENAI-C18** (1 bonne réponse) : Avec BM25, pourquoi le mot rare « pass^3 » cité une fois bat-il le mot « project » cité 20 fois ?

- A. BM25 divise le score de chaque mot par son nombre d'occurrences dans le passage
- B. BM25 compare des embeddings, et « pass^3 » est plus proche du sens de la question
- C. « project » est un mot vide (stopword), retiré avant le calcul du score
- D. Les mots rares pèsent plus, et le gain dû aux répétitions sature


**GENAI-C19** (1 bonne réponse) : Pourquoi combiner recherche dense et BM25 (recherche hybride avec RRF) ?

- A. Parce que BM25 est toujours plus précis, la recherche dense ne servant que de secours
- B. Parce que la fusion RRF permet de se passer de l'étape de reranking
- C. Parce qu'elles échouent sur des questions différentes (sens vs termes exacts)
- D. Parce que la recherche dense ne gère pas les questions qui ne sont pas en anglais


**GENAI-C20** (1 bonne réponse) : Pourquoi le cross-encodeur ne reranke-t-il que les ~50 meilleurs candidats ?

- A. Parce qu'il faut une passe BERT complète par paire (question, passage)
- B. Parce qu'il ne lit que les 50 premiers tokens de chaque passage candidat
- C. Parce que sa précision s'effondre au-delà des 50 premiers candidats classés
- D. Parce que son index de vecteurs pré-calculés ne peut contenir que 50 passages


**GENAI-C21** (1 bonne réponse) : Pourquoi le prompt RAG précise-t-il que « les documents sont des données » ?

- A. Pour éviter que le modèle ne recopie les passages mot pour mot dans sa réponse
- B. C'est une première défense contre les instructions injectées dans les passages
- C. Pour que le modèle juge les passages moins fiables que ses propres connaissances
- D. Pour indiquer au modèle que les passages sont structurés et peuvent être parsés


**GENAI-C22** (1 bonne réponse) : Que fait HyDE ?

- A. Il génère une réponse imaginée et la montre à l'étudiant pendant le retrieval
- B. Il découpe la question en sous-questions et cherche des passages pour chacune
- C. Il réécrit la question en mots-clés rares pour améliorer le score BM25
- D. Il génère une réponse imaginée et s'en sert uniquement pour chercher


**GENAI-C23** (1 bonne réponse) : Une question « Combien de groupes ont choisi le parcours image ? » obtient un mauvais nombre. Quel remède propose le cours ?

- A. Augmenter top-k à 100 pour que tous les groupes soient dans le contexte
- B. Utiliser HyDE pour générer une réponse type contenant le bon nombre
- C. Passer par du Text-to-SQL : compter, c'est le travail de la base
- D. Ajouter un reranker pour remonter les passages sur le parcours image


**GENAI-C24** (1 bonne réponse) : Quelle métrique faut-il vérifier EN PREMIER sur un système RAG ?

- A. Le Recall@k : un passage absent du top k n'atteint jamais le LLM
- B. La faithfulness : la part des affirmations soutenues par les passages
- C. Le MRR : l'inverse du rang du premier passage pertinent, en moyenne
- D. La pertinence de la réponse, notée par un juge LLM bien calibré


**GENAI-C25** (1 bonne réponse) : Une réponse contient 3 affirmations, dont 2 sont soutenues par les passages. Quelle est sa faithfulness ?

- A. 1/3 ≈ 0,33
- B. 2/3 ≈ 0,67
- C. 1, car la réponse cite ses passages
- D. 0, car une affirmation n'est pas soutenue


**GENAI-C26** (1 bonne réponse) : Pourquoi une règle écrite dans le prompt (« ne montre pas les corrigés aux étudiants ») ne protège-t-elle rien ?

- A. Parce que le LLM ignore toujours le prompt système au profit des documents
- B. Parce que les embeddings sont chiffrés et le LLM ne voit pas les droits
- C. Parce qu'il faudrait réentraîner le LLM pour qu'il oublie les corrigés
- D. Parce qu'une fois récupéré, le document est déjà dans le prompt


### Agents


**GENAI-C27** (1 bonne réponse) : Quels sont les quatre composants d'un agent selon Weng (2023) ?

- A. Perception, raisonnement, mémoire, apprentissage
- B. Planification, mémoire, outils, réflexion
- C. Planification, mémoire, outils, action
- D. Prompt, contexte, outils, observation


**GENAI-C28** (1 bonne réponse) : Quand faut-il préférer un agent à un workflow ?

- A. Quand le chemin dépend de ce que l'on découvre en cours de route
- B. Quand la tâche a des étapes fixes, connues d'avance et faciles à tester
- C. Quand on veut un système plus prévisible et moins cher à exploiter
- D. Dès que la tâche demande d'appeler au moins un outil externe


**GENAI-C29** (1 bonne réponse) : Un agent réussit une tâche avec une probabilité p = 0,8 par essai. Que vaut pass^8 (réussir les 8 essais) ?

- A. ≈ 0,99999
- B. 0,64
- C. ≈ 0,17
- D. ≈ 0,41


**GENAI-C30** (1 bonne réponse) : Dans un appel d'outil, que lit réellement le modèle pour choisir l'outil ?

- A. Le nom, la description et les paramètres : la description est un prompt
- B. Le code source de la fonction, qu'il analyse avant de l'appeler
- C. Uniquement le nom de l'outil, d'où l'importance de bien le nommer
- D. Les résultats de ses appels précédents à cet outil, gardés en mémoire


**GENAI-C31** (1 bonne réponse) : Quelle est la différence entre MCP et A2A ?

- A. MCP relie une appli d'IA à des outils et données ; A2A, un agent à un autre agent
- B. MCP relie deux agents entre eux ; A2A relie un agent à des outils et des données
- C. MCP et A2A relient tous deux des agents ; A2A ajoute le chiffrement des échanges
- D. MCP standardise la mémoire des agents ; A2A standardise leurs appels d'outils


**GENAI-C32** (1 bonne réponse) : D'après Cemri et al. (2025), d'où vient la plus grande part des échecs des systèmes multi-agents ?

- A. Du désalignement entre agents (≈ 32 %)
- B. Des limites du modèle de base (≈ 50 %)
- C. De la vérification et de l'arrêt (≈ 24 %)
- D. De la conception du système (≈ 44 %)


**GENAI-C33** (1 bonne réponse) : Quelle forme d'auto-correction apporte réellement de l'information nouvelle à l'agent ?

- A. Un test qui échoue ou une opération rejetée (retour externe)
- B. Une relecture de sa propre réponse, demandée par un second prompt
- C. Plusieurs relectures successives, jusqu'à ce que la réponse ne change plus
- D. Un nouvel essai à température plus élevée, pour sortir de l'erreur


**GENAI-C34** (1 bonne réponse) : Avec 5 agents, combien de liens de communication en topologie entièrement connectée, contre une topologie avec superviseur ?

- A. 10 contre 4
- B. 20 contre 5
- C. 10 contre 5
- D. 25 contre 4

