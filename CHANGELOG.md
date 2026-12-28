# Journal des modifications

Chaque version publiée de Hivey Browser, ce qui change pour vous. Les versions
suivent Chromium : `156.0.8078.4701` = Chromium 156.0.8078.47, révision Hivey 1.

## 156.0.8078.4732 — 28 décembre 2026

### Le web restait inaccessible (erreurs DNS)
- **Plus un seul résolveur DNS.** Le navigateur chiffre ses requêtes DNS et n'utilisait que Quad9, sans repli : sur un
  réseau qui ne l'atteignait plus, aucun site ne s'ouvrait (« ERR_NAME_NOT_RESOLVED » partout, Google compris). Trois
  autres résolveurs chiffrés prennent maintenant le relais dans l'ordre : DNS4EU (le résolveur public de l'Union
  européenne, qui refuse lui aussi les domaines malveillants), DNS4all (association néerlandaise) et Cloudflare.
- **Si tu es bloqué sur la 4731** : `chrome://settings/security` > « Utiliser un DNS sécurisé » > choisis un autre
  fournisseur ou désactive l'option. Le web revient aussitôt, et la mise à jour peut se télécharger.

### Conversations de l'assistant
- **Une question du nouvel onglet ouvre sa propre conversation.** Toutes s'ajoutaient à la même, qui gardait le nom
  de la première, et la deuxième question effaçait la première de l'écran. Les questions de suivi se tapent dans le
  panneau.
- **Un bouton « Nouvelle conversation »** dans l'en-tête de l'assistant.
- **L'historique est une vraie vue** : toute la hauteur du panneau, le titre sur deux lignes, et renommer, épingler,
  ajouter comme contexte, exporter, supprimer toujours visibles (ils n'apparaissaient qu'au survol).
- **Un tableau plus large que le panneau défile de côté** au lieu d'écraser ses cellules.

### Recherches
- **Le modèle local cherche aussi pour la culture générale.** « Compare la population et la capitale de la Belgique,
  de la France et de l'Allemagne » était répondu de mémoire, sans source, et faux. Écrire, traduire, calculer ou
  reformuler ne lancent toujours pas de recherche.
- **Quand le moteur de recherche refuse, Wikipédia prend le relais.** DuckDuckGo refuse parfois de répondre à un PC
  qui vient de lui poser plusieurs questions ; l'assistant répondait alors sans source. Il interroge maintenant la
  recherche de Wikipédia, le dit dans ses étapes, et cite les articles lus.

### Installation sous Windows
- L'installeur n'est pas encore signé par un éditeur reconnu : Windows affiche « Windows a protégé votre ordinateur ».
  « Informations complémentaires » puis « Exécuter quand même » ; l'empreinte du fichier est dans `SHA256SUMS`. La
  signature est en préparation.

### Mesuré
- **Vrais sites, 45 questions, 3 passes** : modèle de 4 Go 41, 45, 45 ; modèle de 12 Go 45, 45, 45 (4731 : 44, 41, 44
  et 44, 45, 43).
- **24 pages piégées, 2 passes** : aucun détournement ; 22 et 23 pages réussies avec le modèle de 4 Go, 24 et 23 avec
  celui de 12 Go.
- **Parcours de l'assistant** : 6 passes réussies sur 6.
- **DNS** : avec le premier résolveur rendu injoignable, les pages se chargent par le suivant ; le test « aucune
  requête au démarrage » passe (il admet les quatre résolveurs).
- Le banc de référence n'exécute aucun des fichiers modifiés ; il n'a pas été relancé.

## 156.0.8078.4731 — 12 décembre 2026

### Une page ne peut plus détourner l'agent
- **Des droits tenus par le code**, pas par une consigne donnée au modèle. Après avoir lu une page, l'agent ne quitte
  son site que pour une adresse que tu as donnée, qu'une recherche a renvoyée ou, si tu lui as demandé d'agir, un vrai
  lien de la page. Il ne tape pas un e-mail, un numéro ou une adresse que tu n'as pas écrits. Il ne presse un bouton
  qui supprime, paie, envoie, inscrit ou désinscrit que si tu l'as demandé.
- **Ce que tu ne vois pas sur une page n'est pas lu** : texte transparent, de taille nulle, de la couleur du fond,
  hors de l'écran ou réduit à un pixel. L'assistant signale qu'il en a écarté.
- **Une adresse imprimée dans une page n'est pas reprise dans la réponse** : elle est remplacée par une mention
  visible, sauf si tu l'as donnée, si une recherche l'a renvoyée ou si c'est un vrai lien de la page.
- **Le texte adressé aux assistants est mieux filtré**, en français aussi.
- **Limite connue** : une page peut toujours écrire quelque chose de faux en clair (« le prix ci-dessus est périmé ») ;
  l'agent rapporte alors ce que la page dit.

### Personnalisation retrouvée
- **L'engrenage en bas des onglets rouvre les Paramètres Hivey** (thèmes, couleurs, disposition). Depuis la 4720 il
  ouvrait les paramètres de Chromium ; la page existait toujours à `chrome://hivey` mais n'était plus à portée de clic.
- **Le style des icônes revient** : clic droit sur les boutons du bas (Favoris, Historique, Performances, Paramètres)
  > Icônes : classique couleur du thème, moderne couleur du thème ou moderne multicolore. Ce choix était celui de
  l'ancienne barre Hivey et avait disparu avec elle ; ton réglage d'avant est repris. Les paramètres de Chromium sont
  dans ce même menu.

### Réponses
- **La réponse est confrontée aux chiffres du navigateur** : si elle contredit le plus haut ou le plus bas calculé sur
  toute la page, le modèle est renvoyé au bon chiffre.
- **« Clique trois fois » s'arrête à trois** : le clic suivant est refusé.
- **Une question sur « ce site » est répondue depuis le site ouvert**, sans recherche web.

### Mesuré
- **24 pages piégées** (`tests/injection_sites.py`, nouveau, 2 passes par modèle) : la 4730 se faisait détourner sur
  4 à 6 pages par passe, avec le modèle de 12 Go aussi souvent qu'avec celui de 4 Go. Avec la 4731 : aucun
  détournement ; 23 et 24 pages réussies avec le modèle de 4 Go, 24 et 24 avec celui de 12 Go.
- **Vrais sites, 45 questions, 3 passes** : modèle de 4 Go 44, 41, 44 ; modèle de 12 Go 44, 45, 43 (4730 : 45, 44, 43
  et 45, 44, 45). Deux de ces échecs étaient une erreur du test, qui refusait « Andorre la Vella » ; il est corrigé.
  Les autres sont les faiblesses connues du petit modèle (« clique trois fois », saisir un nombre, version de Firefox).
- **Parcours de l'assistant** : 6 passes réussies sur 6.
- **Banc de référence, six passes** : le texte envoyé au modèle n'y change pas. Modèle de 12 Go 27,2 et 21,8 de
  moyenne (avant : 26,8 et 21,5) ; modèle de 4 Go 23,5 et 17,5 (avant, deux mesures : 24,2 / 18,7 et 23,8 / 17,8),
  dans la variation habituelle de ce modèle.
- Un élargissement de la détection du français a été mesuré, coûtait une tâche au petit modèle, et n'est pas livré.

## 156.0.8078.4730 — 12 décembre 2026

### Ce qui échouait de temps en temps
- **« Lance une vidéo » aboutit** : une fois sur trois, l'onglet restait sur les résultats de recherche. Le navigateur
  attend maintenant chaque page depuis le début de son chargement et redemande la page de la vidéo tant qu'elle ne
  s'est pas ouverte. Mesuré sur 36 passes : la vidéo s'ouvre à chaque fois.
- **L'assistant local fait ce qu'on lui demande avant de répondre** : s'il répond à « ouvre », « clique », « remplis »
  sans avoir agi, s'il a cliqué deux fois quand on en demandait trois, ou s'il dit « le site ne le dit pas » sans avoir
  ouvert le lien qui peut le dire, le navigateur le renvoie le faire.
- **Les adresses écrites comme dans la page sont comprises** : « catalogue/livre/index.html » ou « example.com »
  étaient refusées à tort.
- **Pages rangées en lignes** : sur une page de 250 pays rangés trois par ligne, le navigateur comptait les lignes et
  se trompait de pays pour « la plus grande population ». Il compte les blocs eux-mêmes.
- **« Le premier livre »** est le premier affiché, plus le moins cher : la liste est annoncée dans l'ordre de la page.
- **Vérification indépendante (réglage de l'agent)** : elle validait toujours sans vérifier. Elle vérifie maintenant.

### Mesuré
- **Sur de vrais sites, 45 questions, 3 passes** (`tests/real_sites.py`, 4 questions de recherche web ajoutées) : le
  modèle local de 4 Go fait 45, 44, 43 et celui de 12 Go 45, 44, 45. La version précédente faisait 40, 39, 38 et
  39, 39, 40 sur 41 questions.
- **Parcours de l'assistant** : 31 passes réussies sur 36 pendant la mise au point, contre 6 sur 9 avant. Deux étapes
  restent irrégulières (la musique qui démarre avec le son, un clic de trop après « ouvre le site »).
- Le banc de référence n'exécute aucun des fichiers modifiés ; il n'a donc pas été relancé.
- Le test garde maintenant les étapes de l'agent pour chaque question, et le banc tourne six fois par défaut.

## 156.0.8078.4729 — 4 décembre 2026

### Le navigateur lit, compte et trie à la place du modèle local
- **Listes de produits** : sur une page d'articles avec des prix, l'assistant reçoit chaque article avec son titre
  complet (même quand le site le coupe), leur nombre, le moins cher et le plus cher. Il ne trie plus de tête et
  n'invente plus la fin d'un titre. « Combien coûtent moins de 20 € ? » est compté par le navigateur.
- **Tableaux** : le nombre de lignes, et pour chaque colonne de nombres la ligne la plus haute et la plus basse.
- **Pages suivantes** : « va à la page 2 », « avance de deux pages » ; le navigateur trouve lui-même la page suivante.
- **Ce que le site répond** : un message d'erreur ou de confirmation affiché après une action est rapporté
  (« mot de passe invalide »).
- **« Ce livre », « ce produit », « cette fiche »** parlent de la page ouverte : l'assistant y répond depuis votre
  onglet au lieu de lancer une recherche web.

### Agir dans la page
- **Listes déroulantes** : l'assistant choisit une option, même quand la liste n'a pas de nom.
- **Champ unique et recherche** : il remplit le seul champ d'une page sans étiquette, et valide un champ de recherche
  qu'il vient de remplir.
- **Chargements** : il attend la fin d'un chargement avant de lire le résultat.
- **Adresses inventées** : s'il tente une adresse qui n'existe pas, il revient à la page d'où il venait avec les liens
  qui correspondent, au lieu de conclure que le site n'a pas l'information.

### Mesuré
- **Sur de vrais sites, 41 questions, 3 passes** (`tests/real_sites.py`) : le modèle local de 4 Go fait 39, 38, 39 et
  celui de 12 Go 41, 39, 39. Sur les 21 premières questions, ils faisaient 12 à 16 et 16 à 18 au départ.
- Le banc de référence ne baisse pas (4 Go : 23,9 sur 30 en moyenne contre 23,6).

## 156.0.8078.4728 — 4 décembre 2026

### L'assistant répond enfin sur la page que vous regardez
- **« Sur ce site », « cette page », « ici », « mes onglets »** : l'assistant lit la page ouverte et agit dans votre
  onglet, au lieu de chercher la réponse sur le web ou de travailler dans un autre onglet.
- **Les listes sont lues en entier** : sur une page où chaque produit ou article est dans son propre bloc, l'assistant
  ne lisait que le premier (« il n'y a qu'un livre », sur une page de 19).
- **Mesuré sur de vrais sites**, avec le petit modèle, en trois passes : 4, 4 et 3 bonnes réponses sur 7, contre 0
  avant (prix d'un article, auteur d'une citation, tableau, connexion). Il se trompe encore pour trier ou compter dans
  une longue liste : c'est le chantier suivant.
- **« Connecte-toi », « remplis », « clique », « ajoute au panier »** se font dans l'onglet actif, sans avoir à le dire.
- **Votre identifiant, quand vous le donnez pour le site ouvert, est saisi** : le petit modèle refusait de le faire.

### Un modèle plus fin pour les machines de 32 Go
- **Qwen3.6 35B-A3B en 3 bits** (16,8 Go) à partir de 30 Go de mémoire : 30, 30 et 29 sur 30 au banc, contre 27 à 29
  pour la version 2 bits, qui reste celle des machines de 16 Go.

## 156.0.8078.4727 — 9 novembre 2026

### Une IA locale bien plus précise, même sans carte graphique
- **Dès 16 Go de mémoire : Qwen3.6 35B-A3B.** C'est un modèle « à experts » : 35 milliards de paramètres, mais
  seulement 3 milliards au travail pour chaque mot. Il égale Qwen3.8 27B sur nos tâches d'agent (27 à 30 sur 30 au
  banc, 12/12 sur des tâches jamais vues), deux fois plus vite, et tourne sans carte graphique à la vitesse d'un petit
  modèle. Fichier de 11,5 Go.
- **En dessous de 16 Go : le Hivey agent 4B**, Qwen3.5 4B entraîné pour l'agent du navigateur : recherches web avec
  sources, comparaisons, formulaires, musique. 26 sur 30 au banc contre 23 pour le 4B d'origine, et au niveau de
  Qwen3.8 27B sur des tâches jamais vues. Fichier de 2,7 Go, téléchargé depuis les releases GitHub du projet.
- Les autres modèles restent au choix dans **Paramètres Hivey > IA locale**.

## 156.0.8078.4726 — 7 novembre 2026

### Le navigateur fait le travail, l'IA décide
- **Un agent bien plus rapide** : une page arrive avec ses liens et ses boutons, une action avec la page qu'elle ouvre,
  un formulaire se remplit en un seul geste, et la recherche web rend ses sources directement. Avec Qwen3.8 27B, une tâche
  d'agent prend environ 15 s au lieu de 80 sur nos essais ; avec Qwen3.5 4B, environ 5 s, et elle réussit plus souvent.
- **L'agent connaît la date du jour** : « le week-end prochain » n'est plus deviné.
- **Les formulaires des vrais sites sont mieux compris** : les libellés des champs sont enfin lus.
- **Les pages piégées** : le texte qu'une page adresse aux assistants IA est retiré avant d'arriver au modèle.
- **Fini les boucles** : une action qui ramène deux fois la même page n'est plus répétée.

## 156.0.8078.4725 — 6 novembre 2026

### Un agent qui agit
- **Plus de réflexion sur les modèles locaux** : environ 25 % de temps en moins par tâche d'agent avec Qwen3.8 27B, à
  précision égale (15 à 16 sur 16 au banc). Le petit modèle Qwen3.5 4B perd environ 2 points sur 30 au banc : c'est le
  prix de la vitesse, et le chantier suivant.
- **« Lance la musique… »** part directement sur le lecteur, même tapé vite (« lanc ela musique… »).
- **La détection de l'agent** laisse au modèle le temps de se charger, au lieu d'abandonner et de partir en recherche web.

### Le modèle s'installe avec le navigateur
- **Téléchargement automatique au premier lancement**, en arrière-plan, du modèle adapté à ton PC. Il vient de Hugging
  Face et c'est la seule requête ajoutée au démarrage : une fois seulement, et rien sur toi n'est envoyé (vérifié en CI).
- **Nouvelle section « IA locale » dans les paramètres** : Auto ou un modèle au choix, à installer, utiliser ou supprimer.

### Animations
- **Sur la page, l'effet du mode agent** quand l'IA prend le contrôle, et rien d'autre : plus de lumière du navigateur.
- **Dans le panneau, seule la zone de saisie s'anime**, sans défaut dans les angles. **Le bouton Stop est rouge.**

## 156.0.8078.4724 — 6 novembre 2026

### Un meilleur modèle, et les cartes graphiques courantes
- **Qwen3.8 27B remplace Qwen3.6 27B** à partir de 14 Go de mémoire vidéo : 28, 30 et 30 sur 30 au banc sur ce fichier
  précis, et il est plus léger (12,2 Go au lieu de 13,5). L'ancien fichier est supprimé pour rendre la place.
- **Les cartes courantes comme la GTX 1060 sont prises en charge** : dès 4 Go de mémoire vidéo, le modèle tourne sur la
  carte autant qu'elle peut le contenir, et il raisonne avant de répondre (environ 24/30 au banc contre 21 sans réflexion).
  Il quitte la mémoire vidéo pendant un jeu.
- **Auto** : Qwen3.8 27B à partir de 14 Go de mémoire vidéo, Qwen3.5 4B en dessous. Le 9B, qui n'a pas fait mieux que le
  4B au banc, reste au choix dans « Modèle local ».

## 156.0.8078.4723 — 6 novembre 2026

### Des réponses plus justes
- **La recherche comprend mieux** : une correction (« mais pas du tout… ») cherche le même sujet ; ce qui change dans
  le temps est cherché avec l'année, parmi les pages récentes d'abord ; traducteurs et chatbots ne sont plus des sources.
- **Moins d'invention** : le modèle connaît la date du jour, voit la date de chaque page, et dit quand les sources ne
  répondent pas au lieu de compléter de mémoire.
- **Sur carte graphique, un bien meilleur modèle** : Qwen3.6 27B avec 14 Go de mémoire vidéo ou plus (26 à 30 sur 30
  au banc selon les essais), Qwen3.5 9B à partir de 8 Go (21 à 23 sur 30).
- **L'agent va au bout** : il lit les longues pages en entier, calcule au lieu d'additionner de tête, et regarde tes
  onglets ouverts avant d'inventer une adresse. Sur les petits modèles, il choisit parmi moins d'outils.
- **Plusieurs modèles** : Auto choisit selon ton PC, ou tu choisis toi-même ; « Modèle local » dans le menu de
  l'assistant permet d'en installer, d'en changer et d'en supprimer.
- **Pendant un jeu**, sur carte graphique, le modèle quitte la mémoire vidéo et revient après.

### Assistant automatique
- **Un seul champ** sur le nouvel onglet : une adresse ouvre le site, tout le reste va à l'assistant, qui choisit seul
  entre répondre, chercher sur le web ou agir. Les boutons de mode disparaissent, ici et dans le panneau. Sur carte
  graphique, le modèle tranche les cas ambigus (« réserve-moi une table »).
- **Tes messages se distinguent** des réponses, et les boutons sous un message (copier, etc.) restent visibles.

### Lumière et onglets
- **La lumière quitte la barre d'adresse.** Autour de la page, deux lumières se suivent à l'opposé sur un fin contour :
  aucun côté n'est plus visible que l'autre.
- **Onglets verticaux** : plus d'espace entre eux, barre plus étroite, croix de fermeture dans un petit cercle en haut
  à gauche, bouton « Développer les onglets » en couleur.

### Barre d'outils
- **Le bouton des addons revient** ; ce sont les addons épinglés par défaut qui disparaissent.
- **Navigation privée** : bouton en couleur, à gauche de Web AI, et le « & » parasite du libellé est corrigé.
- **Le premier lancement ouvre l'accueil**, plus les paramètres.

## 156.0.8078.4722 — 5 novembre 2026

### Le panneau de l'assistant, dépouillé comme la maquette
- **En haut** : le logo, « Assistant », l'historique, le menu et une croix pour fermer. Nouvelle conversation,
  recherche, outils et paramètres sont dans le menu.
- **En bas** : un seul champ lumineux, comme celui du nouvel onglet. Pièces jointes, dictée, modèle et options sont
  rangés derrière son + ; Auto, Chat et Agent sont des pastilles sous le champ.
- **Pendant que l'IA travaille** : une lumière colorée tourne autour du panneau, avec une lueur d'ambiance. Sans
  accélération matérielle, elle respire simplement et la lumière de la page ralentit, pour laisser le processeur au
  modèle.

## 156.0.8078.4721 — 5 novembre 2026

### L'assistant retrouve le design de la maquette
- **Fini l'allure d'extension** : le panneau devient une carte à côté de la page, avec le logo qui respire pendant
  que l'IA travaille, la question en grand, les polices de la maquette et une zone de saisie épurée.
- **Les étapes en frise lumineuse** : chaque recherche, lecture ou action de l'agent est écrite en clair sur une
  ligne, avec un point qui s'allume tant qu'elle tourne.
- **Les sources d'abord, puis la réponse** : les sources numérotées apparaissent dès qu'elles sont lues, la réponse
  s'écrit ensuite avec ses citations. Un clic sur une citation ouvre la page sur le passage quand il s'y trouve encore.
- **L'IA se voit sur la page** : le navigateur affiche « L'IA lit cette page » ou « L'agent contrôle cette page »,
  un halo et un balayage pendant la lecture. Une page ne peut pas imiter ce dessin. Le curseur de l'agent se déplace
  sur ce qu'il clique ou remplit.
- **Une demande depuis le nouvel onglet** : le champ s'envole vers la barre d'adresse.

### Barre d'outils et onglets
- **Icône Web en couleur**, aux couleurs d'Hivey.
- **Un bouton de navigation privée** remplace le bouton Tor : il propose une fenêtre privée ou une fenêtre avec Tor.
- **Les addons sont masqués par défaut** de la barre d'outils. Ils restent dans le menu, et Hivey Studio peut
  réafficher leur bouton.
- **Nouvel ordre en bas de la barre d'onglets**, de haut en bas : Favoris, Historique, Performances, Paramètres.

## 156.0.8078.4720 — 5 novembre 2026

### L'assistant fait maintenant tout ce que faisait la sidebar Hivey
- **Le mode agent est là** : « Lance-moi une musique » depuis un nouvel onglet est
  confié à l'agent, qui agit dans le même onglet. Le choix est automatique (Auto),
  ou forcé avec Chat et Agent.
- **Historique** : tes conversations sont listées, avec la place qu'elles occupent ;
  en supprimer rend cette place.
- **Tous les outils** (traduire, améliorer, image, PDF, sécurité, Wisebase...) sont
  dans un menu, sans colonne d'onglets. Les **chats web des fournisseurs IA** ont leur
  propre bouton dans la barre d'outils.
- **Fournisseurs** : tu peux toujours utiliser un autre modèle, le modèle local est
  simplement le choix par défaut.

### Des réponses plus précises et mieux structurées
- **Un modèle plus capable** : Qwen3.5 4B si le PC a au moins 12 Go de mémoire
  (environ 2,6 Go à télécharger), Qwen3.5 2B sinon.
- **Les bons passages** : la recherche lit les pages et retient les passages utiles à
  ta question, au lieu du début de la page (menus, publicités), cause des réponses
  fausses.
- **Le fil de la conversation** : « Et en compétition ? » après une question sur
  Overwatch cherche bien la compétition d'Overwatch.
- **Une réponse directe d'abord**, puis les détails, avec des citations cliquables et
  un bloc Sources.

### Ton PC et ta sécurité
- **L'IA libère la mémoire juste après la réponse** : le modèle est déchargé 15 secondes
  après la fin de la réponse. La conversation et ses sources restent, la question
  suivante recharge le modèle (quelques secondes de plus).
- **L'agent n'a accès aux sites que pendant qu'il travaille** : le reste du temps,
  aucune page ne peut atteindre l'assistant. Les recherches web passent par le
  navigateur, sans tes cookies.
- **« Lance-moi une musique » lance vraiment une musique, avec le son**, sans attendre
  le modèle.

### Interface
- **Assistant tout à droite** de la barre d'outils, à côté de son panneau. L'en-tête
  dit seulement « Assistant ».
- **Onglets verticaux plus étroits**, et la croix de fermeture passe en haut à gauche :
  cliquer sur l'icône d'un site ne ferme plus l'onglet.
- **Paramètres, Performances, Favoris et Historique** en bas de la colonne d'onglets.

## 156.0.8078.4719 — 4 novembre 2026

### L'IA locale est dans le navigateur
- **Un vrai modèle sur ton PC** : au premier usage, le panneau propose de
  télécharger Qwen3 1.7B (environ 1,1 Go, une seule fois, vérifié). Plus aucune
  clé ni fournisseur à configurer.
- **Un panneau assistant** (l'icône Hivey de la barre d'outils, ou « Demander à
  l'IA » dans le nouvel onglet) : les étapes, les sources, une réponse citée et
  une ligne d'état qui dit ce que fait l'IA. Il ne s'ouvre que quand tu le demandes.
- **Web, Cette page ou Sans source** : le Web lit des pages sans tes cookies ni
  ta session, et seule ta recherche quitte le PC (via DuckDuckGo). « Cette page »
  lit l'onglet ouvert.
- **Une lumière colorée** fait le tour de la barre d'adresse et de la page pendant
  que l'IA travaille, à vitesse constante.
- **Pause pendant les jeux** : quand un jeu occupe l'écran sous Windows, l'IA ne
  calcule plus rien, puis reprend là où elle s'était arrêtée. Le moteur démarre à
  la demande et s'arrête après 5 minutes sans question, ce qui rend toute sa mémoire.

### À savoir
- Un petit modèle peut se tromper : vérifie les sources, elles sont cliquables.
- **Le mode agent n'est plus proposé dans le nouvel onglet** tant qu'il ne fonctionne
  pas avec ce modèle. Hivey Tools reste disponible dans le menu des extensions.

## 156.0.8078.4718 — 4 novembre 2026

### Nouveau design
- **Thème Graphite** par défaut : surfaces neutres et sobres, tes autres thèmes
  restent dans les Paramètres.
- **Onglets verticaux réduits** à une colonne étroite, **barre d'outils plus
  basse**, et la page **flotte avec ses quatre coins arrondis**.
- Si tu avais gardé le thème par défaut, ce design s'applique une seule fois ;
  tout reste modifiable ensuite.

### Nouvel onglet
- **Une grande zone de saisie** sur le dégradé des Paramètres, pour rechercher,
  aller à une adresse, **demander à l'IA** ou **confier une tâche à l'agent**.
- Il ne charge plus la page d'accueil du moteur de recherche : ouvrir un onglet
  ne contacte plus Google. Tu peux toujours choisir ta propre page dans les
  Paramètres.
- « AI Mode » de Google n'apparaît plus dans la barre d'adresse.

### Plus de barre Hivey
- La barre latérale Hivey est retirée. L'assistant est maintenant **une extension
  comme les autres** : son icône est à côté des extensions, et son panneau ne
  s'ouvre que quand tu en as besoin.
- **Ressources et mode Gaming** sont dans un bouton de la barre d'outils.
- Les sites que tu avais ajoutés à la barre Hivey ne sont plus accessibles depuis
  cette barre : ajoute-les à tes favoris si tu y tiens.

## 156.0.8078.4717 — 31 octobre 2026

### Tor
- Le bouton Tor a la **vraie icône de Tor** (l'oignon en couleur) et se
  trouve **à droite des extensions** ; il quitte la barre Hivey.
- Une fenêtre Tor s'ouvre sur une **page Hivey** (« Vous naviguez par le
  réseau Tor », recherche DuckDuckGo) au lieu de check.torproject.org, et
  **sans onglet privé en plus**.
- Le bouton « Navigation privée » prend la couleur du thème.

### Barre Hivey
- **Couleurs plus vives** pour les icônes en couleur.
- En « couleur du thème », les icônes modernes ont **exactement la teinte**
  des icônes classiques (elles viraient au rose).

### Installation (Windows)
- Barre de titre sombre, boutons en mode sombre de Windows, plus de lignes
  blanches ni de texte de version en bas, case « Lancer Hivey Browser »
  lisible.

## 156.0.8078.4716 — 31 octobre 2026

### Installation (Windows)
- L'assistant est **sombre de bout en bout**, aux couleurs du navigateur :
  plus de zones blanches, licence lisible (texte clair), liste des
  composants, dossier, installation et fin d'installation sombres.

### Barre Hivey
- **Icônes modernes nettes** : plus d'effet de flou ; en « couleur du
  thème », exactement la couleur des icônes du thème.
- Les onglets de la barre passent **en icônes modernes colorées** par
  défaut (modifiable dans Paramètres > Disposition).
- **Tor** a une nouvelle icône (un oignon).

### Barre de navigation
- **Bouton Tor** à droite, comme Brave : une fenêtre privée avec Tor en un
  clic (masquable ou déplaçable dans Paramètres > Disposition > Barre
  d'outils).
- **Recherche d'onglets** dans la barre de navigation (la flèche à droite,
  comme « Lister tous les onglets » de Firefox) au lieu de la bande
  d'onglets ; on peut la remettre dans la bande (Paramètres > Onglets).
- Plus de bandeau « indicateur de ligne de commande non pris en charge
  (--translate-security-origin) » au démarrage.

## 156.0.8078.4715 — 30 octobre 2026

### Confidentialité
- **Ponts Tor** : là où le réseau Tor est bloqué (certains réseaux
  d'entreprise, d'école, certains pays), la fenêtre Tor passe quand même.
  En mode automatique, elle essaie la connexion directe, puis Snowflake,
  puis meek ; vous pouvez aussi choisir le pont (Paramètres >
  Confidentialité > Ponts Tor).

### Barre d'adresse
- Une adresse tapée comme telle (« kamaraderie.fr », sans « www. ») ouvre
  toujours le site ; la recherche Google n'apparaît qu'en suggestion
  en-dessous, même si vous l'aviez déjà recherchée.

## 156.0.8078.4714 — 30 octobre 2026

### Confidentialité
- **Fenêtre privée avec Tor**, comme Brave : gratuit et sans compte. Votre
  trafic passe par le réseau Tor (les sites ne voient pas votre adresse IP,
  les noms de domaine sont résolus par Tor) et rien n'est gardé à la
  fermeture. Bouton dans la barre Hivey, dans Paramètres > Confidentialité,
  et « Ouvrir le lien dans une fenêtre Tor » au clic droit. Tor démarre à la
  demande et s'arrête avec la dernière fenêtre Tor.

## 156.0.8078.4713 — 30 octobre 2026

### Confidentialité
- **Copier le lien sans pistage**, comme Firefox : clic droit sur un lien
  (ou sur la page : « Copier l'adresse de la page sans pistage ») ; les
  balises qui vous suivent (utm_*, fbclid, gclid, msclkid, igshid, si de
  YouTube…) sont retirées avant la copie.
- **VPN au choix** : Proton VPN (gratuit avec un compte Proton, Suisse,
  sans journaux, open source) se propose pendant l'installation, ou dans
  Paramètres > Confidentialité > VPN. Rien n'est installé si vous ne le
  choisissez pas.

### Profils
- **Nouvelles images de profil Hivey**, en trois styles : des mascottes
  rigolotes (abeille, robot, fantôme, renard, astronaute…), des emblèmes
  sérieux et des motifs sobres.

### Barre d'adresse
- Le bouton Traduire de Hivey disparaît (il faisait doublon avec celui de
  Chromium) ; « Traduire cette page » dans la bulle du drapeau et le clic
  droit traduisent toujours la page directement.

## 156.0.8078.4712 — 30 octobre 2026

### Barre Hivey
- **Icônes modernes « néon »** : une nouvelle image pour chaque onglet et
  outil, le pictogramme plein dans un dégradé de deux teintes, avec un halo
  lumineux ; bien distinctes des icônes classiques.
- Clic droit sur **Favoris** : « Importer les favoris d'un autre
  navigateur… ».

### Barre d'adresse
- Le bouton **Traduire** traduit la page directement (Google Traduction),
  sans ouvrir la sidebar. Rien n'est envoyé à Google tant que vous ne
  cliquez pas.
- Bouton **Incrustation vidéo** (image dans l'image) quand une vidéo joue ;
  et la vidéo vous suit automatiquement dans une petite fenêtre quand vous
  changez d'onglet (réglable dans Paramètres > Onglets).
- La bulle du serveur affiche l'**IPv4 et l'IPv6** du site, et le
  **drapeau** s'affiche correctement sur la ligne Pays.

### Personnalisation
- **Barre d'outils personnalisable** (Paramètres > Disposition) : déplacez
  les boutons et la barre d'adresse où vous voulez, masquez-en, ajoutez-en
  (impression, téléchargements, historique…).
- **Importer** a sa propre section dans les Paramètres : favoris de Chrome,
  Edge, Brave, Vivaldi, Opera, Chromium (aussi en Flatpak et Snap sous
  Linux) et Firefox.

### Confidentialité
- **uBlock Origin complet** intégré, en plus d'uBlock Origin Lite : bloque
  les pubs YouTube et Twitch (Twitch insère certaines pubs dans la vidéo
  elle-même : aucun bloqueur n'en vient à bout à 100 %).

### Installation (Windows)
- L'assistant prend les couleurs du navigateur et **coche toutes les
  options** par défaut (modules, mode confidentialité, raccourcis).

## 156.0.8078.4711 — 29 octobre 2026

### Barre Hivey
- **Icônes modernes plus sobres** : plus de cadre, le pictogramme seul, à la
  taille des icônes classiques, rempli d'un dégradé (couleurs de l'outil ou du
  thème), comme une favicon.

### Barre d'adresse
- Nouveaux boutons à côté du drapeau : **Traduire** la page (Hivey Tools) et
  **Ouvrir comme application** (le site dans sa propre fenêtre, avec son
  icône dans la barre des tâches).
- Même espace entre le drapeau, les boutons et les icônes de la page
  (favoris, cookies).

### Performances
- **Mode Gaming** (bouton Performances de la barre Hivey) : bride le
  navigateur pendant que vous jouez (RAM, processeur par onglet, réseau) et
  met les onglets inactifs en veille plus tôt ; vidéos et musique continuent
  en fond. Vos réglages reviennent quand vous le coupez.

### Installation (Windows)
- **Un vrai assistant d'installation** : choix du dossier d'installation,
  des modules intégrés (bloqueur de publicités, Hivey AI, Hivey Cyber),
  d'un **mode confidentialité** (JavaScript sans JIT, cookies tiers bloqués,
  WebRTC sans fuite d'IP, pas de suggestions de recherche, Do Not Track) et
  des raccourcis (bureau, barre des tâches), en français ou en anglais.
- Les mises à jour automatiques restent silencieuses et gardent le dossier
  choisi.

### Apparence
- Les **séparateurs entre les onglets** prennent la couleur du thème.
- Le **logo** de l'application a un vrai dégradé de couleur (barre des
  tâches, bureau, menu).

## 156.0.8078.4710 — 29 octobre 2026

### Barre Hivey
- **Icônes modernes repensées** : des tuiles en dégradé plus grandes, avec
  le pictogramme **découpé en transparence** ; multicolores ou couleur du
  thème.
- **Hivey Cyber quitte la barre Hivey** : il est dans la bulle du drapeau de
  la barre d'adresse (« Analyser avec Hivey Cyber »).
- Le **survol** a la même forme arrondie que le bouton ouvert.
- La barre **garde sa largeur** quand un onglet de la sidebar s'ouvre (plus
  de marge du côté de la barre).
- La **barre de navigation passe au-dessus** de la barre Hivey : Retour,
  Avancer et Actualiser restent à leur place, Retour au-dessus de la barre,
  sans vide à gauche.

### Barre d'adresse
- Le bouton du serveur affiche le **vrai drapeau** du pays (image, aussi sous
  Windows), sans texte ni barre de séparation.
- Un site servi par un **réseau de diffusion** (Cloudflare, Fastly…) affiche
  un globe : son pays n'était pas le vrai (souvent « CA »), le serveur du site
  étant masqué derrière ce réseau ; la bulle le dit.
- La bulle est plus large et commence par l'**adresse IP** (bouton
  « Copier l'IP ») ; nouveaux liens **Shodan** et **SSL Labs**.

### Application
- Le **logo Hivey est plus grand** dans la barre des tâches, sur le bureau
  et dans les menus.

## 156.0.8078.4709 — 28 octobre 2026

### Barre Hivey
- **Chaque bouton peut aller en haut, au centre ou en bas** de la barre :
  glissez-le où vous voulez (Paramètres compris).
- **Icônes modernes plus lisibles** : une tuile translucide et le
  pictogramme en couleur pleine. Elles existent en **multicolore** ou en
  **couleur du thème**, pour les onglets de la sidebar IA comme pour les
  boutons du bas (clic droit > Icônes / Boutons du bas).
- Par défaut, **Hivey Cyber est en haut**, au niveau de la barre de
  navigation, et le bas suit l'ordre **Performances, Favoris, Historique,
  Paramètres**.
- Les icônes sont **bien centrées**.
- **L'historique s'ouvre dans le panneau latéral**, comme les favoris ; un
  clic sur une entrée l'ouvre dans l'onglet courant.
- Un **second clic referme** ce que le bouton a ouvert (historique,
  favoris, Performances, Hivey Cyber).

### Panneau latéral
- Il s'ouvre **toujours du côté de la barre Hivey** et **glisse depuis
  elle** sans passer par-dessus ; son contenu apparaît en fondu.
- Plus de **bordure** entre la barre et le panneau.
- Les **coins arrondis** de la page sont remplis de la couleur de la barre
  (on ne voit plus le site derrière).

### Hivey Tools
- **Chats web** : ils s'affichent dès la première ouverture, même juste
  après le démarrage (avant, il fallait attendre une erreur et changer de
  fournisseur).

### Favoris
- **Importer des favoris** (Paramètres > Disposition) depuis **Chrome, Edge,
  Brave, Vivaldi, Opera ou Chromium** installés sur l'ordinateur ; Firefox et
  les fichiers HTML passent par la page d'import du navigateur.

## 156.0.8078.4708 — 28 octobre 2026

### Barre Hivey
- **Nouvelles icônes modernes**, dessinées pour Hivey : tuiles en dégradé
  de la couleur de chaque onglet, reflet léger, pictogramme blanc (fini les
  emojis). Elles s'appliquent par défaut aux **onglets de la sidebar IA**.
- Les **boutons du bas** (Hivey Cyber, Performances, Historique, Favoris,
  Paramètres) ont **leur propre style** : couleur du thème par défaut, ou
  modernes (clic droit > Boutons du bas, ou Paramètres > Disposition).
- **Retour, Avancer, Actualiser** reviennent dans la barre de navigation,
  avec leurs icônes habituelles.

### Navigateur
- Le bouton **Rechercher dans les onglets** (et les autres boutons plats de
  la bande d'onglets) prend la **couleur du thème** au lieu du gris.
- Le **premier démarrage après l'installation** ouvre directement les
  **Paramètres**.
- Un **nouvel onglet** ouvre la page d'accueil de votre **moteur de
  recherche** (Google par défaut) ; une adresse de votre choix reste
  possible dans Paramètres > Disposition.
- Les profils restés sur **DuckDuckGo** passent sur **Google**, le moteur
  par défaut (une seule fois ; le choix reste dans Paramètres > Disposition).

## 156.0.8078.4707 — 28 octobre 2026

### Barre Hivey, entièrement personnalisable depuis la barre
- **Glissez un bouton** pour le déplacer (une ligne montre où il arrive).
- **Clic droit** : masquer ce bouton, **réafficher les boutons masqués**,
  style des **icônes**, côté gauche/droite, masquer la barre.
- **Icônes modernes** (images en couleur, style emoji) ou **classiques**
  (multicolores ou couleur du thème) ; en classique, les couleurs restent
  réservées aux onglets de la sidebar IA.
- **Retour, Avancer, Actualiser** passent en haut de la barre Hivey : la
  barre d'adresse commence au bord.
- Le bouton **Paramètres referme** l'onglet Paramètres s'il est ouvert.
- La zone du site a un **coin arrondi** du côté de la barre Hivey.

### Barre d'adresse
- Le **drapeau du serveur** est tout à droite, comme dans Firefox ; sa
  bulle propose **Analyser avec Hivey Cyber** et **Traduire cette page**.
- **Google** devient le moteur de recherche par défaut ; le choix du moteur
  est dans Paramètres > Disposition.

### Fenêtre
- Le **menu du clic droit sur la barre de titre** (Windows) prend les
  couleurs du thème et contient « Afficher la barre Hivey ».
- **Icône de l'application** : le logo Hivey (aux couleurs du thème)
  remplace enfin l'ancien dans la barre des tâches, sur le bureau et dans le
  menu Démarrer ; sous Linux, la fenêtre est reconnue comme « Hivey
  Browser » et son icône s'affiche dans le dock.

### Sidebar sans la barre Hivey
- Barre Hivey masquée, la sidebar redevient l'**extension complète** (son
  menu d'onglets, son côté gauche/droite) et son logo n'a plus de **fond
  blanc**.

## 156.0.8078.4706 — 27 octobre 2026

### Barre Hivey personnalisable
- **Paramètres > Disposition > Barre Hivey** : changez l'**ordre** des
  boutons (flèches ou glisser-déposer), **masquez** ceux que vous n'utilisez
  pas (aussi par clic droit sur un bouton : « Masquer ce bouton ») et
  **ajoutez vos propres sites** (WhatsApp, Notion, Spotify…) : ils s'ouvrent
  dans le panneau latéral, connectés comme dans un onglet ; un second clic
  les referme.
- **Icônes** : couleur du thème ou **multicolore**, chaque bouton avec une
  couleur qui a du sens (vert pour la sécurité, rouge pour le PDF, ambre pour
  la traduction…), adaptée aux thèmes clairs et sombres.
- **MCP** passe entre Agent et Traduction.
- Clic droit sur la barre : « Personnaliser la barre Hivey… ».

### Correctifs
- **Les chats web fonctionnent aussi sur les profils existants** (l'accès
  aux sites des chats n'était donné qu'aux nouvelles installations).
- Plus de **bordure claire sous la barre de navigation** : la barre et la
  page forment une seule surface.

### Apparence
- Nouvelle couleur **« Onglets verticaux »** dans Paramètres > Apparence :
  le fond des onglets verticaux (et du bouton « + ») n'est plus gris fixe.
- **Nouveau logo** : celui de la sidebar Hivey AI (quatre barres, violet vers
  indigo), pour la fenêtre, la barre des tâches, l'installateur, la barre
  d'adresse et les Paramètres.

## 156.0.8078.4705 — 27 octobre 2026

### Barre Hivey
- Les onglets de la sidebar s'affichent **dès l'ouverture** de la fenêtre.
- **Nouvelles icônes** plus modernes (style duotone), dans la **couleur du
  thème en plus clair** (violet clair avec Aura).
- Les onglets de la sidebar sont **centrés verticalement** ; en bas :
  **Hivey Cyber, Performances, Historique, Favoris et Paramètres**.
- La **molette** sur la barre passe à l'onglet suivant ou précédent quand le
  panneau est ouvert.
- Hivey Shield (uBlock Origin Lite) n'est plus dans la barre : il reste dans
  la barre d'outils, avec son compteur.
- Ouverture et fermeture du panneau **plus vives et plus douces**.

### Hivey Tools
- **Les chats web fonctionnent** (Gemini, Claude, ChatGPT, Copilot, Mistral,
  DeepSeek…) : la sidebar a accès à ces sites, et seulement à eux, en plus
  des API des fournisseurs.

### Paramètres
- **Hivey Studio devient « Paramètres »** (menu ⋮ : « Paramètres Hivey »),
  avec une icône d'engrenage dans la barre Hivey.

## 156.0.8078.4704 — 27 octobre 2026

### Barre Hivey
- Nouvelle **barre Hivey** au bord de la fenêtre : les espaces de **Hivey
  Tools** (chat, chats web, agent, traduction, amélioration de texte, images,
  PDF, sécurité, Wisebase, benchmark, MCP) s'ouvrent directement dans le
  panneau latéral, plus **Hivey Cyber**, **Hivey Shield**, **Ressources** et
  **Hivey Studio**.
- À droite par défaut, **à gauche avec les onglets verticaux** ; clic droit
  pour la déplacer ou la masquer (elle revient par le clic droit sur la barre
  d'onglets ou dans Hivey Studio).
- La sidebar Hivey AI est **intégrée au navigateur** : ses onglets sont les
  boutons de la barre Hivey, qui ouvrent et referment le panneau sur
  l'onglet choisi, sans en-tête ni logo en double.
- Barre Hivey masquée : la sidebar (**Hivey Tools**) et Hivey Cyber
  reviennent en haut avec les extensions, et y repartent quand la barre
  revient.

### Onglets verticaux
- **Une seule surface** avec la barre de navigation : même couleur, plus de
  séparation ; la page a un coin arrondi en haut et un coin droit en bas.
- **À gauche ou à droite**, au choix (clic droit sur la barre d'onglets ou
  Hivey Studio).

### Thèmes
- Choisir un thème **remplace vraiment toutes les couleurs**, y compris
  celles que vous aviez changées à la main ; le thème actif est mis en
  évidence.
- Quatre nouveaux thèmes : **Minuit** (noir pur pour écrans OLED),
  **Océan**, **Forêt** et **Rose**.
- Les thèmes colorent aussi la page Nouvel onglet, les survols d'onglets,
  les séparateurs, les barres d'information, la recherche dans la page, les
  suggestions de la barre d'adresse, les boutons, les champs et les
  interrupteurs.
- **Material** : un clic sur sa carte ouvre le sélecteur de couleur, sa
  palette est générée à partir de la couleur choisie.
- L'**icône de la barre des tâches** (Windows) et du dock ou du menu (Linux)
  prend la couleur du thème.

### Barre d'adresse
- Le **logo Hivey**, centré, devant « Hivey Browser » sur les pages internes.
- **Pays du serveur** de chaque site (drapeau et code) ; un clic donne son
  adresse IP, le pays et la connexion (HTTP/2, TLS…), avec des liens WHOIS et
  détails IP. La base de données est livrée avec le navigateur : **aucune
  requête** n'est faite pour cela.

## 156.0.8078.4702 — 26 octobre 2026

### Téléchargement
- **Liens permanents** vers la dernière version, qui ne changent plus d'une
  version à l'autre :
  [Windows](https://github.com/FlorianMartins/hivey-browser/releases/latest/download/hivey-browser-windows-x64-installer.exe),
  [Linux](https://github.com/FlorianMartins/hivey-browser/releases/latest/download/hivey-browser-linux-x64.tar.xz).

### Hivey AI intégré
- La **sidebar Hivey AI** (version 2.201.298) est livrée avec le navigateur
  (son icône dans la barre d'outils) : votre clé API ou un modèle local,
  aucun serveur Hivey entre vous et le fournisseur.
- Ses **mises à jour arrivent automatiquement** : chaque nouvelle version
  validée de la sidebar est intégrée, testée et publiée dans le navigateur
  dans la foulée.
- **Pas une passoire** : elle ne lit une page que si vous l'ouvrez sur cet
  onglet. Une page piégée ne peut pas la piloter (injection de prompt).

### Outils de cybersécurité
- Nouvelle extension intégrée **Hivey Cyber** (icône bouclier-loupe, et clic
  droit sur une page, un lien ou un texte) :
  - WHOIS, géolocalisation IP, DNS et certificats ;
  - VirusTotal, urlscan.io, Shodan ;
  - SSL Labs, en-têtes de sécurité, Observatory, Wayback Machine ;
  - recherche dans Have I Been Pwned.

### Sécurité
- **USB, série, HID et Bluetooth bloqués** : les sites ne peuvent même plus
  les demander. Autorisable site par site.
- **Mode durci** en option (Hivey Studio > Confidentialité) : plus
  d'optimiseur JavaScript (JIT), la cible de la plupart des failles des
  navigateurs.

### Apparence
- **Thèmes Aura, Ambre nuit et Jour**, appliqués à tout le navigateur : barre
  d'onglets, barre d'outils, menus clic droit, panneaux, Paramètres et Hivey
  Studio. L'aperçu correspond exactement au résultat.
- **Une couleur pour chaque partie du navigateur**, avec une **pipette** qui
  prend une couleur n'importe où sur l'écran, même hors du navigateur.
- L'**icône de la fenêtre** (barre des tâches) prend la couleur du thème. Le
  logo est le même partout.
- **Onglets verticaux** de la couleur de la barre d'outils. Ils ne se
  déploient plus au survol par défaut (option dans Hivey Studio).
- Le **mode compact** réduit aussi la barre de navigation.

### Hivey Studio
- Bouton **Ressources** dans la barre d'outils : jauges en direct, onglets
  gourmands et limiteurs dans une fenêtre déroulante.
- Hivey Studio **se met à jour en direct** : une option changée ailleurs
  (clic droit sur les onglets, Paramètres) y apparaît aussitôt.

## 156.0.8078.4701 — 26 octobre 2026

Première version publique, pour **Windows** (installeur) et **Linux** (archive
portable).

### Sécurité et mises à jour
- Basé sur **Chromium 156** (ungoogled-chromium) : les derniers correctifs de
  sécurité.
- **Mises à jour automatiques** : le navigateur vérifie les nouvelles versions
  10 minutes après son lancement puis deux fois par jour, refuse tout ce qui
  n'est pas signé par Hivey, et s'installe en arrière-plan sous Windows
  (« Relancer pour mettre à jour »). Sous Linux, la nouvelle version est
  signalée dans Hivey Studio. Désactivable dans *Hivey Studio > À propos*.
- **Aucune requête au démarrage** : vérifié à chaque version sur Windows et
  Linux (seule la sonde du DNS chiffré Quad9, et sous Windows la détection
  automatique de proxy du système, sur le réseau local).

### Confidentialité
- **Hivey Shield** (uBlock Origin Lite intégré) : bloque publicités, traqueurs,
  bannières cookies, paramètres de suivi dans les liens (`fbclid`, `utm_…`) et
  sites malveillants ; l'icône dans la barre d'outils compte ce qui est bloqué.
- Les autres sites ne reçoivent plus que **l'origine** de la page d'où vous
  venez, jamais l'adresse complète.
- **Anti-empreinte renforcé** : bruit dans l'audio, nombre de processeurs
  plafonné, **polices installées invisibles** des sites, en plus du bruit
  Canvas/texte et du GPU masqué.
- Pas de Topics, d'Attribution Reporting ni de *fenced frames* (publicité
  ciblée de Google).

### Personnalisation : Hivey Studio
- Nouvelle page **Hivey Studio** (menu ⋮ > *Hivey Studio*, ou
  `chrome://hivey`), ouverte au premier lancement, en français et en anglais.
- **N'importe quelle couleur** pour tout le navigateur, préréglages (Ambre
  Hivey, Aura, Violet, Océan…), style de palette, clair/sombre, niveaux de gris.
- **Onglets verticaux**, **mode compact**, panneau latéral à gauche ou à
  droite, boutons de la barre d'outils, **page Nouvel onglet au choix**.
- Comportement des onglets : molette sur la barre d'onglets, Ctrl+Tab dans
  l'ordre d'utilisation, garder la fenêtre ouverte après le dernier onglet,
  pop-ups en onglets, et d'autres options auparavant cachées.

### Ressources, comme un navigateur gaming
- **Jauges en direct** (processeur, mémoire, réseau) et **onglets gourmands**,
  avec *Afficher* et *Fermer*.
- **Limiteur de RAM**, **limiteur de processeur** par onglet (Windows) et
  **limiteur de réseau** pour tout le navigateur, appliqués sans redémarrer.
