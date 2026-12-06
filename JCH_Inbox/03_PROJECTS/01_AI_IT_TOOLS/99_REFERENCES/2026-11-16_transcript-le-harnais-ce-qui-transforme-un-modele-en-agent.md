# Transcript — « Le Harnais : ce qui transforme un modèle en agent, c'est le code autour »

- **Source** : Projets IA
- **URL** : https://www.youtube.com/watch?v=bOxd7Gcw0DE
- **Durée** : 21:13
- **Date** : 2026-11-16
- **Moteur** : sous-titres YouTube
- **Segments** : 1098

---

[00:02] Ça, c'est un agent qui vient de lire
[00:02] Ça, c'est un agent qui vient de lire trois fichiers, lancer des tests,
[00:04] trois fichiers, lancer des tests,
[00:04] trois fichiers, lancer des tests, repérer des erreurs, corriger une ligne
[00:07] repérer des erreurs, corriger une ligne
[00:07] repérer des erreurs, corriger une ligne et recommencer. Et dans tout ce qu'il a
[00:09] et recommencer. Et dans tout ce qu'il a
[00:09] et recommencer. Et dans tout ce qu'il a fait, le modèle de langage n'a ouvert
[00:11] fait, le modèle de langage n'a ouvert
[00:11] fait, le modèle de langage n'a ouvert aucun fichier et n'a lancé aucun test.
[00:14] aucun fichier et n'a lancé aucun test.
[00:14] aucun fichier et n'a lancé aucun test. Si tu as vu ma vidéo sur la boucle
[00:16] Si tu as vu ma vidéo sur la boucle
[00:16] Si tu as vu ma vidéo sur la boucle agentique, tu connais déjà le principe.
[00:18] agentique, tu connais déjà le principe.
[00:18] agentique, tu connais déjà le principe. Le modèle raisonne, demande une action,
[00:21] Le modèle raisonne, demande une action,
[00:21] Le modèle raisonne, demande une action, reçoit le résultat et recommence.
[00:23] reçoit le résultat et recommence.
[00:24] reçoit le résultat et recommence. Aujourd'hui, on ouvre le programme qui
[00:26] Aujourd'hui, on ouvre le programme qui
[00:26] Aujourd'hui, on ouvre le programme qui fait tourner cette boucle. Parce qu'un
[00:28] fait tourner cette boucle. Parce qu'un
[00:28] fait tourner cette boucle. Parce qu'un constat est remonté du terrain dès
[00:31] constat est remonté du terrain dès
[00:31] constat est remonté du terrain dès l'arrivée des agents. Deux équipes qui
[00:33] l'arrivée des agents. Deux équipes qui
[00:33] l'arrivée des agents. Deux équipes qui partaient du même modèle, de la même
[00:35] partaient du même modèle, de la même
[00:35] partaient du même modèle, de la même version et même prix par token
[00:37] version et même prix par token
[00:37] version et même prix par token obtenaient des résultats très différents
[00:39] obtenaient des résultats très différents
[00:39] obtenaient des résultats très différents sur les mêmes tâches. Ce qui les
[00:41] sur les mêmes tâches. Ce qui les
[00:41] sur les mêmes tâches. Ce qui les séparait tenait dans le code construit
[00:43] séparait tenait dans le code construit
[00:43] séparait tenait dans le code construit autour. Et ce code porte un nom, le
[00:46] autour. Et ce code porte un nom, le
[00:46] autour. Et ce code porte un nom, le harnais. Pendant 2 ans, la course s'est
[00:49] harnais. Pendant 2 ans, la course s'est
[00:49] harnais. Pendant 2 ans, la course s'est jouée sur les modèles. Un modèle plus
[00:51] jouée sur les modèles. Un modèle plus
[00:51] jouée sur les modèles. Un modèle plus gros, entraîné plus longtemps, qui
[00:53] gros, entraîné plus longtemps, qui
[00:53] gros, entraîné plus longtemps, qui répond mieux. Puis, le centre de gravité
[00:56] répond mieux. Puis, le centre de gravité
[00:56] répond mieux. Puis, le centre de gravité a bougé. Les classements de référence
[00:59] a bougé. Les classements de référence
[00:59] a bougé. Les classements de référence pour les agents de code affichent
[01:00] pour les agents de code affichent
[01:01] pour les agents de code affichent désormais, à côté du nom du modèle,
[01:03] désormais, à côté du nom du modèle,
[01:03] désormais, à côté du nom du modèle, celui du harnais qui l'a fait tourner.
[01:05] celui du harnais qui l'a fait tourner.
[01:05] celui du harnais qui l'a fait tourner. Parce que le modèle n'y obtient pas le
[01:07] Parce que le modèle n'y obtient pas le
[01:07] Parce que le modèle n'y obtient pas le même score selon le harnais utilisé. Les
[01:10] même score selon le harnais utilisé. Les
[01:10] même score selon le harnais utilisé. Les éditeurs de modèles ont chacun sorti le
[01:12] éditeurs de modèles ont chacun sorti le
[01:12] éditeurs de modèles ont chacun sorti le leur. C'est devenu le vrai terrain de
[01:14] leur. C'est devenu le vrai terrain de
[01:14] leur. C'est devenu le vrai terrain de jeu sans que grand monde explique ce
[01:16] jeu sans que grand monde explique ce
[01:16] jeu sans que grand monde explique ce qu'il y a dedans. Moi, c'est Anaïs et
[01:18] qu'il y a dedans. Moi, c'est Anaïs et
[01:18] qu'il y a dedans. Moi, c'est Anaïs et dans Projet IA, on démystifie l'IA. Si
[01:21] dans Projet IA, on démystifie l'IA. Si
[01:21] dans Projet IA, on démystifie l'IA. Si tu ne veux rien rater, abonne-toi. On va
[01:23] tu ne veux rien rater, abonne-toi. On va
[01:23] tu ne veux rien rater, abonne-toi. On va voir tout ça en trois parties. Tout
[01:25] voir tout ça en trois parties. Tout
[01:25] voir tout ça en trois parties. Tout d'abord, la boucle vue du point de vue
[01:28] d'abord, la boucle vue du point de vue
[01:28] d'abord, la boucle vue du point de vue du code cette fois-ci, avec ce qu'elle
[01:31] du code cette fois-ci, avec ce qu'elle
[01:31] du code cette fois-ci, avec ce qu'elle manipule et ce qu'elle décide toute
[01:33] manipule et ce qu'elle décide toute
[01:33] manipule et ce qu'elle décide toute seule. Les outils et comment on les
[01:35] seule. Les outils et comment on les
[01:35] seule. Les outils et comment on les décrit à quelque chose qui ne sait que
[01:38] décrit à quelque chose qui ne sait que
[01:38] décrit à quelque chose qui ne sait que lire du texte. Et le contexte, la
[01:40] lire du texte. Et le contexte, la
[01:40] lire du texte. Et le contexte, la ressource que beaucoup de gens
[01:42] ressource que beaucoup de gens
[01:42] ressource que beaucoup de gens sous-estiment, mais qui finit par ton
[01:45] sous-estiment, mais qui finit par ton
[01:45] sous-estiment, mais qui finit par ton limiter. Mais d'abord, on va poser
[01:47] limiter. Mais d'abord, on va poser
[01:47] limiter. Mais d'abord, on va poser quatre mots avant d'attaquer. Tout
[01:49] quatre mots avant d'attaquer. Tout
[01:49] quatre mots avant d'attaquer. Tout d'abord, un token. Un modèle ne manipule
[01:52] d'abord, un token. Un modèle ne manipule
[01:52] d'abord, un token. Un modèle ne manipule ni des lettres, ni des mots entiers,
[01:54] ni des lettres, ni des mots entiers,
[01:54] ni des lettres, ni des mots entiers, mais des morceaux de mots qu'on appelle
[01:56] mais des morceaux de mots qu'on appelle
[01:56] mais des morceaux de mots qu'on appelle des tokens. Bonjour peut être un seul
[01:59] des tokens. Bonjour peut être un seul
[01:59] des tokens. Bonjour peut être un seul token, mais un mot plus rare peut en
[02:01] token, mais un mot plus rare peut en
[02:01] token, mais un mot plus rare peut en être composé de plusieurs. Le modèle les
[02:03] être composé de plusieurs. Le modèle les
[02:03] être composé de plusieurs. Le modèle les produit un par un et à chaque fois, il
[02:06] produit un par un et à chaque fois, il
[02:06] produit un par un et à chaque fois, il relit tout ce qui précède avant de
[02:08] relit tout ce qui précède avant de
[02:08] relit tout ce qui précède avant de décider du token suivant. Ensuite, un
[02:11] décider du token suivant. Ensuite, un
[02:11] décider du token suivant. Ensuite, un message. Quand on parle à un modèle, on
[02:13] message. Quand on parle à un modèle, on
[02:13] message. Quand on parle à un modèle, on ne lui envoie pas une phrase, on lui
[02:15] ne lui envoie pas une phrase, on lui
[02:15] ne lui envoie pas une phrase, on lui envoie une liste. Chaque élément a un
[02:17] envoie une liste. Chaque élément a un
[02:17] envoie une liste. Chaque élément a un auteur, ça peut être toi, un modèle ou
[02:20] auteur, ça peut être toi, un modèle ou
[02:20] auteur, ça peut être toi, un modèle ou un outil et un contenu. Toute la
[02:22] un outil et un contenu. Toute la
[02:22] un outil et un contenu. Toute la conversation tient dans cette liste et
[02:24] conversation tient dans cette liste et
[02:24] conversation tient dans cette liste et c'est elle que le harnais construit,
[02:26] c'est elle que le harnais construit,
[02:26] c'est elle que le harnais construit, complète et renvoie à chaque tour.
[02:29] complète et renvoie à chaque tour.
[02:29] complète et renvoie à chaque tour. Ensuite, le contexte. C'est cette liste,
[02:31] Ensuite, le contexte. C'est cette liste,
[02:31] Ensuite, le contexte. C'est cette liste, mais vue du point de vue du modèle,
[02:33] mais vue du point de vue du modèle,
[02:33] mais vue du point de vue du modèle, c'est-à-dire tout ce qu'il a sous ses
[02:35] c'est-à-dire tout ce qu'il a sous ses
[02:35] c'est-à-dire tout ce qu'il a sous ses yeux à un instant donné. Ça se mesure en
[02:37] yeux à un instant donné. Ça se mesure en
[02:37] yeux à un instant donné. Ça se mesure en token, ça a une taille maximale et tout
[02:40] token, ça a une taille maximale et tout
[02:40] token, ça a une taille maximale et tout ce qui n'y est pas n'existe pas pour
[02:43] ce qui n'y est pas n'existe pas pour
[02:43] ce qui n'y est pas n'existe pas pour lui. Et enfin, un outil. C'est une
[02:45] lui. Et enfin, un outil. C'est une
[02:45] lui. Et enfin, un outil. C'est une fonction que le modèle sait exécuter.
[02:48] fonction que le modèle sait exécuter.
[02:48] fonction que le modèle sait exécuter. Lire un fichier, chercher sur le web,
[02:50] Lire un fichier, chercher sur le web,
[02:50] Lire un fichier, chercher sur le web, lancer un test. Le modèle ne l'exécute
[02:52] lancer un test. Le modèle ne l'exécute
[02:52] lancer un test. Le modèle ne l'exécute jamais lui-même, mais il demande qu'on
[02:55] jamais lui-même, mais il demande qu'on
[02:55] jamais lui-même, mais il demande qu'on l'exécute pour lui. Et le harnais,
[02:58] l'exécute pour lui. Et le harnais,
[02:58] l'exécute pour lui. Et le harnais, c'est exactement le programme qui reçoit
[03:01] c'est exactement le programme qui reçoit
[03:01] c'est exactement le programme qui reçoit cette demande. Partie 1, la boucle vue
[03:04] cette demande. Partie 1, la boucle vue
[03:04] cette demande. Partie 1, la boucle vue depuis le code. Prenons un exemple qu'on
[03:06] depuis le code. Prenons un exemple qu'on
[03:06] depuis le code. Prenons un exemple qu'on va garder jusqu'au bout. Tu demandes à
[03:08] va garder jusqu'au bout. Tu demandes à
[03:08] va garder jusqu'au bout. Tu demandes à un agent de corriger un test qui échoue
[03:11] un agent de corriger un test qui échoue
[03:11] un agent de corriger un test qui échoue sur ton projet. Le modèle reçoit ta
[03:12] sur ton projet. Le modèle reçoit ta
[03:12] sur ton projet. Le modèle reçoit ta demande, il produit du texte. Ce texte
[03:15] demande, il produit du texte. Ce texte
[03:15] demande, il produit du texte. Ce texte dit, en substance, "Je veux lire le
[03:17] dit, en substance, "Je veux lire le
[03:17] dit, en substance, "Je veux lire le fichier test_panier.py."
[03:20] fichier test_panier.py."
[03:20] fichier test_panier.py." Il n'a pas ouvert le fichier. Il a écrit
[03:22] Il n'a pas ouvert le fichier. Il a écrit
[03:22] Il n'a pas ouvert le fichier. Il a écrit qu'il voulait le lire dans un format que
[03:24] qu'il voulait le lire dans un format que
[03:24] qu'il voulait le lire dans un format que le programme autour de lui sait
[03:26] le programme autour de lui sait
[03:26] le programme autour de lui sait interpréter. Quand tu regardes un agent
[03:28] interpréter. Quand tu regardes un agent
[03:28] interpréter. Quand tu regardes un agent travailler,
[03:29] travailler,
[03:29] travailler, tu as l'impression qu'il agit. Il te dit
[03:32] tu as l'impression qu'il agit. Il te dit
[03:32] tu as l'impression qu'il agit. Il te dit qu'il va regarder le fichier et là, le
[03:35] qu'il va regarder le fichier et là, le
[03:35] qu'il va regarder le fichier et là, le fichier s'ouvre. Sauf que ces deux
[03:36] fichier s'ouvre. Sauf que ces deux
[03:36] fichier s'ouvre. Sauf que ces deux événements n'ont aucun lien direct. Le
[03:39] événements n'ont aucun lien direct. Le
[03:39] événements n'ont aucun lien direct. Le modèle a écrit une phrase, un programme
[03:42] modèle a écrit une phrase, un programme
[03:42] modèle a écrit une phrase, un programme l'a lu et a décidé d'ouvrir le fichier.
[03:46] l'a lu et a décidé d'ouvrir le fichier.
[03:46] l'a lu et a décidé d'ouvrir le fichier. À cet instant précis, le modèle a fini
[03:49] À cet instant précis, le modèle a fini
[03:49] À cet instant précis, le modèle a fini son travail. Il n'a aucun moyen de
[03:51] son travail. Il n'a aucun moyen de
[03:51] son travail. Il n'a aucun moyen de continuer de lui-même. Le harnais
[03:53] continuer de lui-même. Le harnais
[03:53] continuer de lui-même. Le harnais reprend la main, exécute, ajoute le
[03:56] reprend la main, exécute, ajoute le
[03:56] reprend la main, exécute, ajoute le contenu du fichier à la liste des
[03:59] contenu du fichier à la liste des
[03:59] contenu du fichier à la liste des messages et rappelle le modèle avec la
[04:02] messages et rappelle le modèle avec la
[04:02] messages et rappelle le modèle avec la liste complète. Ce qu'on va vraiment
[04:04] liste complète. Ce qu'on va vraiment
[04:04] liste complète. Ce qu'on va vraiment regarder ici, c'est comment le harnais
[04:07] regarder ici, c'est comment le harnais
[04:07] regarder ici, c'est comment le harnais sait quoi faire. Il y a un détail qui
[04:10] sait quoi faire. Il y a un détail qui
[04:10] sait quoi faire. Il y a un détail qui n'apparaît jamais sur les schémas et qui
[04:12] n'apparaît jamais sur les schémas et qui
[04:12] n'apparaît jamais sur les schémas et qui pourtant toute la logique du programme.
[04:14] pourtant toute la logique du programme.
[04:14] pourtant toute la logique du programme. Quand le modèle a fini de produire, sa
[04:17] Quand le modèle a fini de produire, sa
[04:17] Quand le modèle a fini de produire, sa réponse revient au harnais avec un petit
[04:20] réponse revient au harnais avec un petit
[04:20] réponse revient au harnais avec un petit drapeau, une raison d'arrêt. Ici, deux
[04:23] drapeau, une raison d'arrêt. Ici, deux
[04:23] drapeau, une raison d'arrêt. Ici, deux valeurs comptent. Soit le modèle s'est
[04:25] valeurs comptent. Soit le modèle s'est
[04:25] valeurs comptent. Soit le modèle s'est arrêté parce qu'il a fini de te parler,
[04:27] arrêté parce qu'il a fini de te parler,
[04:27] arrêté parce qu'il a fini de te parler, soit il s'est arrêté parce qu'il demande
[04:30] soit il s'est arrêté parce qu'il demande
[04:30] soit il s'est arrêté parce qu'il demande un outil. Toute la boucle tient dans ce
[04:33] un outil. Toute la boucle tient dans ce
[04:33] un outil. Toute la boucle tient dans ce test. Si c'est une demande d'outil, on
[04:35] test. Si c'est une demande d'outil, on
[04:35] test. Si c'est une demande d'outil, on exécute et on rappelle, sinon, on te
[04:38] exécute et on rappelle, sinon, on te
[04:38] exécute et on rappelle, sinon, on te rend la réponse et on sort. Et chaque
[04:40] rend la réponse et on sort. Et chaque
[04:40] rend la réponse et on sort. Et chaque demande d'outil arrive avec un
[04:43] demande d'outil arrive avec un
[04:43] demande d'outil arrive avec un identifiant, une étiquette unique. Quand
[04:45] identifiant, une étiquette unique. Quand
[04:45] identifiant, une étiquette unique. Quand le harnais rend le résultat, il le rend
[04:48] le harnais rend le résultat, il le rend
[04:48] le harnais rend le résultat, il le rend avec la même étiquette. C'est ce qui
[04:50] avec la même étiquette. C'est ce qui
[04:50] avec la même étiquette. C'est ce qui permet au modèle, au tour suivant, de
[04:52] permet au modèle, au tour suivant, de
[04:52] permet au modèle, au tour suivant, de savoir que ce contenu de fichier répond
[04:55] savoir que ce contenu de fichier répond
[04:55] savoir que ce contenu de fichier répond à cette demande-là et pas à une autre.
[04:57] à cette demande-là et pas à une autre.
[04:57] à cette demande-là et pas à une autre. Ça a l'air d'un détail, mais c'est ce
[04:59] Ça a l'air d'un détail, mais c'est ce
[04:59] Ça a l'air d'un détail, mais c'est ce qui rend possible la suite. Dans
[05:02] qui rend possible la suite. Dans
[05:02] qui rend possible la suite. Dans l'exemple cité en introduction, l'agent
[05:04] l'exemple cité en introduction, l'agent
[05:04] l'exemple cité en introduction, l'agent a lu trois fichiers, mais il ne l'a pas
[05:07] a lu trois fichiers, mais il ne l'a pas
[05:07] a lu trois fichiers, mais il ne l'a pas fait en trois tours. Un modèle peut
[05:09] fait en trois tours. Un modèle peut
[05:09] fait en trois tours. Un modèle peut demander plusieurs outils dans la même
[05:11] demander plusieurs outils dans la même
[05:11] demander plusieurs outils dans la même réponse. Lire test_panier.py,
[05:14] réponse. Lire test_panier.py,
[05:14] réponse. Lire test_panier.py, lire panier.py, lire la configuration.
[05:18] lire panier.py, lire la configuration.
[05:18] lire panier.py, lire la configuration. Trois demandes, trois identifiants, une
[05:20] Trois demandes, trois identifiants, une
[05:20] Trois demandes, trois identifiants, une seule réponse. Le harnais les voit
[05:23] seule réponse. Le harnais les voit
[05:23] seule réponse. Le harnais les voit arriver ensemble et il a un choix à
[05:25] arriver ensemble et il a un choix à
[05:25] arriver ensemble et il a un choix à faire. Les exécuter l'un après l'autre
[05:29] faire. Les exécuter l'un après l'autre
[05:29] faire. Les exécuter l'un après l'autre ou les lancer en parallèle. Parce que
[05:31] ou les lancer en parallèle. Parce que
[05:31] ou les lancer en parallèle. Parce que pour lire trois fichiers, il n'y a
[05:33] pour lire trois fichiers, il n'y a
[05:33] pour lire trois fichiers, il n'y a aucune raison d'attendre. Puis, il rend
[05:36] aucune raison d'attendre. Puis, il rend
[05:36] aucune raison d'attendre. Puis, il rend les trois résultats dans le même
[05:37] les trois résultats dans le même
[05:37] les trois résultats dans le même message, chacun avec son étiquette, et
[05:41] message, chacun avec son étiquette, et
[05:41] message, chacun avec son étiquette, et rappelle le modèle une seule fois. Ce
[05:43] rappelle le modèle une seule fois. Ce
[05:43] rappelle le modèle une seule fois. Ce choix, c'est le harnais qui le fait et
[05:46] choix, c'est le harnais qui le fait et
[05:46] choix, c'est le harnais qui le fait et pas le modèle. Trois lectures en
[05:48] pas le modèle. Trois lectures en
[05:48] pas le modèle. Trois lectures en parallèle, c'est trois fois moins
[05:49] parallèle, c'est trois fois moins
[05:49] parallèle, c'est trois fois moins d'attente. Mais deux modifications du
[05:52] d'attente. Mais deux modifications du
[05:52] d'attente. Mais deux modifications du même fichier en parallèle et c'est la
[05:54] même fichier en parallèle et c'est la
[05:54] même fichier en parallèle et c'est la catastrophe garantie. Et un bon harnais
[05:57] catastrophe garantie. Et un bon harnais
[05:57] catastrophe garantie. Et un bon harnais sait quels outils peuvent tourner
[05:59] sait quels outils peuvent tourner
[05:59] sait quels outils peuvent tourner ensemble. Reste la question de l'arrêt.
[06:01] ensemble. Reste la question de l'arrêt.
[06:01] ensemble. Reste la question de l'arrêt. Par défaut, c'est le drapeau de tout à
[06:04] Par défaut, c'est le drapeau de tout à
[06:04] Par défaut, c'est le drapeau de tout à l'heure. Le modèle répond sans demander
[06:06] l'heure. Le modèle répond sans demander
[06:06] l'heure. Le modèle répond sans demander d'outils et la boucle se termine. Mais
[06:08] d'outils et la boucle se termine. Mais
[06:08] d'outils et la boucle se termine. Mais rien ne garantit que ça arrive. Un
[06:10] rien ne garantit que ça arrive. Un
[06:10] rien ne garantit que ça arrive. Un modèle peut relire le même fichier six
[06:12] modèle peut relire le même fichier six
[06:12] modèle peut relire le même fichier six fois de suite parce que quelque chose
[06:14] fois de suite parce que quelque chose
[06:14] fois de suite parce que quelque chose dans l'historique l'y pousse. Dans la
[06:16] dans l'historique l'y pousse. Dans la
[06:16] dans l'historique l'y pousse. Dans la vidéo sur la boucle, j'avais posé deux
[06:19] vidéo sur la boucle, j'avais posé deux
[06:19] vidéo sur la boucle, j'avais posé deux garde-fous, le plafond d'itération et
[06:21] garde-fous, le plafond d'itération et
[06:21] garde-fous, le plafond d'itération et l'humain qui valide les actions
[06:23] l'humain qui valide les actions
[06:23] l'humain qui valide les actions sensibles. Côté code, le premier est en
[06:26] sensibles. Côté code, le premier est en
[06:26] sensibles. Côté code, le premier est en fait un regroupement d'une même famille,
[06:29] fait un regroupement d'une même famille,
[06:29] fait un regroupement d'une même famille, un nombre maximum de tours, un budget de
[06:31] un nombre maximum de tours, un budget de
[06:31] un nombre maximum de tours, un budget de token, parfois même une limite de temps.
[06:34] token, parfois même une limite de temps.
[06:34] token, parfois même une limite de temps. Ce sont les seules choses qui
[06:36] Ce sont les seules choses qui
[06:36] Ce sont les seules choses qui garantissent que le programme se termine
[06:38] garantissent que le programme se termine
[06:38] garantissent que le programme se termine un jour. Ça peut paraître comme de la
[06:40] un jour. Ça peut paraître comme de la
[06:40] un jour. Ça peut paraître comme de la prudence excessive, mais c'est la seule
[06:42] prudence excessive, mais c'est la seule
[06:42] prudence excessive, mais c'est la seule chose qui garantit que le programme se
[06:45] chose qui garantit que le programme se
[06:45] chose qui garantit que le programme se termine un jour parce qu'il prend la
[06:47] termine un jour parce qu'il prend la
[06:47] termine un jour parce qu'il prend la forme d'une politique qui est écrite
[06:49] forme d'une politique qui est écrite
[06:49] forme d'une politique qui est écrite dans le harnais, mais que le modèle ne
[06:51] dans le harnais, mais que le modèle ne
[06:51] dans le harnais, mais que le modèle ne voit jamais. Pour chaque outil, le
[06:53] voit jamais. Pour chaque outil, le
[06:53] voit jamais. Pour chaque outil, le harnais sait s'il s'exécute librement ou
[06:57] harnais sait s'il s'exécute librement ou
[06:57] harnais sait s'il s'exécute librement ou s'il doit demander ta confirmation ou
[06:59] s'il doit demander ta confirmation ou
[06:59] s'il doit demander ta confirmation ou encore s'il est interdit. Lire un
[07:02] encore s'il est interdit. Lire un
[07:02] encore s'il est interdit. Lire un fichier, généralement, ça passe tout
[07:04] fichier, généralement, ça passe tout
[07:04] fichier, généralement, ça passe tout seul. Modifier un fichier ou lancer une
[07:06] seul. Modifier un fichier ou lancer une
[07:06] seul. Modifier un fichier ou lancer une commande, généralement, ça demande ta
[07:08] commande, généralement, ça demande ta
[07:08] commande, généralement, ça demande ta confirmation. Mais supprimer un dossier,
[07:11] confirmation. Mais supprimer un dossier,
[07:11] confirmation. Mais supprimer un dossier, ça peut être refusé d'office. Et quand
[07:13] ça peut être refusé d'office. Et quand
[07:13] ça peut être refusé d'office. Et quand tu refuses, le modèle reçoit un résultat
[07:16] tu refuses, le modèle reçoit un résultat
[07:16] tu refuses, le modèle reçoit un résultat d'action qui indique que l'action a été
[07:18] d'action qui indique que l'action a été
[07:18] d'action qui indique que l'action a été refusée, comme s'il avait reçu une
[07:21] refusée, comme s'il avait reçu une
[07:21] refusée, comme s'il avait reçu une erreur. Et du coup, il doit faire avec.
[07:23] erreur. Et du coup, il doit faire avec.
[07:23] erreur. Et du coup, il doit faire avec. Le modèle propose, le harnais tranche et
[07:26] Le modèle propose, le harnais tranche et
[07:26] Le modèle propose, le harnais tranche et le modèle apprend la décision que le
[07:28] le modèle apprend la décision que le
[07:28] le modèle apprend la décision que le tour d'après. Et enfin, le dernier
[07:31] tour d'après. Et enfin, le dernier
[07:31] tour d'après. Et enfin, le dernier élément et c'est celui qui explique le
[07:33] élément et c'est celui qui explique le
[07:33] élément et c'est celui qui explique le mieux l'écart entre deux équipes qui
[07:36] mieux l'écart entre deux équipes qui
[07:36] mieux l'écart entre deux équipes qui utiliseraient le même modèle. Le harnais
[07:38] utiliseraient le même modèle. Le harnais
[07:38] utiliseraient le même modèle. Le harnais n'attend pas que le modèle demande
[07:40] n'attend pas que le modèle demande
[07:40] n'attend pas que le modèle demande quelque chose pour agir. Entre deux
[07:42] quelque chose pour agir. Entre deux
[07:42] quelque chose pour agir. Entre deux appels, il peut exécuter du code à lui.
[07:45] appels, il peut exécuter du code à lui.
[07:45] appels, il peut exécuter du code à lui. Après chaque modification du fichier, il
[07:47] Après chaque modification du fichier, il
[07:47] Après chaque modification du fichier, il relance la vérification du projet et
[07:49] relance la vérification du projet et
[07:49] relance la vérification du projet et ajoute le résultat à la conversation
[07:51] ajoute le résultat à la conversation
[07:51] ajoute le résultat à la conversation sans que le modèle ait demandé quoi que
[07:53] sans que le modèle ait demandé quoi que
[07:53] sans que le modèle ait demandé quoi que ce soit. Avant chaque commande, il
[07:55] ce soit. Avant chaque commande, il
[07:55] ce soit. Avant chaque commande, il vérifie que ça ne touche pas un dossier
[07:57] vérifie que ça ne touche pas un dossier
[07:57] vérifie que ça ne touche pas un dossier protégé. Sur notre exemple, au moment où
[08:00] protégé. Sur notre exemple, au moment où
[08:00] protégé. Sur notre exemple, au moment où le modèle corrige sa ligne sur
[08:02] le modèle corrige sa ligne sur
[08:02] le modèle corrige sa ligne sur panier.py, le harnais relance les tests
[08:05] panier.py, le harnais relance les tests
[08:05] panier.py, le harnais relance les tests tout seul et le modèle découvre au tour
[08:07] tout seul et le modèle découvre au tour
[08:07] tout seul et le modèle découvre au tour suivant si sa correction tient. Pour le
[08:10] suivant si sa correction tient. Pour le
[08:10] suivant si sa correction tient. Pour le modèle, tout ça est invisible. Des
[08:12] modèle, tout ça est invisible. Des
[08:12] modèle, tout ça est invisible. Des résultats arrivent parfois sans qu'il
[08:14] résultats arrivent parfois sans qu'il
[08:14] résultats arrivent parfois sans qu'il les ait demandés. Mais pour le résultat,
[08:16] les ait demandés. Mais pour le résultat,
[08:16] les ait demandés. Mais pour le résultat, c'est énorme. Les erreurs sont attrapées
[08:19] c'est énorme. Les erreurs sont attrapées
[08:19] c'est énorme. Les erreurs sont attrapées au tour plus tôt. Deux harnais avec le
[08:21] au tour plus tôt. Deux harnais avec le
[08:21] au tour plus tôt. Deux harnais avec le même modèle, dont l'un vérifie et
[08:24] même modèle, dont l'un vérifie et
[08:24] même modèle, dont l'un vérifie et l'autre non, ne donnent absolument pas
[08:26] l'autre non, ne donnent absolument pas
[08:26] l'autre non, ne donnent absolument pas le même agent. Donc si on résume, le
[08:29] le même agent. Donc si on résume, le
[08:29] le même agent. Donc si on résume, le harnais lit un drapeau. Il exécute ce
[08:32] harnais lit un drapeau. Il exécute ce
[08:32] harnais lit un drapeau. Il exécute ce qu'on lui demande, parfois plusieurs
[08:34] qu'on lui demande, parfois plusieurs
[08:34] qu'on lui demande, parfois plusieurs choses d'un coup. Il applique ses
[08:36] choses d'un coup. Il applique ses
[08:36] choses d'un coup. Il applique ses propres règles et peut glisser ses
[08:37] propres règles et peut glisser ses
[08:37] propres règles et peut glisser ses propres vérifications entre deux appels.
[08:40] propres vérifications entre deux appels.
[08:40] propres vérifications entre deux appels. Reste qu'on a passé sous silence une
[08:42] Reste qu'on a passé sous silence une
[08:42] Reste qu'on a passé sous silence une grosse partie du sujet. Le modèle a
[08:44] grosse partie du sujet. Le modèle a
[08:44] grosse partie du sujet. Le modèle a demandé à lire un fichier.
[08:46] demandé à lire un fichier.
[08:46] demandé à lire un fichier. Comment savait-il qu'il ? Partie 2, les
[08:50] Comment savait-il qu'il ? Partie 2, les
[08:50] Comment savait-il qu'il ? Partie 2, les outils. Le modèle n'a aucun accès à ton
[08:53] outils. Le modèle n'a aucun accès à ton
[08:53] outils. Le modèle n'a aucun accès à ton code. Il ne peut pas inspecter tes
[08:55] code. Il ne peut pas inspecter tes
[08:55] code. Il ne peut pas inspecter tes fonctions, ni deviner ce que fait ton
[08:57] fonctions, ni deviner ce que fait ton
[08:57] fonctions, ni deviner ce que fait ton programme. Tout ce qu'il sait des outils
[08:58] programme. Tout ce qu'il sait des outils
[08:58] programme. Tout ce qu'il sait des outils disponibles, c'est ce qu'on lui en a
[09:01] disponibles, c'est ce qu'on lui en a
[09:01] disponibles, c'est ce qu'on lui en a écrit. Chaque outil est donc décrit par
[09:04] écrit. Chaque outil est donc décrit par
[09:04] écrit. Chaque outil est donc décrit par trois : un nom, une phrase qui dit à
[09:07] trois : un nom, une phrase qui dit à
[09:07] trois : un nom, une phrase qui dit à quoi il sert et la liste des paramètres
[09:09] quoi il sert et la liste des paramètres
[09:09] quoi il sert et la liste des paramètres avec leur type, obligatoires ou
[09:11] avec leur type, obligatoires ou
[09:11] avec leur type, obligatoires ou facultatifs. Sur notre exemple, le nom,
[09:14] facultatifs. Sur notre exemple, le nom,
[09:14] facultatifs. Sur notre exemple, le nom, c'est "lire fichier", la description,
[09:17] c'est "lire fichier", la description,
[09:17] c'est "lire fichier", la description, c'est "lit le contenu d'un fichier du
[09:19] c'est "lit le contenu d'un fichier du
[09:19] c'est "lit le contenu d'un fichier du projet" et le paramètre, c'est le
[09:22] projet" et le paramètre, c'est le
[09:22] projet" et le paramètre, c'est le chemin. Ces descriptions sont envoyées
[09:24] chemin. Ces descriptions sont envoyées
[09:24] chemin. Ces descriptions sont envoyées au modèle à chaque appel, dans son
[09:26] au modèle à chaque appel, dans son
[09:26] au modèle à chaque appel, dans son contexte, au même titre que ta question.
[09:28] contexte, au même titre que ta question.
[09:28] contexte, au même titre que ta question. 20 outils, 20 descriptions qui repartent
[09:31] 20 outils, 20 descriptions qui repartent
[09:31] 20 outils, 20 descriptions qui repartent à chaque tour. Et la liste de paramètres
[09:33] à chaque tour. Et la liste de paramètres
[09:33] à chaque tour. Et la liste de paramètres sert deux : au modèle, pour savoir quoi
[09:36] sert deux : au modèle, pour savoir quoi
[09:36] sert deux : au modèle, pour savoir quoi remplir, et au harnais, qui vérifie
[09:38] remplir, et au harnais, qui vérifie
[09:38] remplir, et au harnais, qui vérifie chaque demande avant d'exécuter. Si le
[09:41] chaque demande avant d'exécuter. Si le
[09:41] chaque demande avant d'exécuter. Si le chemin manque, alors on exécute pas et
[09:43] chemin manque, alors on exécute pas et
[09:43] chemin manque, alors on exécute pas et on renvoie au modèle ce qui manque. La
[09:45] on renvoie au modèle ce qui manque. La
[09:45] on renvoie au modèle ce qui manque. La description est à la fois le mode
[09:47] description est à la fois le mode
[09:47] description est à la fois le mode d'emploi et le contrat. Et là, on va
[09:50] d'emploi et le contrat. Et là, on va
[09:50] d'emploi et le contrat. Et là, on va toucher à un point assez contre-intuitif
[09:53] toucher à un point assez contre-intuitif
[09:53] toucher à un point assez contre-intuitif qui explique une bonne partie des
[09:55] qui explique une bonne partie des
[09:55] qui explique une bonne partie des comportements qu'on peut trouver
[09:56] comportements qu'on peut trouver
[09:56] comportements qu'on peut trouver bizarres des agents. Une description
[09:59] bizarres des agents. Une description
[09:59] bizarres des agents. Une description d'outil ressemble à de la documentation.
[10:01] d'outil ressemble à de la documentation.
[10:01] d'outil ressemble à de la documentation. On a le réflexe de l'écrire vite, en se
[10:04] On a le réflexe de l'écrire vite, en se
[10:04] On a le réflexe de l'écrire vite, en se disant que le vrai travail est dans le
[10:06] disant que le vrai travail est dans le
[10:06] disant que le vrai travail est dans le code de la fonction. Mais c'est
[10:07] code de la fonction. Mais c'est
[10:07] code de la fonction. Mais c'est l'inverse. Cette phrase est une
[10:09] l'inverse. Cette phrase est une
[10:09] l'inverse. Cette phrase est une instruction lue par le modèle. Et c'est
[10:12] instruction lue par le modèle. Et c'est
[10:12] instruction lue par le modèle. Et c'est sur cette seule base qu'il décide
[10:15] sur cette seule base qu'il décide
[10:15] sur cette seule base qu'il décide d'appeler tel outil plutôt qu'un autre.
[10:17] d'appeler tel outil plutôt qu'un autre.
[10:17] d'appeler tel outil plutôt qu'un autre. Et il ne voit absolument rien d'autre.
[10:19] Et il ne voit absolument rien d'autre.
[10:19] Et il ne voit absolument rien d'autre. Les conséquences, on les voit assez
[10:21] Les conséquences, on les voit assez
[10:21] Les conséquences, on les voit assez vite. Si on a deux outils dont la
[10:23] vite. Si on a deux outils dont la
[10:23] vite. Si on a deux outils dont la description se ressemble, alors le
[10:26] description se ressemble, alors le
[10:26] description se ressemble, alors le modèle peut hésiter entre lequel
[10:28] modèle peut hésiter entre lequel
[10:28] modèle peut hésiter entre lequel appeler. Ou encore, il peut prendre
[10:30] appeler. Ou encore, il peut prendre
[10:30] appeler. Ou encore, il peut prendre systématiquement le mauvais outil. Si la
[10:33] systématiquement le mauvais outil. Si la
[10:33] systématiquement le mauvais outil. Si la description par contre est trop vague,
[10:35] description par contre est trop vague,
[10:35] description par contre est trop vague, il risque de l'appeler dans une
[10:36] il risque de l'appeler dans une
[10:36] il risque de l'appeler dans une situation où elle n'a rien à faire. Une
[10:39] situation où elle n'a rien à faire. Une
[10:39] situation où elle n'a rien à faire. Une description qui oublie une limite, par
[10:41] description qui oublie une limite, par
[10:41] description qui oublie une limite, par exemple que l'outil ne peut lire que des
[10:43] exemple que l'outil ne peut lire que des
[10:43] exemple que l'outil ne peut lire que des fichiers texte, et il peut l'essayer sur
[10:46] fichiers texte, et il peut l'essayer sur
[10:46] fichiers texte, et il peut l'essayer sur une image, encore et encore. Les bonnes
[10:48] une image, encore et encore. Les bonnes
[10:48] une image, encore et encore. Les bonnes descriptions ont d'ailleurs toutes la
[10:50] descriptions ont d'ailleurs toutes la
[10:50] descriptions ont d'ailleurs toutes la même forme. Elles disent à quoi sert
[10:52] même forme. Elles disent à quoi sert
[10:52] même forme. Elles disent à quoi sert l'outil, mais aussi quand ne pas s'en
[10:54] l'outil, mais aussi quand ne pas s'en
[10:54] l'outil, mais aussi quand ne pas s'en servir et quoi préférer à la place. Pour
[10:57] servir et quoi préférer à la place. Pour
[10:57] servir et quoi préférer à la place. Pour chercher un mot dans le projet, utilise
[10:59] chercher un mot dans le projet, utilise
[10:59] chercher un mot dans le projet, utilise l'outil de recherche plutôt que de lire
[11:01] l'outil de recherche plutôt que de lire
[11:01] l'outil de recherche plutôt que de lire les fichiers un par un. Cette phrase,
[11:04] les fichiers un par un. Cette phrase,
[11:04] les fichiers un par un. Cette phrase, écrite dans la description de l'outil de
[11:06] écrite dans la description de l'outil de
[11:06] écrite dans la description de l'outil de lecture, change la façon dont l'agent
[11:09] lecture, change la façon dont l'agent
[11:09] lecture, change la façon dont l'agent explore le projet. C'est pour ça que les
[11:11] explore le projet. C'est pour ça que les
[11:11] explore le projet. C'est pour ça que les personnes qui construisent les agents
[11:13] personnes qui construisent les agents
[11:13] personnes qui construisent les agents passent un temps infini sur la
[11:15] passent un temps infini sur la
[11:15] passent un temps infini sur la description de ces outils, et pas le
[11:18] description de ces outils, et pas le
[11:18] description de ces outils, et pas le code de ces outils, qui est pour le coup
[11:20] code de ces outils, qui est pour le coup
[11:20] code de ces outils, qui est pour le coup souvent trivial. Et cela a une
[11:22] souvent trivial. Et cela a une
[11:22] souvent trivial. Et cela a une conséquence directe. Puisque chaque
[11:24] conséquence directe. Puisque chaque
[11:24] conséquence directe. Puisque chaque description occupe du contexte et pèse
[11:27] description occupe du contexte et pèse
[11:27] description occupe du contexte et pèse dans la décision, en ajouter ne rend pas
[11:29] dans la décision, en ajouter ne rend pas
[11:29] dans la décision, en ajouter ne rend pas l'agent plus capable. Passé une certaine
[11:31] l'agent plus capable. Passé une certaine
[11:31] l'agent plus capable. Passé une certaine quantité, ça le rend pire. Avec 50
[11:34] quantité, ça le rend pire. Avec 50
[11:34] quantité, ça le rend pire. Avec 50 outils sous les yeux, dont plusieurs se
[11:36] outils sous les yeux, dont plusieurs se
[11:36] outils sous les yeux, dont plusieurs se ressemblent, le modèle choisit moins
[11:38] ressemblent, le modèle choisit moins
[11:38] ressemblent, le modèle choisit moins bien. Les arnés récents ne montrent donc
[11:41] bien. Les arnés récents ne montrent donc
[11:41] bien. Les arnés récents ne montrent donc qu'un petit nombre d'outils et laissent
[11:43] qu'un petit nombre d'outils et laissent
[11:43] qu'un petit nombre d'outils et laissent le modèle chercher les autres à la
[11:45] le modèle chercher les autres à la
[11:45] le modèle chercher les autres à la demande, au moyen d'un outil dont le
[11:47] demande, au moyen d'un outil dont le
[11:47] demande, au moyen d'un outil dont le seul rôle est de décrire les outils
[11:49] seul rôle est de décrire les outils
[11:49] seul rôle est de décrire les outils disponibles sur un sujet. Le modèle a
[11:52] disponibles sur un sujet. Le modèle a
[11:52] disponibles sur un sujet. Le modèle a accès immédiatement à moins de
[11:54] accès immédiatement à moins de
[11:54] accès immédiatement à moins de descriptions, mais celles-ci sont mieux
[11:56] descriptions, mais celles-ci sont mieux
[11:56] descriptions, mais celles-ci sont mieux choisies. Passons maintenant à ce qui
[11:57] choisies. Passons maintenant à ce qui
[11:57] choisies. Passons maintenant à ce qui arrive tout le temps. Le fichier
[11:59] arrive tout le temps. Le fichier
[11:59] arrive tout le temps. Le fichier n'existe pas, une erreur est renvoyée,
[12:01] n'existe pas, une erreur est renvoyée,
[12:01] n'existe pas, une erreur est renvoyée, ou encore le service ne répond pas. Dans
[12:03] ou encore le service ne répond pas. Dans
[12:03] ou encore le service ne répond pas. Dans la vidéo sur la boucle, on avait déjà vu
[12:06] la vidéo sur la boucle, on avait déjà vu
[12:06] la vidéo sur la boucle, on avait déjà vu ce principe. L'erreur n'arrête pas le
[12:08] ce principe. L'erreur n'arrête pas le
[12:08] ce principe. L'erreur n'arrête pas le programme. Elle revient au modèle comme
[12:10] programme. Elle revient au modèle comme
[12:10] programme. Elle revient au modèle comme un résultat ordinaire. Fichier
[12:12] un résultat ordinaire. Fichier
[12:12] un résultat ordinaire. Fichier introuvable, test panier.py. Le modèle
[12:14] introuvable, test panier.py. Le modèle
[12:14] introuvable, test panier.py. Le modèle lit ça au tour suivant. Ce que je
[12:16] lit ça au tour suivant. Ce que je
[12:16] lit ça au tour suivant. Ce que je n'avais pas indiqué alors, c'est que le
[12:18] n'avais pas indiqué alors, c'est que le
[12:18] n'avais pas indiqué alors, c'est que le résultat brut n'était jamais renvoyé tel
[12:21] résultat brut n'était jamais renvoyé tel
[12:21] résultat brut n'était jamais renvoyé tel quel. Le harnais le retravaille avant de
[12:24] quel. Le harnais le retravaille avant de
[12:24] quel. Le harnais le retravaille avant de le renvoyer au modèle. Il le tronque par
[12:26] le renvoyer au modèle. Il le tronque par
[12:26] le renvoyer au modèle. Il le tronque par exemple parce qu'une commande de test
[12:28] exemple parce qu'une commande de test
[12:28] exemple parce qu'une commande de test peut renvoyer des milliers de lignes et
[12:30] peut renvoyer des milliers de lignes et
[12:30] peut renvoyer des milliers de lignes et les rendre en entier, c'est noyer le
[12:33] les rendre en entier, c'est noyer le
[12:33] les rendre en entier, c'est noyer le modèle pour une vingtaine de tours. Le
[12:35] modèle pour une vingtaine de tours. Le
[12:35] modèle pour une vingtaine de tours. Le harnais garde le début et la fin. Là où
[12:37] harnais garde le début et la fin. Là où
[12:37] harnais garde le début et la fin. Là où se trouvent en général l'erreur et le
[12:40] se trouvent en général l'erreur et le
[12:40] se trouvent en général l'erreur et le bilan. Il signale au milieu que des
[12:42] bilan. Il signale au milieu que des
[12:42] bilan. Il signale au milieu que des lignes ont été coupées. Il le met aussi
[12:44] lignes ont été coupées. Il le met aussi
[12:44] lignes ont été coupées. Il le met aussi en forme. Par exemple, un fichier rendu
[12:46] en forme. Par exemple, un fichier rendu
[12:46] en forme. Par exemple, un fichier rendu avec ses numéros de ligne permet au
[12:48] avec ses numéros de ligne permet au
[12:48] avec ses numéros de ligne permet au modèle ensuite de dire "Remplace la
[12:50] modèle ensuite de dire "Remplace la
[12:50] modèle ensuite de dire "Remplace la ligne 42." Sans numéro, il doit recopier
[12:53] ligne 42." Sans numéro, il doit recopier
[12:53] ligne 42." Sans numéro, il doit recopier le passage en entier et il a plus de
[12:56] le passage en entier et il a plus de
[12:56] le passage en entier et il a plus de risque de se tromper. Une commande qui
[12:58] risque de se tromper. Une commande qui
[12:58] risque de se tromper. Une commande qui ne répond pas est tuée au bout d'un
[13:00] ne répond pas est tuée au bout d'un
[13:00] ne répond pas est tuée au bout d'un certain délai. Et c'est ce délai dépassé
[13:02] certain délai. Et c'est ce délai dépassé
[13:02] certain délai. Et c'est ce délai dépassé qui est rendu au modèle au lieu d'avoir
[13:05] qui est rendu au modèle au lieu d'avoir
[13:05] qui est rendu au modèle au lieu d'avoir un agent qui serait figé pour toujours.
[13:07] un agent qui serait figé pour toujours.
[13:07] un agent qui serait figé pour toujours. Le modèle ne se trompe pas moins
[13:09] Le modèle ne se trompe pas moins
[13:09] Le modèle ne se trompe pas moins qu'avant, mais le harnais lui rend ses
[13:11] qu'avant, mais le harnais lui rend ses
[13:11] qu'avant, mais le harnais lui rend ses erreurs qui lui permettent de mieux
[13:13] erreurs qui lui permettent de mieux
[13:13] erreurs qui lui permettent de mieux corriger. Mais par contre, si chaque
[13:15] corriger. Mais par contre, si chaque
[13:15] corriger. Mais par contre, si chaque agent décrit ses outils à sa façon,
[13:17] agent décrit ses outils à sa façon,
[13:17] agent décrit ses outils à sa façon, chaque équipe réécrit indéfiniment les
[13:20] chaque équipe réécrit indéfiniment les
[13:20] chaque équipe réécrit indéfiniment les mêmes connecteurs vers les mêmes
[13:22] mêmes connecteurs vers les mêmes
[13:22] mêmes connecteurs vers les mêmes services. D'où l'idée d'un format
[13:24] services. D'où l'idée d'un format
[13:24] services. D'où l'idée d'un format commun. Un serveur expose ses outils
[13:27] commun. Un serveur expose ses outils
[13:27] commun. Un serveur expose ses outils avec leur description et n'importe quel
[13:29] avec leur description et n'importe quel
[13:29] avec leur description et n'importe quel agent sait les lire sans qu'aucune
[13:31] agent sait les lire sans qu'aucune
[13:31] agent sait les lire sans qu'aucune personne ait à écrire de code
[13:33] personne ait à écrire de code
[13:33] personne ait à écrire de code spécifique. La description ne vit plus
[13:35] spécifique. La description ne vit plus
[13:35] spécifique. La description ne vit plus dans l'agent. Elle vit à côté de
[13:37] dans l'agent. Elle vit à côté de
[13:37] dans l'agent. Elle vit à côté de l'outil. Mais ça ne change rien à la
[13:39] l'outil. Mais ça ne change rien à la
[13:39] l'outil. Mais ça ne change rien à la mécanique. Le modèle lui reçoit toujours
[13:42] mécanique. Le modèle lui reçoit toujours
[13:42] mécanique. Le modèle lui reçoit toujours un nom et une phrase de description et
[13:44] un nom et une phrase de description et
[13:44] un nom et une phrase de description et il décide sur cette base. Mais ça change
[13:46] il décide sur cette base. Mais ça change
[13:46] il décide sur cette base. Mais ça change par contre qui écrit ces phrases. Et
[13:49] par contre qui écrit ces phrases. Et
[13:49] par contre qui écrit ces phrases. Et quand tu branches un serveur d'outils,
[13:51] quand tu branches un serveur d'outils,
[13:51] quand tu branches un serveur d'outils, tu importes ces descriptions dans ton
[13:53] tu importes ces descriptions dans ton
[13:53] tu importes ces descriptions dans ton contexte écrites par quelqu'un d'autre
[13:56] contexte écrites par quelqu'un d'autre
[13:56] contexte écrites par quelqu'un d'autre avec ses défauts. Et on retombe sur le
[13:58] avec ses défauts. Et on retombe sur le
[13:58] avec ses défauts. Et on retombe sur le problème qu'on avait déjà évoqué tout à
[14:00] problème qu'on avait déjà évoqué tout à
[14:00] problème qu'on avait déjà évoqué tout à l'heure, c'est-à-dire celui où on a trop
[14:03] l'heure, c'est-à-dire celui où on a trop
[14:03] l'heure, c'est-à-dire celui où on a trop d'outils. En résumé, pour le modèle, un
[14:06] d'outils. En résumé, pour le modèle, un
[14:06] d'outils. En résumé, pour le modèle, un outil se réduit à un nom et une phrase.
[14:10] outil se réduit à un nom et une phrase.
[14:10] outil se réduit à un nom et une phrase. Cette phrase, c'est ce qui décide de
[14:13] Cette phrase, c'est ce qui décide de
[14:13] Cette phrase, c'est ce qui décide de tout et le harnais retravaille le
[14:16] tout et le harnais retravaille le
[14:16] tout et le harnais retravaille le résultat avant de l'envoyer au modèle.
[14:19] résultat avant de l'envoyer au modèle.
[14:19] résultat avant de l'envoyer au modèle. Mais maintenant, on va aborder le
[14:20] Mais maintenant, on va aborder le
[14:20] Mais maintenant, on va aborder le dernier élément, celui qui limite tous
[14:23] dernier élément, celui qui limite tous
[14:23] dernier élément, celui qui limite tous les agents, peu importe le modèle
[14:26] les agents, peu importe le modèle
[14:26] les agents, peu importe le modèle utilisé. Partie 3, le contexte. On
[14:28] utilisé. Partie 3, le contexte. On
[14:28] utilisé. Partie 3, le contexte. On imagine que la conversation commence par
[14:30] imagine que la conversation commence par
[14:30] imagine que la conversation commence par ta demande, mais dans un agent, ta
[14:33] ta demande, mais dans un agent, ta
[14:33] ta demande, mais dans un agent, ta demande, c'est ce qui arrive en dernier.
[14:35] demande, c'est ce qui arrive en dernier.
[14:35] demande, c'est ce qui arrive en dernier. Avant elle, le harnais a déjà assemblé
[14:38] Avant elle, le harnais a déjà assemblé
[14:38] Avant elle, le harnais a déjà assemblé plein de choses. Un texte d'instruction
[14:40] plein de choses. Un texte d'instruction
[14:40] plein de choses. Un texte d'instruction qu'il a écrit lui-même et que tu ne vois
[14:42] qu'il a écrit lui-même et que tu ne vois
[14:42] qu'il a écrit lui-même et que tu ne vois jamais. Qui est l'agent, comment il doit
[14:44] jamais. Qui est l'agent, comment il doit
[14:44] jamais. Qui est l'agent, comment il doit se comporter, dans quelle forme à
[14:46] se comporter, dans quelle forme à
[14:46] se comporter, dans quelle forme à répondre, ce qu'il ne doit jamais faire.
[14:48] répondre, ce qu'il ne doit jamais faire.
[14:48] répondre, ce qu'il ne doit jamais faire. Il y a aussi des informations sur
[14:50] Il y a aussi des informations sur
[14:50] Il y a aussi des informations sur l'environnement, comme la date du jour,
[14:52] l'environnement, comme la date du jour,
[14:52] l'environnement, comme la date du jour, le système, le dossier dans lequel il
[14:54] le système, le dossier dans lequel il
[14:54] le système, le dossier dans lequel il travaille, les consignes aussi du
[14:55] travaille, les consignes aussi du
[14:55] travaille, les consignes aussi du projet, quand il en trouve sur le
[14:57] projet, quand il en trouve sur le
[14:57] projet, quand il en trouve sur le disque. Beaucoup de harnais cherchent un
[15:00] disque. Beaucoup de harnais cherchent un
[15:00] disque. Beaucoup de harnais cherchent un fichier de convention à la racine et il
[15:02] fichier de convention à la racine et il
[15:02] fichier de convention à la racine et il le recopie tel quel dans le contexte.
[15:05] le recopie tel quel dans le contexte.
[15:05] le recopie tel quel dans le contexte. Puis, on a les descriptions des outils
[15:07] Puis, on a les descriptions des outils
[15:07] Puis, on a les descriptions des outils et seulement après arrive ta phrase. Ça
[15:09] et seulement après arrive ta phrase. Ça
[15:09] et seulement après arrive ta phrase. Ça fait déjà quelques milliers de tokens
[15:11] fait déjà quelques milliers de tokens
[15:11] fait déjà quelques milliers de tokens que tu n'as pas écrit et que le modèle
[15:13] que tu n'as pas écrit et que le modèle
[15:13] que tu n'as pas écrit et que le modèle lit avant ta demande. C'est là que vient
[15:15] lit avant ta demande. C'est là que vient
[15:15] lit avant ta demande. C'est là que vient une grande partie de la personnalité
[15:16] une grande partie de la personnalité
[15:16] une grande partie de la personnalité d'un agent et de ses règles. Deux
[15:18] d'un agent et de ses règles. Deux
[15:18] d'un agent et de ses règles. Deux harnais, avec le même modèle, mais des
[15:20] harnais, avec le même modèle, mais des
[15:20] harnais, avec le même modèle, mais des conditions de départ différentes, ne
[15:23] conditions de départ différentes, ne
[15:23] conditions de départ différentes, ne donnent absolument pas le même agent. Et
[15:25] donnent absolument pas le même agent. Et
[15:25] donnent absolument pas le même agent. Et cet ordre que je t'ai indiqué n'est pas
[15:27] cet ordre que je t'ai indiqué n'est pas
[15:27] cet ordre que je t'ai indiqué n'est pas laissé au hasard. D'abord, on indique ce
[15:29] laissé au hasard. D'abord, on indique ce
[15:29] laissé au hasard. D'abord, on indique ce qui ne change pas d'un tour à l'autre,
[15:31] qui ne change pas d'un tour à l'autre,
[15:31] qui ne change pas d'un tour à l'autre, c'est-à-dire les instructions, les
[15:33] c'est-à-dire les instructions, les
[15:33] c'est-à-dire les instructions, les outils. Et à la fin, on indique ce qui
[15:36] outils. Et à la fin, on indique ce qui
[15:36] outils. Et à la fin, on indique ce qui bouge, c'est-à-dire l'historique. Les
[15:38] bouge, c'est-à-dire l'historique. Les
[15:38] bouge, c'est-à-dire l'historique. Les fournisseurs savent réutiliser le début
[15:40] fournisseurs savent réutiliser le début
[15:40] fournisseurs savent réutiliser le début d'une requête identique à la précédente.
[15:43] d'une requête identique à la précédente.
[15:43] d'une requête identique à la précédente. Et un harnais qui respecte cet ordre
[15:45] Et un harnais qui respecte cet ordre
[15:45] Et un harnais qui respecte cet ordre coûte moins cher et répond plus vite.
[15:47] coûte moins cher et répond plus vite.
[15:47] coûte moins cher et répond plus vite. Maintenant, si on revient à la boucle, à
[15:49] Maintenant, si on revient à la boucle, à
[15:49] Maintenant, si on revient à la boucle, à chaque tour, on renvoie au modèle
[15:51] chaque tour, on renvoie au modèle
[15:51] chaque tour, on renvoie au modèle l'historique complet, c'est-à-dire le
[15:53] l'historique complet, c'est-à-dire le
[15:53] l'historique complet, c'est-à-dire le socle de départ, ta demande, chaque
[15:56] socle de départ, ta demande, chaque
[15:56] socle de départ, ta demande, chaque appel qu'il a fait et chaque résultat
[15:58] appel qu'il a fait et chaque résultat
[15:58] appel qu'il a fait et chaque résultat qu'on lui a rendu. Ce contenu ne fait
[16:00] qu'on lui a rendu. Ce contenu ne fait
[16:00] qu'on lui a rendu. Ce contenu ne fait que grandir et il ne rétrécit jamais
[16:02] que grandir et il ne rétrécit jamais
[16:02] que grandir et il ne rétrécit jamais tout seul. Le fichier qui a été lu au
[16:04] tout seul. Le fichier qui a été lu au
[16:04] tout seul. Le fichier qui a été lu au tour 3 sera de nouveau lu au tour 20. La
[16:08] tour 3 sera de nouveau lu au tour 20. La
[16:08] tour 3 sera de nouveau lu au tour 20. La sortie des tests, même tronquée, elle
[16:10] sortie des tests, même tronquée, elle
[16:10] sortie des tests, même tronquée, elle sera toujours là aussi, y compris la
[16:12] sera toujours là aussi, y compris la
[16:12] sera toujours là aussi, y compris la partie qui n'a servi à rien. Un agent
[16:14] partie qui n'a servi à rien. Un agent
[16:14] partie qui n'a servi à rien. Un agent qui travaille longtemps se retrouve donc
[16:16] qui travaille longtemps se retrouve donc
[16:16] qui travaille longtemps se retrouve donc avec un historique qui occupe la
[16:19] avec un historique qui occupe la
[16:19] avec un historique qui occupe la majorité de son espace. Et quand la
[16:21] majorité de son espace. Et quand la
[16:21] majorité de son espace. Et quand la place vient à manquer, soit l'appel
[16:23] place vient à manquer, soit l'appel
[16:23] place vient à manquer, soit l'appel échoue, soit le début de la conversation
[16:25] échoue, soit le début de la conversation
[16:25] échoue, soit le début de la conversation est coupé et ta consigne d'origine
[16:27] est coupé et ta consigne d'origine
[16:27] est coupé et ta consigne d'origine disparaît sans que personne ne te le
[16:29] disparaît sans que personne ne te le
[16:29] disparaît sans que personne ne te le signale. C'est cette ressource, la
[16:31] signale. C'est cette ressource, la
[16:31] signale. C'est cette ressource, la taille du contexte, qui se raréfie le
[16:34] taille du contexte, qui se raréfie le
[16:34] taille du contexte, qui se raréfie le plus rapidement. Donc pour maintenir ce
[16:35] plus rapidement. Donc pour maintenir ce
[16:35] plus rapidement. Donc pour maintenir ce contexte le c'est rare, on utilise trois
[16:38] contexte le c'est rare, on utilise trois
[16:38] contexte le c'est rare, on utilise trois stratégies. La première, ça consiste à
[16:41] stratégies. La première, ça consiste à
[16:41] stratégies. La première, ça consiste à résumer. C'est-à-dire que quand
[16:42] résumer. C'est-à-dire que quand
[16:42] résumer. C'est-à-dire que quand l'historique dépasse un certain seuil,
[16:45] l'historique dépasse un certain seuil,
[16:45] l'historique dépasse un certain seuil, le harnais demande au modèle un résumé
[16:47] le harnais demande au modèle un résumé
[16:47] le harnais demande au modèle un résumé de ce qui a été fait. Il repart avec ce
[16:49] de ce qui a été fait. Il repart avec ce
[16:49] de ce qui a été fait. Il repart avec ce résumé plutôt qu'avec ses messages
[16:51] résumé plutôt qu'avec ses messages
[16:51] résumé plutôt qu'avec ses messages détaillés. Ça permet de garder le fil
[16:53] détaillés. Ça permet de garder le fil
[16:53] détaillés. Ça permet de garder le fil mais en perdant du détail. Et ce qui a
[16:55] mais en perdant du détail. Et ce qui a
[16:55] mais en perdant du détail. Et ce qui a été résumé ne revient jamais. Les
[16:58] été résumé ne revient jamais. Les
[16:58] été résumé ne revient jamais. Les harnais élaborés gardent les derniers
[17:00] harnais élaborés gardent les derniers
[17:00] harnais élaborés gardent les derniers tours intacts et résument les tours les
[17:03] tours intacts et résument les tours les
[17:03] tours intacts et résument les tours les plus anciens pour que le modèle ne perde
[17:05] plus anciens pour que le modèle ne perde
[17:05] plus anciens pour que le modèle ne perde pas ce qu'il était en train de faire. La
[17:07] pas ce qu'il était en train de faire. La
[17:07] pas ce qu'il était en train de faire. La seconde stratégie consiste à ne pas
[17:10] seconde stratégie consiste à ne pas
[17:10] seconde stratégie consiste à ne pas mettre de choses dans le contexte du
[17:12] mettre de choses dans le contexte du
[17:12] mettre de choses dans le contexte du tout. L'agent écrit ses notes, ses
[17:14] tout. L'agent écrit ses notes, ses
[17:14] tout. L'agent écrit ses notes, ses résultats intermédiaires, son plan dans
[17:16] résultats intermédiaires, son plan dans
[17:16] résultats intermédiaires, son plan dans des fichiers et il les relit quand il en
[17:18] des fichiers et il les relit quand il en
[17:18] des fichiers et il les relit quand il en a besoin avec un outil comme n'importe
[17:20] a besoin avec un outil comme n'importe
[17:20] a besoin avec un outil comme n'importe quel autre contenu. Le contexte
[17:22] quel autre contenu. Le contexte
[17:22] quel autre contenu. Le contexte redevient un plan de travail où l'on
[17:25] redevient un plan de travail où l'on
[17:25] redevient un plan de travail où l'on pose ce dont on se sert maintenant au
[17:27] pose ce dont on se sert maintenant au
[17:27] pose ce dont on se sert maintenant au lieu d'être un journal de tout ce qui
[17:30] lieu d'être un journal de tout ce qui
[17:30] lieu d'être un journal de tout ce qui s'est passé. La troisième stratégie,
[17:32] s'est passé. La troisième stratégie,
[17:32] s'est passé. La troisième stratégie, c'est le sous-agent. Dans la vidéo sur
[17:33] c'est le sous-agent. Dans la vidéo sur
[17:33] c'est le sous-agent. Dans la vidéo sur la boucle, je l'avais présenté comme un
[17:36] la boucle, je l'avais présenté comme un
[17:36] la boucle, je l'avais présenté comme un garde-fou. Un sous-agent, c'est la même
[17:38] garde-fou. Un sous-agent, c'est la même
[17:38] garde-fou. Un sous-agent, c'est la même boucle lancée une deuxième fois avec une
[17:41] boucle lancée une deuxième fois avec une
[17:41] boucle lancée une deuxième fois avec une liste de messages vides et sa propre
[17:43] liste de messages vides et sa propre
[17:43] liste de messages vides et sa propre consigne. Il lit ses 20 fichiers, fait
[17:46] consigne. Il lit ses 20 fichiers, fait
[17:46] consigne. Il lit ses 20 fichiers, fait ses 10 tours et la seule chose qui
[17:48] ses 10 tours et la seule chose qui
[17:48] ses 10 tours et la seule chose qui remonte dans la boucle principale, c'est
[17:50] remonte dans la boucle principale, c'est
[17:50] remonte dans la boucle principale, c'est son message final rendu comme un
[17:52] son message final rendu comme un
[17:52] son message final rendu comme un résultat d'outil en quelques lignes
[17:54] résultat d'outil en quelques lignes
[17:54] résultat d'outil en quelques lignes seulement. Le sous-agent est d'abord un
[17:56] seulement. Le sous-agent est d'abord un
[17:56] seulement. Le sous-agent est d'abord un outil de gestion du contexte et le
[17:58] outil de gestion du contexte et le
[17:58] outil de gestion du contexte et le découpage de la tâche, ça vient un peu
[18:00] découpage de la tâche, ça vient un peu
[18:00] découpage de la tâche, ça vient un peu en bonus. Mais au final, ces trois
[18:02] en bonus. Mais au final, ces trois
[18:02] en bonus. Mais au final, ces trois approches disent la même chose. Décider
[18:05] approches disent la même chose. Décider
[18:05] approches disent la même chose. Décider ce qui rentre dans le contexte, c'est un
[18:08] ce qui rentre dans le contexte, c'est un
[18:08] ce qui rentre dans le contexte, c'est un travail d'ingénierie à part entière. Les
[18:10] travail d'ingénierie à part entière. Les
[18:10] travail d'ingénierie à part entière. Les fenêtres de contexte ont énormément
[18:13] fenêtres de contexte ont énormément
[18:13] fenêtres de contexte ont énormément grandi en 3 ans. Mais cette question-là
[18:16] grandi en 3 ans. Mais cette question-là
[18:16] grandi en 3 ans. Mais cette question-là n'a pour autant pas disparu. Et ce qu'on
[18:18] n'a pour autant pas disparu. Et ce qu'on
[18:18] n'a pour autant pas disparu. Et ce qu'on vient de voir explique trois
[18:20] vient de voir explique trois
[18:20] vient de voir explique trois comportements que tu as sûrement déjà
[18:22] comportements que tu as sûrement déjà
[18:22] comportements que tu as sûrement déjà rencontré. Un agent qui oublie ta
[18:24] rencontré. Un agent qui oublie ta
[18:24] rencontré. Un agent qui oublie ta consigne du début après 20 minutes ne
[18:27] consigne du début après 20 minutes ne
[18:27] consigne du début après 20 minutes ne t'a pas désobéi. Cette consigne est
[18:29] t'a pas désobéi. Cette consigne est
[18:29] t'a pas désobéi. Cette consigne est probablement sortie du contexte où elle
[18:32] probablement sortie du contexte où elle
[18:32] probablement sortie du contexte où elle est noyée sous 15000 tokens de sortie
[18:34] est noyée sous 15000 tokens de sortie
[18:34] est noyée sous 15000 tokens de sortie d'outils qui, du point de vue du modèle,
[18:37] d'outils qui, du point de vue du modèle,
[18:37] d'outils qui, du point de vue du modèle, sont tout autant importantes que ta
[18:39] sont tout autant importantes que ta
[18:39] sont tout autant importantes que ta première consigne du début. Un agent qui
[18:41] première consigne du début. Un agent qui
[18:41] première consigne du début. Un agent qui tourne en rond sur la même action a
[18:43] tourne en rond sur la même action a
[18:43] tourne en rond sur la même action a souvent dans son historique la trace de
[18:46] souvent dans son historique la trace de
[18:46] souvent dans son historique la trace de tentatives précédentes qui ressemblent
[18:48] tentatives précédentes qui ressemblent
[18:48] tentatives précédentes qui ressemblent trop à la situation présente. Il refait
[18:51] trop à la situation présente. Il refait
[18:51] trop à la situation présente. Il refait ce qu'il voit avoir été fait. Et un
[18:53] ce qu'il voit avoir été fait. Et un
[18:53] ce qu'il voit avoir été fait. Et un agent qui devient plus bête au fil d'une
[18:56] agent qui devient plus bête au fil d'une
[18:56] agent qui devient plus bête au fil d'une session ne s'est pas dégradé. Son
[18:58] session ne s'est pas dégradé. Son
[18:58] session ne s'est pas dégradé. Son contexte s'est encombré et le signal
[19:01] contexte s'est encombré et le signal
[19:01] contexte s'est encombré et le signal utile s'y est noyé. Le point commun de
[19:03] utile s'y est noyé. Le point commun de
[19:03] utile s'y est noyé. Le point commun de ces trois cas, c'est qu'ils se corrigent
[19:05] ces trois cas, c'est qu'ils se corrigent
[19:05] ces trois cas, c'est qu'ils se corrigent grâce au harnais. Mais changer de
[19:07] grâce au harnais. Mais changer de
[19:07] grâce au harnais. Mais changer de modèle, ça ne les fait pas disparaître.
[19:10] modèle, ça ne les fait pas disparaître.
[19:10] modèle, ça ne les fait pas disparaître. En une phrase, le contexte, ce n'est pas
[19:12] En une phrase, le contexte, ce n'est pas
[19:12] En une phrase, le contexte, ce n'est pas un journal, mais c'est un plan de
[19:14] un journal, mais c'est un plan de
[19:14] un journal, mais c'est un plan de travail et tout ce qu'on y laisse
[19:16] travail et tout ce qu'on y laisse
[19:16] travail et tout ce qu'on y laisse traîner, bah ça coûte. Récapitulons en
[19:19] traîner, bah ça coûte. Récapitulons en
[19:19] traîner, bah ça coûte. Récapitulons en trois phrases. La boucle, vue du code,
[19:21] trois phrases. La boucle, vue du code,
[19:21] trois phrases. La boucle, vue du code, c'est un drapeau qu'on lit, des demandes
[19:23] c'est un drapeau qu'on lit, des demandes
[19:23] c'est un drapeau qu'on lit, des demandes qu'on exécute, parfois plusieurs à la
[19:25] qu'on exécute, parfois plusieurs à la
[19:25] qu'on exécute, parfois plusieurs à la fois, une politique de permission que le
[19:28] fois, une politique de permission que le
[19:28] fois, une politique de permission que le modèle ne voit pas et des vérifications
[19:30] modèle ne voit pas et des vérifications
[19:30] modèle ne voit pas et des vérifications glissées entre deux appels. Les outils
[19:32] glissées entre deux appels. Les outils
[19:32] glissées entre deux appels. Les outils n'existent pour le modèle qu'à travers
[19:34] n'existent pour le modèle qu'à travers
[19:34] n'existent pour le modèle qu'à travers leur description, ce qui en fait du
[19:36] leur description, ce qui en fait du
[19:36] leur description, ce qui en fait du prompt et non de la documentation et ce
[19:38] prompt et non de la documentation et ce
[19:38] prompt et non de la documentation et ce qui revient des outils est taillé et mis
[19:41] qui revient des outils est taillé et mis
[19:41] qui revient des outils est taillé et mis en forme par le harnais avant d'être
[19:43] en forme par le harnais avant d'être
[19:43] en forme par le harnais avant d'être envoyé en résultat pour le modèle. Et
[19:45] envoyé en résultat pour le modèle. Et
[19:45] envoyé en résultat pour le modèle. Et enfin, le contexte commence avant même
[19:47] enfin, le contexte commence avant même
[19:47] enfin, le contexte commence avant même ta première phrase. Il grossit à chaque
[19:50] ta première phrase. Il grossit à chaque
[19:50] ta première phrase. Il grossit à chaque tour et il est tenu au travers de
[19:52] tour et il est tenu au travers de
[19:52] tour et il est tenu au travers de différentes stratégies que sont le
[19:54] différentes stratégies que sont le
[19:54] différentes stratégies que sont le résumé, l'écriture dans des fichiers ou
[19:56] résumé, l'écriture dans des fichiers ou
[19:56] résumé, l'écriture dans des fichiers ou encore par des sous-agents qui
[19:58] encore par des sous-agents qui
[19:58] encore par des sous-agents qui encombrent leur propre contexte et ne
[20:00] encombrent leur propre contexte et ne
[20:00] encombrent leur propre contexte et ne renvoient que le résultat. Quand un
[20:02] renvoient que le résultat. Quand un
[20:02] renvoient que le résultat. Quand un agent te déçoit, le réflexe souvent,
[20:04] agent te déçoit, le réflexe souvent,
[20:04] agent te déçoit, le réflexe souvent, c'est de changer de modèle. Mais dans la
[20:06] c'est de changer de modèle. Mais dans la
[20:06] c'est de changer de modèle. Mais dans la plupart des cas, la raison de l'échec se
[20:08] plupart des cas, la raison de l'échec se
[20:08] plupart des cas, la raison de l'échec se trouve dans les quelques lignes autour
[20:10] trouve dans les quelques lignes autour
[20:10] trouve dans les quelques lignes autour du modèle. Si tu veux voir ça de près,
[20:12] du modèle. Si tu veux voir ça de près,
[20:12] du modèle. Si tu veux voir ça de près, prends un agent open source minimal. Il
[20:15] prends un agent open source minimal. Il
[20:15] prends un agent open source minimal. Il en existe qui tiennent en quelques
[20:16] en existe qui tiennent en quelques
[20:16] en existe qui tiennent en quelques centaines de lignes et ouvre sa fonction
[20:19] centaines de lignes et ouvre sa fonction
[20:19] centaines de lignes et ouvre sa fonction principale. Tu retrouveras le test sur
[20:21] principale. Tu retrouveras le test sur
[20:21] principale. Tu retrouveras le test sur les drapeaux d'arrêt et la boucle
[20:23] les drapeaux d'arrêt et la boucle
[20:23] les drapeaux d'arrêt et la boucle souvent en beaucoup moins de code que ce
[20:25] souvent en beaucoup moins de code que ce
[20:25] souvent en beaucoup moins de code que ce que tu n'aurais imaginé. Et si tu veux
[20:27] que tu n'aurais imaginé. Et si tu veux
[20:27] que tu n'aurais imaginé. Et si tu veux prolonger ce sujet par écrit, je
[20:29] prolonger ce sujet par écrit, je
[20:29] prolonger ce sujet par écrit, je reprends chaque sujet dans une
[20:31] reprends chaque sujet dans une
[20:31] reprends chaque sujet dans une newsletter "Il y a décodé". Tu y
[20:33] newsletter "Il y a décodé". Tu y
[20:33] newsletter "Il y a décodé". Tu y retrouveras les définitions, un résumé
[20:36] retrouveras les définitions, un résumé
[20:36] retrouveras les définitions, un résumé de ce qu'on a dit ici en vidéo et
[20:38] de ce qu'on a dit ici en vidéo et
[20:38] de ce qu'on a dit ici en vidéo et d'autres informations d'actualité ainsi
[20:40] d'autres informations d'actualité ainsi
[20:40] d'autres informations d'actualité ainsi qu'un petit exercice technique. Le lien
[20:43] qu'un petit exercice technique. Le lien
[20:43] qu'un petit exercice technique. Le lien est en description. Maintenant, dis-moi
[20:46] est en description. Maintenant, dis-moi
[20:46] est en description. Maintenant, dis-moi en commentaire ce qui t'a le plus : que
[20:48] en commentaire ce qui t'a le plus : que
[20:48] en commentaire ce qui t'a le plus : que la description d'un outil compte autant
[20:51] la description d'un outil compte autant
[20:51] la description d'un outil compte autant que son code, que le harnais lance ses
[20:53] que son code, que le harnais lance ses
[20:53] que son code, que le harnais lance ses propres vérifications sans que le modèle
[20:55] propres vérifications sans que le modèle
[20:55] propres vérifications sans que le modèle ne le sache ou encore qu'un sous-agent
[20:58] ne le sache ou encore qu'un sous-agent
[20:58] ne le sache ou encore qu'un sous-agent serve d'abord à protéger le contexte. Ça
[21:02] serve d'abord à protéger le contexte. Ça
[21:02] serve d'abord à protéger le contexte. Ça m'aide à savoir ce qui mériterait une
[21:04] m'aide à savoir ce qui mériterait une
[21:04] m'aide à savoir ce qui mériterait une vidéo dédiée. Et enfin, si tu as
[21:06] vidéo dédiée. Et enfin, si tu as
[21:06] vidéo dédiée. Et enfin, si tu as apprécié cette vidéo, mets un pouce pour
[21:09] apprécié cette vidéo, mets un pouce pour
[21:09] apprécié cette vidéo, mets un pouce pour le référencement et abonne-toi à Projet
[21:12] le référencement et abonne-toi à Projet
[21:12] le référencement et abonne-toi à Projet IA
