# Transcript — « Building a Better AI Agent (Harness Engineering 2.0) »

- **Source** : Rajistics - data science, AI, and machine learning
- **URL** : https://www.youtube.com/watch?v=R-qby2FFJ88
- **Durée** : 45:22
- **Date** : 2026-11-29
- **Moteur** : sous-titres YouTube
- **Segments** : 5139

---

[00:01] Vous êtes prêts à créer de meilleurs
[00:01] Vous êtes prêts à créer de meilleurs agents ?
[00:02] Êtes-vous prêt à former de meilleurs agents ?
[00:02] Êtes-vous prêt à former de meilleurs agents ? Entrons dans le vif du sujet, voici mon
[00:02] agents ?
[00:02] agents ? Plongeons dans le vif du sujet, voici
[00:04] Entrons dans le vif du sujet, voici mon
[00:04] Entrons dans le vif du sujet, voici mon approche d'ingénierie pour exploiter
[00:04] Plongeons dans le vif du sujet, voici
[00:04] Plongeons dans le vif du sujet, voici mon ingénierie de harnais 2.0.
[00:06] approche d'ingénierie pour exploiter
[00:06] approche d'ingénierie pour exploiter ) 2.0.
[00:07] mon ingénierie de harnais 2.0.
[00:07] mon ingénierie de harnais 2.0. Nous allons commencer par voir pourquoi
[00:08] ) 2.0.
[00:08] ) 2.0. Commençons par expliquer pourquoi les liaisons sont importantes,
[00:09] Nous allons commencer par voir pourquoi
[00:09] Nous allons commencer par voir pourquoi les harnais sont importants, ce qu'ils
[00:10] Commençons par expliquer pourquoi les liaisons sont importantes,
[00:10] Commençons par expliquer pourquoi les liaisons sont importantes, ce qu'ils sont et comment ils
[00:11] les harnais sont importants, ce qu'ils
[00:11] les harnais sont importants, ce qu'ils sont, et comment ils évoluent à mesure
[00:12] ce qu'ils sont et comment ils
[00:12] ce qu'ils sont et comment ils évoluer et se développer en s'améliorant
[00:14] sont, et comment ils évoluent à mesure
[00:14] sont, et comment ils évoluent à mesure que les modèles s'améliorent.
[00:14] évoluer et se développer en s'améliorant
[00:14] évoluer et se développer en s'améliorant modèles.
[00:17] que les modèles s'améliorent.
[00:17] que les modèles s'améliorent. Mon objectif aujourd'hui est de vous
[00:19] Mon objectif aujourd'hui est de vous
[00:19] Mon objectif aujourd'hui est de vous donner des conseils pratiques sur la
[00:19] Aujourd'hui, je veux te donner beaucoup
[00:19] Aujourd'hui, je veux te donner beaucoup conseils pratiques de conception
[00:21] donner des conseils pratiques sur la
[00:21] donner des conseils pratiques sur la conception d'un harnais et de tout
[00:21] conseils pratiques de conception
[00:21] conseils pratiques de conception le harnais et tout ce qui l'entoure
[00:23] conception d'un harnais et de tout
[00:23] conception d'un harnais et de tout l'environnement autour d'un agent pour
[00:23] le harnais et tout ce qui l'entoure
[00:23] le harnais et tout ce qui l'entoure agent pour obtenir le meilleur prix de sa part
[00:25] l'environnement autour d'un agent pour
[00:25] l'environnement autour d'un agent pour en tirer de meilleures performances.
[00:26] agent pour obtenir le meilleur prix de sa part
[00:26] agent pour obtenir le meilleur prix de sa part productivité.
[00:28] productivité.
[00:28] productivité. Pour ce faire, nous allons diviser la conversation en
[00:28] en tirer de meilleures performances.
[00:28] en tirer de meilleures performances. Pour ce faire, nous allons diviser cela
[00:30] Pour ce faire, nous allons diviser cela
[00:30] Pour ce faire, nous allons diviser cela en six parties différentes.
[00:30] Pour ce faire, nous allons diviser la conversation en
[00:30] Pour ce faire, nous allons diviser la conversation en six parties. Nous parlerons du sanglage.
[00:32] en six parties différentes.
[00:32] en six parties différentes. Nous parlerons du harnais, des outils
[00:33] six parties. Nous parlerons du sanglage.
[00:33] six parties. Nous parlerons du sanglage. , les outils qu'elle utilise,
[00:34] Nous parlerons du harnais, des outils
[00:34] Nous parlerons du harnais, des outils qu'il utilise, du rôle du contexte, des
[00:35] qu'il utilise, du rôle du contexte, des
[00:35] qu'il utilise, du rôle du contexte, des compétences, de la mémoire, tout ce qui
[00:35] , les outils qu'elle utilise,
[00:35] , les outils qu'elle utilise, le rôle du contexte, des compétences, de la mémoire et de tout le reste
[00:37] compétences, de la mémoire, tout ce qui
[00:37] compétences, de la mémoire, tout ce qui est important.
[00:38] le rôle du contexte, des compétences, de la mémoire et de tout le reste
[00:38] le rôle du contexte, des compétences, de la mémoire et de tout le reste autre. Nous aborderons peut-être la question de l'utilisation.
[00:39] est important.
[00:39] est important. Peut-être utiliserons-nous différents
[00:40] autre. Nous aborderons peut-être la question de l'utilisation.
[00:40] autre. Nous aborderons peut-être la question de l'utilisation. différents modèles utilisant
[00:40] Peut-être utiliserons-nous différents
[00:40] Peut-être utiliserons-nous différents modèles avec le routage de modèles.
[00:41] différents modèles utilisant
[00:41] différents modèles utilisant routage. Nous allons aborder un sujet important.
[00:42] modèles avec le routage de modèles.
[00:42] modèles avec le routage de modèles. Nous aborderons un sujet majeur
[00:43] routage. Nous allons aborder un sujet important.
[00:43] routage. Nous allons aborder un sujet important. un sujet contemporain : la projection des résultats,
[00:44] Nous aborderons un sujet majeur
[00:44] Nous aborderons un sujet majeur aujourd'hui, l'ingénierie des résultats
[00:45] aujourd'hui, l'ingénierie des résultats
[00:45] aujourd'hui, l'ingénierie des résultats , en pensant aux objectifs, aux
[00:46] un sujet contemporain : la projection des résultats,
[00:46] un sujet contemporain : la projection des résultats, en tenant compte des objectifs, des vérifications et de l'arrêt
[00:47] , en pensant aux objectifs, aux
[00:47] , en pensant aux objectifs, aux vérifications et aux arrêts.
[00:48] en tenant compte des objectifs, des vérifications et de l'arrêt
[00:48] en tenant compte des objectifs, des vérifications et de l'arrêt processus.
[00:50] processus.
[00:50] processus. Passons un peu de temps sur les agents multiples et "
[00:50] vérifications et aux arrêts.
[00:50] vérifications et aux arrêts. Nous passerons un peu de temps sur les
[00:52] Nous passerons un peu de temps sur les
[00:52] Nous passerons un peu de temps sur les multi-agents et les essaims, puis nous
[00:52] Passons un peu de temps sur les agents multiples et "
[00:52] Passons un peu de temps sur les agents multiples et " « essaims », et nous terminerons par le développement personnel.
[00:53] multi-agents et les essaims, puis nous
[00:53] multi-agents et les essaims, puis nous terminerons par les harnais auto-
[00:54] terminerons par les harnais auto-
[00:54] terminerons par les harnais auto- évolutifs.
[00:54] « essaims », et nous terminerons par le développement personnel.
[00:54] « essaims », et nous terminerons par le développement personnel. sangles.
[00:55] évolutifs.
[00:55] évolutifs. Ces présentations vont vite. Vous les
[00:56] sangles.
[00:56] sangles. Ces conversations seront rapides. Vous regardez.
[00:58] Ces présentations vont vite. Vous les
[00:58] Ces présentations vont vite. Vous les regardez sur YouTube. Vous pouvez
[00:59] Ces conversations seront rapides. Vous regardez.
[00:59] Ces conversations seront rapides. Vous regardez. les trouver sur YouTube.
[01:00] les trouver sur YouTube.
[01:00] les trouver sur YouTube. On peut toujours revenir en arrière, mais je
[01:00] regardez sur YouTube. Vous pouvez
[01:00] regardez sur YouTube. Vous pouvez toujours naviguer, mais je vais
[01:02] toujours naviguer, mais je vais
[01:02] toujours naviguer, mais je vais parcourir le contenu rapidement tout en
[01:02] On peut toujours revenir en arrière, mais je
[01:02] On peut toujours revenir en arrière, mais je Je vais rapidement passer en revue le contenu pour que vous puissiez tous
[01:04] parcourir le contenu rapidement tout en
[01:04] parcourir le contenu rapidement tout en m'assurant que vous comprenez bien.
[01:05] Je vais rapidement passer en revue le contenu pour que vous puissiez tous
[01:05] Je vais rapidement passer en revue le contenu pour que vous puissiez tous compris.
[01:06] m'assurant que vous comprenez bien.
[01:06] m'assurant que vous comprenez bien. Pour commencer, regardez ceci.
[01:07] compris.
[01:07] compris. Pour commencer, regardez ceci.
[01:10] Pour commencer, regardez ceci.
[01:10] Pour commencer, regardez ceci. Juste un moteur Toyota ordinaire.
[01:10] Pour commencer, regardez ceci.
[01:10] Pour commencer, regardez ceci. Moteur Toyota standard.
[01:14] Juste un moteur Toyota ordinaire.
[01:14] Juste un moteur Toyota ordinaire. Nous pouvons prendre ce moteur Toyota et
[01:16] Nous pouvons prendre ce moteur Toyota et
[01:16] Nous pouvons prendre ce moteur Toyota et le mettre dans une voiture très
[01:16] Nous pouvons prendre ce moteur Toyota et
[01:16] Nous pouvons prendre ce moteur Toyota et Installez-le dans une voiture normale, c'est bien.
[01:18] le mettre dans une voiture très
[01:18] le mettre dans une voiture très raisonnable, une bonne voiture familiale
[01:19] Installez-le dans une voiture normale, c'est bien.
[01:19] Installez-le dans une voiture normale, c'est bien. voiture familiale.
[01:20] raisonnable, une bonne voiture familiale
[01:20] raisonnable, une bonne voiture familiale .
[01:21] voiture familiale.
[01:21] voiture familiale. Certains d'entre vous pensent peut-être : « Vous savez quoi ? »
[01:21] .
[01:21] . Certains d'entre vous pourraient se dire
[01:23] Certains d'entre vous pourraient se dire
[01:23] Certains d'entre vous pourraient se dire : "Vous savez quoi ?""Je veux conduire
[01:23] Certains d'entre vous pensent peut-être : « Vous savez quoi ? »
[01:23] Certains d'entre vous pensent peut-être : « Vous savez quoi ? » « Je veux conduire autre chose. » «Je veux quelque chose.»
[01:24] : "Vous savez quoi ?""Je veux conduire
[01:24] : "Vous savez quoi ?""Je veux conduire quelque chose de différent.""Je veux
[01:25] quelque chose de différent.""Je veux
[01:25] quelque chose de différent.""Je veux quelque chose d'un peu plus sportif."
[01:26] « Je veux conduire autre chose. » «Je veux quelque chose.»
[01:26] « Je veux conduire autre chose. » «Je veux quelque chose.» plus sportif. Eh bien, le même moteur
[01:27] quelque chose d'un peu plus sportif."
[01:27] quelque chose d'un peu plus sportif." Eh bien, ce même moteur, vous pourriez
[01:28] plus sportif. Eh bien, le même moteur
[01:28] plus sportif. Eh bien, le même moteur peut être installé dans un petit SUV
[01:29] Eh bien, ce même moteur, vous pourriez
[01:29] Eh bien, ce même moteur, vous pourriez le mettre dans un petit SUV.
[01:30] peut être installé dans un petit SUV
[01:30] peut être installé dans un petit SUV .
[01:31] .
[01:31] . Mais devinez quoi ? Peut-être êtes-vous un peu
[01:31] le mettre dans un petit SUV.
[01:31] le mettre dans un petit SUV. Mais devinez quoi ? Peut-être que vous
[01:33] Mais devinez quoi ? Peut-être que vous
[01:33] Mais devinez quoi ? Peut-être que vous commencez à perdre vos cheveux, que vous
[01:34] Mais devinez quoi ? Peut-être êtes-vous un peu
[01:34] Mais devinez quoi ? Peut-être êtes-vous un peu Tu commences à te dégarnir, tu es un peu vieux. Et vous pensez : «
[01:35] commencez à perdre vos cheveux, que vous
[01:35] commencez à perdre vos cheveux, que vous vieillissez un peu. Vous vous dites : "
[01:36] Tu commences à te dégarnir, tu es un peu vieux. Et vous pensez : «
[01:36] Tu commences à te dégarnir, tu es un peu vieux. Et vous pensez : « « J'ai besoin d'une voiture rapide. » Bien,
[01:36] vieillissez un peu. Vous vous dites : "
[01:36] vieillissez un peu. Vous vous dites : " J'ai besoin d'une voiture rapide."
[01:38] J'ai besoin d'une voiture rapide."
[01:38] J'ai besoin d'une voiture rapide." Eh bien, devinez quoi ?
[01:39] « J'ai besoin d'une voiture rapide. » Bien,
[01:39] « J'ai besoin d'une voiture rapide. » Bien, Devinez quoi? Le même moteur peut
[01:40] Eh bien, devinez quoi ?
[01:40] Eh bien, devinez quoi ? Ce même moteur peut propulser cela.
[01:41] Devinez quoi? Le même moteur peut
[01:41] Devinez quoi? Le même moteur peut fournir.
[01:44] Ce même moteur peut propulser cela.
[01:44] Ce même moteur peut propulser cela. C'est la puissance d'un moteur, et c'est
[01:46] C'est la puissance d'un moteur, et c'est
[01:46] C'est la puissance d'un moteur, et c'est la même chose avec les modèles
[01:47] Voici la puissance du moteur, et ainsi de suite.
[01:47] Voici la puissance du moteur, et ainsi de suite. Les modèles d'aujourd'hui.
[01:48] la même chose avec les modèles
[01:48] la même chose avec les modèles d'aujourd'hui.
[01:49] Les modèles d'aujourd'hui.
[01:49] Les modèles d'aujourd'hui. Les modèles que nous avons sont exceptionnels.
[01:50] d'aujourd'hui.
[01:50] d'aujourd'hui. Les modèles dont nous disposons sont
[01:51] Les modèles dont nous disposons sont
[01:51] Les modèles dont nous disposons sont incroyables.
[01:52] incroyables.
[01:53] incroyables. Mais le harnais autour d'eux aide à
[01:53] Les modèles que nous avons sont exceptionnels.
[01:53] Les modèles que nous avons sont exceptionnels. Mais leur attacher une sangle aide
[01:55] Mais le harnais autour d'eux aide à
[01:55] Mais le harnais autour d'eux aide à contrôler la façon dont nous les
[01:55] Mais leur attacher une sangle aide
[01:55] Mais leur attacher une sangle aide contrôler leur utilisation, et nous
[01:57] contrôler la façon dont nous les
[01:57] contrôler la façon dont nous les utilisons, dans de nombreux
[01:57] contrôler leur utilisation, et nous
[01:57] contrôler leur utilisation, et nous nous pouvons les utiliser dans de nombreux cas
[01:58] utilisons, dans de nombreux
[01:58] utilisons, dans de nombreux environnements différents.
[01:59] nous pouvons les utiliser dans de nombreux cas
[01:59] nous pouvons les utiliser dans de nombreux cas environnements.
[02:00] environnements différents.
[02:00] environnements différents. Traditionnellement, nous sommes habitués
[02:01] environnements.
[02:01] environnements. Traditionnellement, nous sommes habitués aux agents pour
[02:02] Traditionnellement, nous sommes habitués
[02:02] Traditionnellement, nous sommes habitués aux agents de codage, à notre expérience
[02:03] Traditionnellement, nous sommes habitués aux agents pour
[02:03] Traditionnellement, nous sommes habitués aux agents pour le codage, comme dans l'expérience avec Claude Code.
[02:04] aux agents de codage, à notre expérience
[02:04] aux agents de codage, à notre expérience de type Claude code. Mais vous pouvez
[02:06] le codage, comme dans l'expérience avec Claude Code.
[02:07] le codage, comme dans l'expérience avec Claude Code. Mais vous pouvez prendre un modèle avec le même «
[02:07] de type Claude code. Mais vous pouvez
[02:07] de type Claude code. Mais vous pouvez prendre le modèle avec le même cerveau
[02:09] Mais vous pouvez prendre un modèle avec le même «
[02:09] Mais vous pouvez prendre un modèle avec le même « « cerveau » et appliquez-le aux autres
[02:09] prendre le modèle avec le même cerveau
[02:09] prendre le modèle avec le même cerveau et l'utiliser pour d'autres applications
[02:11] « cerveau » et appliquez-le aux autres
[02:11] « cerveau » et appliquez-le aux autres tâches. Il pourrait s'agir d'exploration de données ou
[02:12] et l'utiliser pour d'autres applications
[02:12] et l'utiliser pour d'autres applications . Cela pourrait être de l'ingénierie de
[02:13] tâches. Il pourrait s'agir d'exploration de données ou
[02:13] tâches. Il pourrait s'agir d'exploration de données ou créer une application pour entrer sur le marché
[02:13] . Cela pourrait être de l'ingénierie de
[02:13] . Cela pourrait être de l'ingénierie de données, ou peut-être construisez-vous
[02:14] données, ou peut-être construisez-vous
[02:14] données, ou peut-être construisez-vous une application de mise sur le marché.
[02:15] créer une application pour entrer sur le marché
[02:15] créer une application pour entrer sur le marché . Qui sait quelles folies tu
[02:16] une application de mise sur le marché.
[02:16] une application de mise sur le marché. Qui sait quelles choses folles vous
[02:17] Qui sait quelles choses folles vous
[02:17] Qui sait quelles choses folles vous pouvez construire.
[02:17] . Qui sait quelles folies tu
[02:17] . Qui sait quelles folies tu vous pouvez créer. Je veux te montrer,
[02:18] pouvez construire.
[02:18] pouvez construire. Mais je veux vous montrer comment vous
[02:19] vous pouvez créer. Je veux te montrer,
[02:19] vous pouvez créer. Je veux te montrer, comment augmenter significativement la capacité
[02:20] Mais je veux vous montrer comment vous
[02:20] Mais je veux vous montrer comment vous pouvez étendre considérablement la
[02:21] pouvez étendre considérablement la
[02:21] pouvez étendre considérablement la puissance de ce modèle.
[02:22] comment augmenter significativement la capacité
[02:22] comment augmenter significativement la capacité de ce modèle.
[02:23] puissance de ce modèle.
[02:23] puissance de ce modèle. La raison pour laquelle vous faites cela
[02:24] de ce modèle.
[02:24] de ce modèle. Et la raison pour laquelle vous faites cela est que
[02:25] La raison pour laquelle vous faites cela
[02:25] La raison pour laquelle vous faites cela est que si vous construisez un excellent
[02:27] Et la raison pour laquelle vous faites cela est que
[02:27] Et la raison pour laquelle vous faites cela est que car si vous créez un très bon
[02:27] est que si vous construisez un excellent
[02:27] est que si vous construisez un excellent environnement de test, comme nous allons
[02:29] car si vous créez un très bon
[02:29] car si vous créez un très bon harnais, comme dans ce cas, et
[02:30] environnement de test, comme nous allons
[02:30] environnement de test, comme nous allons le voir ici avec un ensemble de données
[02:31] harnais, comme dans ce cas, et
[02:31] harnais, comme dans ce cas, et il s'agit d'un ensemble de données hospitalières, puis en construisant
[02:32] le voir ici avec un ensemble de données
[02:32] le voir ici avec un ensemble de données hospitalières, ils ont réussi, en
[02:33] il s'agit d'un ensemble de données hospitalières, puis en construisant
[02:33] il s'agit d'un ensemble de données hospitalières, puis en construisant votre cadre et quelques petites retouches
[02:34] hospitalières, ils ont réussi, en
[02:34] hospitalières, ils ont réussi, en construisant leur propre environnement
[02:35] votre cadre et quelques petites retouches
[02:35] votre cadre et quelques petites retouches modèle, ils ont pu surpasser le merveilleux
[02:36] construisant leur propre environnement
[02:36] construisant leur propre environnement et en affinant légèrement le modèle, à
[02:38] modèle, ils ont pu surpasser le merveilleux
[02:38] modèle, ils ont pu surpasser le merveilleux développements d'OpenAI en laboratoire, uniquement
[02:38] et en affinant légèrement le modèle, à
[02:38] et en affinant légèrement le modèle, à surpasser les excellents travaux
[02:40] surpasser les excellents travaux
[02:40] surpasser les excellents travaux d'OpenAI en laboratoire, simplement en
[02:40] développements d'OpenAI en laboratoire, uniquement
[02:40] développements d'OpenAI en laboratoire, uniquement grâce à la possibilité d'utiliser le cadre,
[02:42] d'OpenAI en laboratoire, simplement en
[02:42] d'OpenAI en laboratoire, simplement en utilisant un environnement capable de
[02:42] grâce à la possibilité d'utiliser le cadre,
[02:42] grâce à la possibilité d'utiliser le cadre, pour tirer le meilleur parti de vos modèles
[02:44] utilisant un environnement capable de
[02:44] utilisant un environnement capable de tirer le meilleur parti de vos modèles
[02:44] pour tirer le meilleur parti de vos modèles
[02:44] pour tirer le meilleur parti de vos modèles aujourd'hui.
[02:46] tirer le meilleur parti de vos modèles
[02:46] tirer le meilleur parti de vos modèles actuels.
[02:47] actuels.
[02:47] actuels. Nous avons un atelier ici. Je vais
[02:47] aujourd'hui.
[02:47] aujourd'hui. Nous avons maintenant un atelier ici. Je vais me manquer.
[02:49] Nous avons un atelier ici. Je vais
[02:49] Nous avons un atelier ici. Je vais passer l'atelier. Si vous voulez
[02:49] Nous avons maintenant un atelier ici. Je vais me manquer.
[02:49] Nous avons maintenant un atelier ici. Je vais me manquer. atelier. Mais si vous voulez essayer
[02:51] passer l'atelier. Si vous voulez
[02:51] passer l'atelier. Si vous voulez pratiquer, n'hésitez pas à vous lancer.
[02:52] atelier. Mais si vous voulez essayer
[02:52] atelier. Mais si vous voulez essayer En pratique, essayez-le.
[02:54] En pratique, essayez-le.
[02:54] En pratique, essayez-le. Il n'y a pas de meilleure façon d'apprendre. Mon
[02:54] pratiquer, n'hésitez pas à vous lancer.
[02:54] pratiquer, n'hésitez pas à vous lancer. Il n'y a pas de meilleur moyen
[02:55] Il n'y a pas de meilleur moyen
[02:55] Il n'y a pas de meilleur moyen d'apprendre.
[02:56] d'apprendre.
[02:56] d'apprendre. Ma voix vous abandonnera dans une
[02:56] Il n'y a pas de meilleure façon d'apprendre. Mon
[02:56] Il n'y a pas de meilleure façon d'apprendre. Mon La voix vous quittera dans une demi-heure, et vous
[02:57] Ma voix vous abandonnera dans une
[02:57] Ma voix vous abandonnera dans une demi-heure et vous ne vous souviendrez
[02:58] La voix vous quittera dans une demi-heure, et vous
[02:58] La voix vous quittera dans une demi-heure, et vous Vous ne vous souviendrez de rien de ce que vous avez entendu ici.
[02:59] demi-heure et vous ne vous souviendrez
[02:59] demi-heure et vous ne vous souviendrez plus de rien de ce que je dis à ce sujet
[03:00] plus de rien de ce que je dis à ce sujet
[03:00] plus de rien de ce que je dis à ce sujet .
[03:01] Vous ne vous souviendrez de rien de ce que vous avez entendu ici.
[03:01] Vous ne vous souviendrez de rien de ce que vous avez entendu ici. . Quand on parle de cadres, on parle souvent de cadres.
[03:01] .
[03:01] . Lorsque nous parlons d'environnements de
[03:03] Lorsque nous parlons d'environnements de
[03:03] Lorsque nous parlons d'environnements de test, les fournisseurs de modèles vous
[03:03] . Quand on parle de cadres, on parle souvent de cadres.
[03:03] . Quand on parle de cadres, on parle souvent de cadres. Vous entendrez ce qui suit de la part des développeurs de modèles : «
[03:04] test, les fournisseurs de modèles vous
[03:04] test, les fournisseurs de modèles vous diront souvent : « Voici notre
[03:05] Vous entendrez ce qui suit de la part des développeurs de modèles : «
[03:05] Vous entendrez ce qui suit de la part des développeurs de modèles : « Salut, voici notre framework, notre code Claude ou
[03:06] diront souvent : « Voici notre
[03:06] diront souvent : « Voici notre environnement, notre Claude code ou
[03:07] environnement, notre Claude code ou
[03:07] environnement, notre Claude code ou notre solution de codage ».
[03:07] Salut, voici notre framework, notre code Claude ou
[03:07] Salut, voici notre framework, notre code Claude ou « Notre codage. » Ce sont de superbes cadres. Ils
[03:09] notre solution de codage ».
[03:09] notre solution de codage ». Ce sont d'excellents environnements. Ils
[03:10] « Notre codage. » Ce sont de superbes cadres. Ils
[03:10] « Notre codage. » Ce sont de superbes cadres. Ils les utiliser pour leurs tests.
[03:10] Ce sont d'excellents environnements. Ils
[03:10] Ce sont d'excellents environnements. Ils les utilisent pour leurs tests.
[03:12] les utiliser pour leurs tests.
[03:12] les utiliser pour leurs tests. Ils sont parfaits pour ça
[03:12] les utilisent pour leurs tests.
[03:12] les utilisent pour leurs tests. Ils sont parfaits pour des tâches
[03:13] Ils sont parfaits pour des tâches
[03:13] Ils sont parfaits pour des tâches quotidiennes de ce type.
[03:14] Ils sont parfaits pour ça
[03:14] Ils sont parfaits pour ça Les tâches quotidiennes.
[03:19] Cependant, ce que je veux vous montrer,
[03:19] Cependant, ce que je veux vous montrer, c'est que différents environnements
[03:20] Mais je veux vous montrer que différent
[03:20] Mais je veux vous montrer que différent Les cadres peuvent avoir différents effets.
[03:21] c'est que différents environnements
[03:21] c'est que différents environnements peuvent avoir des impacts différents.
[03:23] Les cadres peuvent avoir différents effets.
[03:23] Les cadres peuvent avoir différents effets. Voici comment nous procédons : nous organisons un atelier ici.
[03:24] peuvent avoir des impacts différents.
[03:24] peuvent avoir des impacts différents. Pour ce faire, nous organisons un
[03:25] Pour ce faire, nous organisons un
[03:25] Pour ce faire, nous organisons un atelier où nous testons trois
[03:26] Voici comment nous procédons : nous organisons un atelier ici.
[03:26] Voici comment nous procédons : nous organisons un atelier ici. , où nous testons trois cadres différents et
[03:26] atelier où nous testons trois
[03:26] atelier où nous testons trois environnements différents pour en
[03:28] , où nous testons trois cadres différents et
[03:28] , où nous testons trois cadres différents et Examinons les résultats.
[03:28] environnements différents pour en
[03:28] environnements différents pour en observer les effets.
[03:30] observer les effets.
[03:30] observer les effets. Nous garderons la même tâche et le même
[03:31] Examinons les résultats.
[03:31] Examinons les résultats. Nous laisserons la même tâche, nous laisserons
[03:34] Nous laisserons la même tâche, nous laisserons
[03:34] Nous laisserons la même tâche, nous laisserons Le même modèle, donc toutes les conditions sont égales.
[03:34] Nous garderons la même tâche et le même
[03:34] Nous garderons la même tâche et le même modèle, afin que tout reste constant. La
[03:37] Le même modèle, donc toutes les conditions sont égales.
[03:37] Le même modèle, donc toutes les conditions sont égales. La seule chose que nous changeons, c'est le cadre lui-même. ET
[03:37] modèle, afin que tout reste constant. La
[03:37] modèle, afin que tout reste constant. La seule chose que nous changeons est
[03:38] seule chose que nous changeons est
[03:38] seule chose que nous changeons est l'environnement utilisé.
[03:40] La seule chose que nous changeons, c'est le cadre lui-même. ET
[03:40] La seule chose que nous changeons, c'est le cadre lui-même. ET quand nous le faisons — et vous devriez essayer
[03:40] l'environnement utilisé.
[03:40] l'environnement utilisé. En faisant cela, et vous devriez essayer
[03:42] En faisant cela, et vous devriez essayer
[03:42] En faisant cela, et vous devriez essayer vous-même si ce n'est pas déjà fait avec
[03:42] quand nous le faisons — et vous devriez essayer
[03:42] quand nous le faisons — et vous devriez essayer Essayez par vous-même si vous ne l'avez pas encore fait avec
[03:43] vous-même si ce n'est pas déjà fait avec
[03:44] vous-même si ce n'est pas déjà fait avec quelques environnements différents, je
[03:44] Essayez par vous-même si vous ne l'avez pas encore fait avec
[03:44] Essayez par vous-même si vous ne l'avez pas encore fait avec J'essaie quelques cadres différents
[03:45] quelques environnements différents, je
[03:45] quelques environnements différents, je l'ai testé avec Open Hands.
[03:46] J'essaie quelques cadres différents
[03:46] J'essaie quelques cadres différents Mains ouvertes. Une des choses qui ouvrent
[03:48] l'ai testé avec Open Hands.
[03:48] l'ai testé avec Open Hands. L'une des choses qu'Open Hands fait dans
[03:48] Mains ouvertes. Une des choses qui ouvrent
[03:48] Mains ouvertes. Une des choses qui ouvrent Dans ce cas précis, les mains agissent ainsi.
[03:49] L'une des choses qu'Open Hands fait dans
[03:49] L'une des choses qu'Open Hands fait dans ce cas, c'est de combiner trois
[03:50] Dans ce cas précis, les mains agissent ainsi.
[03:50] Dans ce cas précis, les mains agissent ainsi. combiner trois équipes différentes en même temps
[03:51] ce cas, c'est de combiner trois
[03:51] ce cas, c'est de combiner trois commandes différentes en une seule fois
[03:53] commandes différentes en une seule fois
[03:53] commandes différentes en une seule fois .
[03:53] combiner trois équipes différentes en même temps
[03:53] combiner trois équipes différentes en même temps .
[03:54] .
[03:54] . D'autres frameworks fonctionnent différemment. OpenCode dans
[03:54] .
[03:54] . D'autres environnements fonctionnent
[03:56] D'autres environnements fonctionnent
[03:56] D'autres environnements fonctionnent différemment. Pour cette tâche
[03:57] D'autres frameworks fonctionnent différemment. OpenCode dans
[03:57] D'autres frameworks fonctionnent différemment. OpenCode dans Pour cette tâche en particulier, il a tout fait.
[03:57] différemment. Pour cette tâche
[03:57] différemment. Pour cette tâche spécifique, Open Code a fini par
[03:58] spécifique, Open Code a fini par
[03:58] spécifique, Open Code a fini par exécuter les opérations les unes après
[03:59] Pour cette tâche en particulier, il a tout fait.
[03:59] Pour cette tâche en particulier, il a tout fait. successivement.
[03:59] exécuter les opérations les unes après
[03:59] exécuter les opérations les unes après les autres.
[04:01] successivement.
[04:01] successivement. Et lorsque nous l'avons exécuté sur Pi,
[04:01] les autres.
[04:01] les autres. Et lorsque nous l'avons fait passer par
[04:02] Et lorsque nous l'avons exécuté sur Pi,
[04:02] Et lorsque nous l'avons exécuté sur Pi, Dans le cadre populaire, il a ajouté des éléments tels que&nbsp;:
[04:02] Et lorsque nous l'avons fait passer par
[04:02] Et lorsque nous l'avons fait passer par Pi, un environnement populaire, il a
[04:04] Pi, un environnement populaire, il a
[04:04] Pi, un environnement populaire, il a ajouté des éléments comme des
[04:05] Dans le cadre populaire, il a ajouté des éléments tels que&nbsp;:
[04:05] Dans le cadre populaire, il a ajouté des éléments tels que&nbsp;: comme les contrôles comportementaux dont nous parlons
[04:05] ajouté des éléments comme des
[04:05] ajouté des éléments comme des vérifications comportementales que nous
[04:06] vérifications comportementales que nous
[04:06] vérifications comportementales que nous n'avions même pas demandées.
[04:07] comme les contrôles comportementaux dont nous parlons
[04:07] comme les contrôles comportementaux dont nous parlons Je n'ai même pas demandé.
[04:09] n'avions même pas demandées.
[04:09] n'avions même pas demandées. Je veux donc que vous compreniez que
[04:09] Je n'ai même pas demandé.
[04:09] Je n'ai même pas demandé. Je veux donc que vous compreniez : tout le monde
[04:11] Je veux donc que vous compreniez que
[04:11] Je veux donc que vous compreniez que chaque environnement abordera le
[04:11] Je veux donc que vous compreniez : tout le monde
[04:11] Je veux donc que vous compreniez : tout le monde les cadres abordent le problème dans un
[04:12] chaque environnement abordera le
[04:12] chaque environnement abordera le problème différemment. Dans ce cas
[04:13] les cadres abordent le problème dans un
[04:13] les cadres abordent le problème dans un différent.
[04:14] différent.
[04:14] différent. Dans ce cas, la tâche est simple.
[04:14] problème différemment. Dans ce cas
[04:14] problème différemment. Dans ce cas précis, il s'agit d'une tâche simple.
[04:16] précis, il s'agit d'une tâche simple.
[04:16] précis, il s'agit d'une tâche simple. Ils ont tous résolu le problème, mais
[04:17] Dans ce cas, la tâche est simple.
[04:17] Dans ce cas, la tâche est simple. Ils ont tous résolu le problème, mais les approches
[04:18] Ils ont tous résolu le problème, mais
[04:18] Ils ont tous résolu le problème, mais ils adoptent des approches différentes.
[04:19] Ils ont tous résolu le problème, mais les approches
[04:19] Ils ont tous résolu le problème, mais les approches Ils sont différents.
[04:21] Ils sont différents.
[04:21] Ils sont différents. Nous ne jugeons personne ici. Ils sont tous bons.
[04:21] ils adoptent des approches différentes.
[04:21] ils adoptent des approches différentes. Nous ne sommes pas là pour juger. Ils
[04:23] Nous ne sommes pas là pour juger. Ils
[04:23] Nous ne sommes pas là pour juger. Ils sont tous bons, mais ils sont différents
[04:24] Nous ne jugeons personne ici. Ils sont tous bons.
[04:24] Nous ne jugeons personne ici. Ils sont tous bons. mais différent, et nous pouvons utiliser cela
[04:25] sont tous bons, mais ils sont différents
[04:25] sont tous bons, mais ils sont différents , et nous pouvons tirer parti de cette
[04:26] mais différent, et nous pouvons utiliser cela
[04:26] mais différent, et nous pouvons utiliser cela la différence.
[04:27] , et nous pouvons tirer parti de cette
[04:27] , et nous pouvons tirer parti de cette différence.
[04:29] différence.
[04:29] différence. Il existe de nombreuses données qui
[04:31] Il existe de nombreuses données qui
[04:31] Il existe de nombreuses données qui confirment mes dires.
[04:32] De nombreuses données appuient mon point de vue.
[04:32] De nombreuses données appuient mon point de vue. mots.
[04:33] mots.
[04:33] mots. Regardez ça.
[04:33] confirment mes dires.
[04:33] confirment mes dires. Jetez un œil à ceci.
[04:35] Jetez un œil à ceci.
[04:35] Jetez un œil à ceci. Cela utilise Deep Suite. Il s'agit d'un
[04:35] Regardez ça.
[04:35] Regardez ça. Ceci utilise Deep Suite. Il s'agit d'une référence
[04:38] Cela utilise Deep Suite. Il s'agit d'un
[04:38] Cela utilise Deep Suite. Il s'agit d'un benchmark sur des tâches d'ingénierie
[04:38] Ceci utilise Deep Suite. Il s'agit d'une référence
[04:38] Ceci utilise Deep Suite. Il s'agit d'une référence pour les tâches d'ingénierie logicielle. ET
[04:39] benchmark sur des tâches d'ingénierie
[04:39] benchmark sur des tâches d'ingénierie logicielle.
[04:41] pour les tâches d'ingénierie logicielle. ET
[04:41] pour les tâches d'ingénierie logicielle. ET regarder. Nous avons tous les modèles ici.
[04:41] logicielle.
[04:41] logicielle. Regardez bien. Nous avons chacun des
[04:42] Regardez bien. Nous avons chacun des
[04:42] Regardez bien. Nous avons chacun des modèles représentés ici par une barre.
[04:43] regarder. Nous avons tous les modèles ici.
[04:43] regarder. Nous avons tous les modèles ici. présenté sous forme de colonne. Si
[04:44] modèles représentés ici par une barre.
[04:44] modèles représentés ici par une barre. Si vous regardez, observez ce Fable 5.1
[04:45] présenté sous forme de colonne. Si
[04:45] présenté sous forme de colonne. Si Regardez attentivement, regardez cette fable
[04:48] Regardez attentivement, regardez cette fable
[04:48] Regardez attentivement, regardez cette fable 5.1.
[04:48] Si vous regardez, observez ce Fable 5.1
[04:48] Si vous regardez, observez ce Fable 5.1 .
[04:49] 5.1.
[04:49] 5.1. Regardez ça. Si vous le mettez dans
[04:50] .
[04:50] . Regardez ça. Si vous le placez dans un
[04:51] Regardez ça. Si vous le placez dans un
[04:51] Regardez ça. Si vous le placez dans un type d'environnement, il obtient 41%.
[04:51] Regardez ça. Si vous le mettez dans
[04:51] Regardez ça. Si vous le mettez dans Pour un type de cadre, il obtient 41 %. Encore
[04:54] Pour un type de cadre, il obtient 41 %. Encore
[04:54] Pour un type de cadre, il obtient 41 %. Encore L'un obtient 61 %, soit une différence de 20 points.
[04:55] type d'environnement, il obtient 41%.
[04:55] type d'environnement, il obtient 41%. Un autre obtient 61%, une variation de
[04:56] Un autre obtient 61%, une variation de
[04:56] Un autre obtient 61%, une variation de 20 points.
[04:57] L'un obtient 61 %, soit une différence de 20 points.
[04:57] L'un obtient 61 %, soit une différence de 20 points. . Et devinez quel outil fonctionne
[04:58] 20 points.
[04:58] 20 points. Et devinez quel harnais fonctionne le
[04:59] Et devinez quel harnais fonctionne le
[04:59] Et devinez quel harnais fonctionne le mieux ?
[04:59] . Et devinez quel outil fonctionne
[04:59] . Et devinez quel outil fonctionne meilleur? Bien sûr? Vous ne vous y attendiez probablement pas.
[05:00] mieux ?
[05:00] mieux ? N'est-ce pas ? On ne s'attendrait pas à
[05:01] N'est-ce pas ? On ne s'attendrait pas à
[05:01] N'est-ce pas ? On ne s'attendrait pas à ce que le harnais Codex fonctionne mieux
[05:02] meilleur? Bien sûr? Vous ne vous y attendiez probablement pas.
[05:02] meilleur? Bien sûr? Vous ne vous y attendiez probablement pas. que l'outil Codex fonctionnera mieux
[05:03] ce que le harnais Codex fonctionne mieux
[05:03] ce que le harnais Codex fonctionne mieux . Vous voyez même ici un écart plus
[05:04] que l'outil Codex fonctionnera mieux
[05:04] que l'outil Codex fonctionnera mieux . On en voit même un plus grand ici.
[05:06] . On en voit même un plus grand ici.
[05:06] . On en voit même un plus grand ici. divergence avec le modèle GLM.
[05:06] . Vous voyez même ici un écart plus
[05:06] . Vous voyez même ici un écart plus large avec le modèle GLM.
[05:08] divergence avec le modèle GLM.
[05:08] divergence avec le modèle GLM. Mais ce n'est qu'un petit exemple de l'impact
[05:08] large avec le modèle GLM.
[05:08] large avec le modèle GLM. Mais ce n'est qu'un petit exemple de cet
[05:10] Mais ce n'est qu'un petit exemple de l'impact
[05:10] Mais ce n'est qu'un petit exemple de l'impact un tel outil. Il existe de nombreux articles
[05:10] Mais ce n'est qu'un petit exemple de cet
[05:10] Mais ce n'est qu'un petit exemple de cet effet de harnais.
[05:12] effet de harnais.
[05:12] effet de harnais. Et il existe de nombreuses études qui
[05:12] un tel outil. Il existe de nombreux articles
[05:12] un tel outil. Il existe de nombreux articles , qui prennent en compte les différences dans
[05:13] Et il existe de nombreuses études qui
[05:13] Et il existe de nombreuses études qui examinent les différences entre les
[05:14] , qui prennent en compte les différences dans
[05:14] , qui prennent en compte les différences dans instruments et leur impact sur la précision,
[05:15] examinent les différences entre les
[05:15] examinent les différences entre les harnais et leur impact sur la précision
[05:16] instruments et leur impact sur la précision,
[05:16] instruments et leur impact sur la précision, nombre d'itérations et utilisation
[05:16] harnais et leur impact sur la précision
[05:16] harnais et leur impact sur la précision , les tours et l'utilisation des jetons
[05:18] nombre d'itérations et utilisation
[05:18] nombre d'itérations et utilisation jetons. Gardez donc à l'esprit que leur
[05:18] , les tours et l'utilisation des jetons
[05:18] , les tours et l'utilisation des jetons . Soyez donc conscients qu'il y en a
[05:20] . Soyez donc conscients qu'il y en a
[05:20] . Soyez donc conscients qu'il y en a beaucoup.
[05:20] jetons. Gardez donc à l'esprit que leur
[05:20] jetons. Gardez donc à l'esprit que leur beaucoup.
[05:21] beaucoup.
[05:21] beaucoup. J'ai travaillé chez Snowflake, c'est
[05:22] beaucoup.
[05:22] beaucoup. J'ai travaillé chez Snowflake, donc ça
[05:23] J'ai travaillé chez Snowflake, c'est
[05:23] J'ai travaillé chez Snowflake, c'est donc un exemple que j'aime beaucoup
[05:24] J'ai travaillé chez Snowflake, donc ça
[05:24] J'ai travaillé chez Snowflake, donc ça Mon exemple préféré.
[05:25] donc un exemple que j'aime beaucoup
[05:25] donc un exemple que j'aime beaucoup présenter.
[05:26] Mon exemple préféré.
[05:26] Mon exemple préféré. Snowflake possède son propre outil, le leur
[05:27] présenter.
[05:27] présenter. Snowflake possède son propre harnais,
[05:28] Snowflake possède son propre harnais,
[05:28] Snowflake possède son propre harnais, son harnais Coco.
[05:29] Snowflake possède son propre outil, le leur
[05:29] Snowflake possède son propre outil, le leur Coco. Maintenant, je veux que vous soyez attentifs.
[05:30] son harnais Coco.
[05:30] son harnais Coco. Maintenant, je veux que vous regardiez
[05:31] Maintenant, je veux que vous regardiez
[05:31] Maintenant, je veux que vous regardiez bien ceci.
[05:31] Coco. Maintenant, je veux que vous soyez attentifs.
[05:31] Coco. Maintenant, je veux que vous soyez attentifs. J'ai regardé ça. Jetez un œil à Opus 5
[05:32] bien ceci.
[05:32] bien ceci. Jetez un œil à l'Opus 5 de Snowflake et
[05:33] J'ai regardé ça. Jetez un œil à Opus 5
[05:34] J'ai regardé ça. Jetez un œil à Opus 5 de Snowflake et comparez-le à Opus 5
[05:35] Jetez un œil à l'Opus 5 de Snowflake et
[05:35] Jetez un œil à l'Opus 5 de Snowflake et comparez-le à l'Opus 5 d'Anthropic.
[05:36] de Snowflake et comparez-le à Opus 5
[05:36] de Snowflake et comparez-le à Opus 5 D'Anthropique.
[05:38] D'Anthropique.
[05:38] D'Anthropique. Vous verrez que l'option Flocon de neige
[05:38] comparez-le à l'Opus 5 d'Anthropic.
[05:38] comparez-le à l'Opus 5 d'Anthropic. Vous verrez que celui de Snowflake est
[05:40] Vous verrez que celui de Snowflake est
[05:40] Vous verrez que celui de Snowflake est plutôt décalé vers la gauche et un peu
[05:40] Vous verrez que l'option Flocon de neige
[05:40] Vous verrez que l'option Flocon de neige décalé vers la gauche et légèrement plus haut.
[05:42] plutôt décalé vers la gauche et un peu
[05:42] plutôt décalé vers la gauche et un peu plus haut.
[05:43] décalé vers la gauche et légèrement plus haut.
[05:43] décalé vers la gauche et légèrement plus haut. Qu'est-ce que cela signifie?
[05:43] plus haut.
[05:43] plus haut. Qu'est-ce que cela signifie ?
[05:45] Qu'est-ce que cela signifie?
[05:45] Qu'est-ce que cela signifie? Oui?
[05:45] Qu'est-ce que cela signifie ?
[05:45] Qu'est-ce que cela signifie ? N'est-ce pas ?
[05:46] N'est-ce pas ?
[05:46] N'est-ce pas ? Il est décalé vers la gauche parce qu'il
[05:47] Oui?
[05:47] Oui? Il est à gauche parce qu'il est moins cher, et plus haut parce que
[05:48] Il est décalé vers la gauche parce qu'il
[05:48] Il est décalé vers la gauche parce qu'il est moins cher, et plus haut parce qu'il
[05:49] Il est à gauche parce qu'il est moins cher, et plus haut parce que
[05:49] Il est à gauche parce qu'il est moins cher, et plus haut parce que Cela fonctionne mieux.
[05:50] est moins cher, et plus haut parce qu'il
[05:50] est moins cher, et plus haut parce qu'il est plus performant.
[05:52] est plus performant.
[05:52] est plus performant. Mais comment obtenir quelque chose de
[05:55] Mais comment obtenir quelque chose de
[05:55] Mais comment obtenir quelque chose de moins cher et de plus performant ? Je
[05:55] Mais comment obtenir quelque chose de moins cher et
[05:55] Mais comment obtenir quelque chose de moins cher et plus productif ? Autrement dit, est-ce que je ne viole pas les règles ?
[05:57] moins cher et de plus performant ? Je
[05:57] moins cher et de plus performant ? Je veux dire, est-ce que je ne suis pas en
[05:58] veux dire, est-ce que je ne suis pas en
[05:58] veux dire, est-ce que je ne suis pas en train d'enfreindre toutes les règles ici
[05:58] plus productif ? Autrement dit, est-ce que je ne viole pas les règles ?
[05:58] plus productif ? Autrement dit, est-ce que je ne viole pas les règles ? Toutes les règles sont-elles ici ?
[05:59] train d'enfreindre toutes les règles ici
[05:59] train d'enfreindre toutes les règles ici ?
[06:03] Eh bien, si vous y réfléchissez, ce
[06:03] Eh bien, si vous y réfléchissez, ce n'est pas seulement ça, c'est surtout la
[06:04] En y réfléchissant, là n'est pas la question, mais...
[06:04] En y réfléchissant, là n'est pas la question, mais... dans la tâche qu'ils accomplissent.
[06:05] n'est pas seulement ça, c'est surtout la
[06:05] n'est pas seulement ça, c'est surtout la tâche qu'ils effectuent.
[06:10] Cocoa ici a été conçu pour des tâches
[06:10] Cocoa ici a été conçu pour des tâches d'ingénierie de données. Il se concentre
[06:10] Le cacao ici a été conçu spécifiquement pour
[06:10] Le cacao ici a été conçu spécifiquement pour Tâches de traitement des données. Dans ce
[06:12] Tâches de traitement des données. Dans ce
[06:12] Tâches de traitement des données. Dans ce test spécifique sur lequel il se concentre
[06:13] d'ingénierie de données. Il se concentre
[06:13] d'ingénierie de données. Il se concentre , dans ce benchmark particulier, sur
[06:15] test spécifique sur lequel il se concentre
[06:15] test spécifique sur lequel il se concentre sur une telle tâche. Par conséquent, dans ce domaine
[06:15] , dans ce benchmark particulier, sur
[06:15] , dans ce benchmark particulier, sur cette tâche. Et donc, dans ce domaine,
[06:17] sur une telle tâche. Par conséquent, dans ce domaine
[06:17] sur une telle tâche. Par conséquent, dans ce domaine cela peut fonctionner beaucoup mieux que
[06:18] cette tâche. Et donc, dans ce domaine,
[06:18] cette tâche. Et donc, dans ce domaine, il peut faire beaucoup mieux que le
[06:19] cela peut fonctionner beaucoup mieux que
[06:20] il peut faire beaucoup mieux que le
[06:20] cela peut fonctionner beaucoup mieux que Modèle anthropique standard. Donc, je
[06:20] il peut faire beaucoup mieux que le modèle Anthropic standard.
[06:22] Modèle anthropique standard. Donc, je
[06:22] Modèle anthropique standard. Donc, je Je veux que vous vous souveniez de cette approche.
[06:22] modèle Anthropic standard.
[06:22] modèle Anthropic standard. Je veux donc que vous gardiez ce type de
[06:23] Je veux donc que vous gardiez ce type de
[06:23] Je veux donc que vous gardiez ce type de réflexion à l'esprit lorsque vous
[06:24] Je veux que vous vous souveniez de cette approche.
[06:24] Je veux que vous vous souveniez de cette approche. dans votre travail. Il en existe beaucoup d'autres similaires.
[06:24] réflexion à l'esprit lorsque vous
[06:24] réflexion à l'esprit lorsque vous travaillez. Et il existe de nombreux
[06:26] travaillez. Et il existe de nombreux
[06:26] travaillez. Et il existe de nombreux exemples.
[06:26] dans votre travail. Il en existe beaucoup d'autres similaires.
[06:26] dans votre travail. Il en existe beaucoup d'autres similaires. exemples.
[06:27] exemples.
[06:27] exemples. Harvey, par exemple, a révélé que leur
[06:28] exemples.
[06:28] exemples. Harvey, par exemple, a démontré que
[06:30] Harvey, par exemple, a démontré que
[06:30] Harvey, par exemple, a démontré que leur propre outil fonctionne beaucoup mieux
[06:30] Harvey, par exemple, a révélé que leur
[06:30] Harvey, par exemple, a révélé que leur harnais est bien meilleur que
[06:32] harnais est bien meilleur que
[06:32] harnais est bien meilleur que l'utilisation d'un modèle standard.
[06:32] leur propre outil fonctionne beaucoup mieux
[06:32] leur propre outil fonctionne beaucoup mieux meilleur que le modèle standard. Tu peux
[06:35] meilleur que le modèle standard. Tu peux
[06:35] meilleur que le modèle standard. Tu peux Demandez : comment font-ils ? Y en a-t-il un ici ?
[06:35] l'utilisation d'un modèle standard.
[06:35] l'utilisation d'un modèle standard. Et vous pourriez vous demander : comment
[06:37] Et vous pourriez vous demander : comment
[06:37] Et vous pourriez vous demander : comment font-ils ? Est-ce de la magie ? Sont-ils
[06:37] Demandez : comment font-ils ? Y en a-t-il un ici ?
[06:37] Demandez : comment font-ils ? Y en a-t-il un ici ? Une sorte de magie ? Peut-être qu'ils
[06:39] font-ils ? Est-ce de la magie ? Sont-ils
[06:39] font-ils ? Est-ce de la magie ? Sont-ils en train de tricher ? Non. Le problème
[06:39] Une sorte de magie ? Peut-être qu'ils
[06:39] Une sorte de magie ? Peut-être qu'ils falsification de données ? Non. Le problème, c'est que
[06:41] en train de tricher ? Non. Le problème
[06:41] en train de tricher ? Non. Le problème que Harvey traitait, à savoir travailler
[06:41] falsification de données ? Non. Le problème, c'est que
[06:41] falsification de données ? Non. Le problème, c'est que Harvey a décidé de travailler avec le virtuel
[06:43] que Harvey traitait, à savoir travailler
[06:43] que Harvey traitait, à savoir travailler dans des salles de données avec des
[06:44] Harvey a décidé de travailler avec le virtuel
[06:44] Harvey a décidé de travailler avec le virtuel Salles de données contenant des milliers de fichiers.
[06:45] dans des salles de données avec des
[06:45] dans des salles de données avec des milliers de fichiers, a été résolu en
[06:47] milliers de fichiers, a été résolu en
[06:47] milliers de fichiers, a été résolu en utilisant un script Python qui
[06:49] utilisant un script Python qui
[06:49] utilisant un script Python qui parcourait ces milliers de fichiers,
[06:50] Ils ont utilisé un script Python qui
[06:50] Ils ont utilisé un script Python qui ont parcouru tous ces milliers de fichiers,
[06:51] parcourait ces milliers de fichiers,
[06:51] parcourait ces milliers de fichiers, identifiait les meilleurs, et utilisait
[06:52] ont parcouru tous ces milliers de fichiers,
[06:52] ont parcouru tous ces milliers de fichiers, ils ont identifié les meilleurs d'entre eux et attiré des sous--
[06:53] identifiait les meilleurs, et utilisait
[06:53] identifiait les meilleurs, et utilisait des sous-agents pour extraire les
[06:54] ils ont identifié les meilleurs d'entre eux et attiré des sous--
[06:54] ils ont identifié les meilleurs d'entre eux et attiré des sous-- agents pour extraire des informations importantes et
[06:55] des sous-agents pour extraire les
[06:55] des sous-agents pour extraire les informations importantes et de haute
[06:56] agents pour extraire des informations importantes et
[06:56] agents pour extraire des informations importantes et Informations de qualité.
[06:57] informations importantes et de haute
[06:57] informations importantes et de haute qualité nécessaires.
[06:59] Informations de qualité.
[06:59] Informations de qualité. Grâce à cela, que l'on peut appeler
[07:00] qualité nécessaires.
[07:00] qualité nécessaires. En faisant cela, ce qu'on pourrait
[07:01] Grâce à cela, que l'on peut appeler
[07:01] Grâce à cela, que l'on peut appeler prétraitement dans leur
[07:01] En faisant cela, ce qu'on pourrait
[07:01] En faisant cela, ce qu'on pourrait appeler un prétraitement au sein de leur
[07:03] prétraitement dans leur
[07:03] prétraitement dans leur instrument, ils en obtiennent beaucoup
[07:03] appeler un prétraitement au sein de leur
[07:03] appeler un prétraitement au sein de leur harnais, ils obtiennent finalement de
[07:05] instrument, ils en obtiennent beaucoup
[07:05] instrument, ils en obtiennent beaucoup de meilleures performances qu'avec
[07:05] harnais, ils obtiennent finalement de
[07:05] harnais, ils obtiennent finalement de bien meilleures performances qu'avec un
[07:07] de meilleures performances qu'avec
[07:07] de meilleures performances qu'avec en utilisant une solution toute faite. C'est pourquoi
[07:07] bien meilleures performances qu'avec un
[07:07] bien meilleures performances qu'avec un modèle standard.
[07:09] modèle standard.
[07:09] modèle standard. C'est pourquoi vous voyez beaucoup
[07:09] en utilisant une solution toute faite. C'est pourquoi
[07:09] en utilisant une solution toute faite. C'est pourquoi de nombreuses entreprises créent les leurs
[07:10] C'est pourquoi vous voyez beaucoup
[07:10] C'est pourquoi vous voyez beaucoup d'entreprises créer leurs propres
[07:11] de nombreuses entreprises créent les leurs
[07:11] de nombreuses entreprises créent les leurs outils. Ramp le fait parce qu'il le veut.
[07:12] d'entreprises créer leurs propres
[07:12] d'entreprises créer leurs propres harnais. Ramp le fait parce qu'ils
[07:13] outils. Ramp le fait parce qu'il le veut.
[07:13] outils. Ramp le fait parce qu'il le veut. contrôler le choix des modèles. Vous n'êtes pas
[07:13] harnais. Ramp le fait parce qu'ils
[07:13] harnais. Ramp le fait parce qu'ils veulent contrôler leur choix de modèle.
[07:15] contrôler le choix des modèles. Vous n'êtes pas
[07:15] veulent contrôler leur choix de modèle.
[07:15] contrôler le choix des modèles. Vous n'êtes pas doit être lié à l'anthropique ou
[07:15] veulent contrôler leur choix de modèle. Vous n'avez pas besoin d'être lié à
[07:17] Vous n'avez pas besoin d'être lié à
[07:17] Vous n'avez pas besoin d'être lié à Anthropic ou à OpenAI.
[07:17] doit être lié à l'anthropique ou
[07:17] doit être lié à l'anthropique ou OpenAI. Vous voulez pouvoir
[07:18] Anthropic ou à OpenAI.
[07:18] Anthropic ou à OpenAI. Vous voulez pouvoir le connecter à vos
[07:19] OpenAI. Vous voulez pouvoir
[07:19] OpenAI. Vous voulez pouvoir Connectez ceci à vos traces. Exactement
[07:19] Vous voulez pouvoir le connecter à vos
[07:19] Vous voulez pouvoir le connecter à vos traces. Toutes ces raisons expliquent
[07:21] Connectez ceci à vos traces. Exactement
[07:21] Connectez ceci à vos traces. Exactement C'est pourquoi les gens explorent et créent
[07:21] traces. Toutes ces raisons expliquent
[07:21] traces. Toutes ces raisons expliquent pourquoi les gens cherchent à construire
[07:23] C'est pourquoi les gens explorent et créent
[07:23] C'est pourquoi les gens explorent et créent outils personnels.
[07:23] pourquoi les gens cherchent à construire
[07:23] pourquoi les gens cherchent à construire leurs propres harnais.
[07:26] leurs propres harnais.
[07:26] leurs propres harnais. Maintenant, vous êtes emballés. Lorsque
[07:26] outils personnels.
[07:26] outils personnels. Alors, j'ai réussi à vous intéresser. Quand vous commencez
[07:28] Maintenant, vous êtes emballés. Lorsque
[07:28] Maintenant, vous êtes emballés. Lorsque vous commencez, un harnais populaire que
[07:29] Alors, j'ai réussi à vous intéresser. Quand vous commencez
[07:29] Alors, j'ai réussi à vous intéresser. Quand vous commencez , un outil populaire que les gens
[07:30] vous commencez, un harnais populaire que
[07:30] vous commencez, un harnais populaire que les gens utilisent, par exemple, est Pi
[07:31] , un outil populaire que les gens
[07:31] , un outil populaire que les gens On utilise, par exemple, Pi. Pi
[07:32] les gens utilisent, par exemple, est Pi
[07:32] les gens utilisent, par exemple, est Pi .
[07:33] On utilise, par exemple, Pi. Pi
[07:33] On utilise, par exemple, Pi. Pi réputée pour sa simplicité. Il n'a que
[07:33] .
[07:33] . Pi est connu pour sa simplicité. Il ne
[07:35] Pi est connu pour sa simplicité. Il ne
[07:35] Pi est connu pour sa simplicité. Il ne dispose que de quelques commandes
[07:36] réputée pour sa simplicité. Il n'a que
[07:36] réputée pour sa simplicité. Il n'a que plusieurs équipes différentes.
[07:36] dispose que de quelques commandes
[07:36] dispose que de quelques commandes différentes.
[07:38] plusieurs équipes différentes.
[07:38] plusieurs équipes différentes. Cela fonctionne parfaitement avec les modèles modernes.
[07:39] différentes.
[07:39] différentes. Cela fonctionne très bien à l'ère
[07:40] Cela fonctionne très bien à l'ère
[07:40] Cela fonctionne très bien à l'ère moderne des modèles, comme nous allons
[07:40] Cela fonctionne parfaitement avec les modèles modernes.
[07:40] Cela fonctionne parfaitement avec les modèles modernes. , ce dont nous allons parler.
[07:41] moderne des modèles, comme nous allons
[07:41] moderne des modèles, comme nous allons en parler.
[07:42] en parler.
[07:42] en parler. Maintenant, ce qui arrive parfois, c'est
[07:43] , ce dont nous allons parler.
[07:43] , ce dont nous allons parler. Mais voici ce qui s'est passé un jour où
[07:44] Maintenant, ce qui arrive parfois, c'est
[07:44] Maintenant, ce qui arrive parfois, c'est qu'une fois, une personne qui utilisait
[07:45] Mais voici ce qui s'est passé un jour où
[07:45] Mais voici ce qui s'est passé un jour où quelqu'un l'a utilisé : J'ai entendu une histoire à propos de
[07:47] qu'une fois, une personne qui utilisait
[07:47] qu'une fois, une personne qui utilisait cela—j'ai entendu cette histoire—a
[07:48] quelqu'un l'a utilisé : J'ai entendu une histoire à propos de
[07:48] quelqu'un l'a utilisé : J'ai entendu une histoire à propos de qu'ils ont utilisé ces quatre
[07:49] cela—j'ai entendu cette histoire—a
[07:49] cela—j'ai entendu cette histoire—a utilisé ces quatre outils simples, mais
[07:50] qu'ils ont utilisé ces quatre
[07:50] qu'ils ont utilisé ces quatre des outils simples, mais le modèle
[07:52] utilisé ces quatre outils simples, mais
[07:52] utilisé ces quatre outils simples, mais le modèle a en fait demandé à utiliser
[07:52] des outils simples, mais le modèle
[07:52] des outils simples, mais le modèle En fait, je voulais en utiliser un autre.
[07:54] le modèle a en fait demandé à utiliser
[07:54] le modèle a en fait demandé à utiliser un outil différent.
[07:56] un outil différent.
[07:56] un outil différent. Et à cause de cela, le modèle, lors de
[07:59] Et à cause de cela, le modèle, lors de
[07:59] Et à cause de cela, le modèle, lors de sa première utilisation ici, n'a pas
[07:59] Et c'est grâce à cette première utilisation du modèle
[07:59] Et c'est grâce à cette première utilisation du modèle Cela n'a pas fonctionné correctement ici non plus.
[08:01] sa première utilisation ici, n'a pas
[08:01] sa première utilisation ici, n'a pas fonctionné correctement. Bien sûr, avec
[08:02] Cela n'a pas fonctionné correctement ici non plus.
[08:02] Cela n'a pas fonctionné correctement ici non plus. Bien sûr, avec le temps, Pi finira peut-être par trouver la solution et
[08:03] fonctionné correctement. Bien sûr, avec
[08:03] fonctionné correctement. Bien sûr, avec le temps, Pi peut comprendre, contourner
[08:05] Bien sûr, avec le temps, Pi finira peut-être par trouver la solution et
[08:05] Bien sûr, avec le temps, Pi finira peut-être par trouver la solution et s'adapter, et les modèles fonctionneront ensemble
[08:05] le temps, Pi peut comprendre, contourner
[08:05] le temps, Pi peut comprendre, contourner le problème et faire fonctionner les
[08:07] s'adapter, et les modèles fonctionneront ensemble
[08:07] s'adapter, et les modèles fonctionneront ensemble mais il peut y avoir une divergence ici
[08:07] le problème et faire fonctionner les
[08:07] le problème et faire fonctionner les modèles ensemble, mais vous pouvez avoir
[08:09] modèles ensemble, mais vous pouvez avoir
[08:09] modèles ensemble, mais vous pouvez avoir un décalage entre ce harnais et le
[08:09] mais il peut y avoir une divergence ici
[08:09] mais il peut y avoir une divergence ici entre cet outil et le modèle. Donc
[08:10] un décalage entre ce harnais et le
[08:10] un décalage entre ce harnais et le modèle. C'est donc juste quelque chose à
[08:11] entre cet outil et le modèle. Donc
[08:11] entre cet outil et le modèle. Donc Gardez cela à l'esprit.
[08:12] modèle. C'est donc juste quelque chose à
[08:12] modèle. C'est donc juste quelque chose à garder à l'esprit.
[08:15] garder à l'esprit.
[08:15] garder à l'esprit. Il existe encore des dépendances entre
[08:18] Donc, entre les outils et les modèles, tout
[08:18] Donc, entre les outils et les modèles, tout Ces dépendances existent toujours. Alors allons-y
[08:18] Il existe encore des dépendances entre
[08:18] Il existe encore des dépendances entre les harnais et les modèles. Regardons
[08:21] Ces dépendances existent toujours. Alors allons-y
[08:21] Ces dépendances existent toujours. Alors allons-y Prenons un autre exemple. Ce sont nos amis.
[08:21] les harnais et les modèles. Regardons
[08:21] les harnais et les modèles. Regardons donc un autre exemple ici.
[08:23] donc un autre exemple ici.
[08:23] donc un autre exemple ici. Voici nos amis de chez Google utilisant
[08:24] Prenons un autre exemple. Ce sont nos amis.
[08:24] Prenons un autre exemple. Ce sont nos amis. de Google, qui utilise leur modèle
[08:26] Voici nos amis de chez Google utilisant
[08:26] Voici nos amis de chez Google utilisant leur modèle Gemini 4.
[08:27] de Google, qui utilise leur modèle
[08:27] de Google, qui utilise leur modèle Gémeaux 4.
[08:28] Gémeaux 4.
[08:28] Gémeaux 4. Si vous regardez le modèle Gemini 4, vous
[08:28] leur modèle Gemini 4.
[08:28] leur modèle Gemini 4. Si vous regardez le modèle Gemini 4,
[08:30] Si vous regardez le modèle Gemini 4,
[08:30] Si vous regardez le modèle Gemini 4, vous verrez qu'il se place
[08:30] Si vous regardez le modèle Gemini 4, vous
[08:30] Si vous regardez le modèle Gemini 4, vous Vous verrez qu'elle prend la troisième place avec assurance.
[08:31] vous verrez qu'il se place
[08:32] vous verrez qu'il se place confortablement à la troisième place. Et
[08:33] Vous verrez qu'elle prend la troisième place avec assurance.
[08:33] Vous verrez qu'elle prend la troisième place avec assurance. lieu. C'était quand ils
[08:34] confortablement à la troisième place. Et
[08:34] confortablement à la troisième place. Et c'était lorsqu'ils utilisaient le
[08:36] lieu. C'était quand ils
[08:36] lieu. C'était quand ils j'ai utilisé l'outil Pi. Mais ensuite
[08:37] c'était lorsqu'ils utilisaient le
[08:37] c'était lorsqu'ils utilisaient le harnais Pi. Mais ils ont ensuite décidé
[08:38] j'ai utilisé l'outil Pi. Mais ensuite
[08:38] j'ai utilisé l'outil Pi. Mais ensuite ils ont décidé d'en essayer un autre
[08:39] harnais Pi. Mais ils ont ensuite décidé
[08:39] harnais Pi. Mais ils ont ensuite décidé d'essayer un harnais différent, leur
[08:40] ils ont décidé d'en essayer un autre
[08:40] ils ont décidé d'en essayer un autre instrument, le vôtre—"
[08:41] d'essayer un harnais différent, leur
[08:41] d'essayer un harnais différent, leur propre harnais, le harnais anti-gravité
[08:42] instrument, le vôtre—"
[08:42] instrument, le vôtre—" Outil « antigravité ». ET
[08:43] propre harnais, le harnais anti-gravité
[08:43] propre harnais, le harnais anti-gravité . Et regardez ça.
[08:44] Outil « antigravité ». ET
[08:44] Outil « antigravité ». ET Regardez ça.
[08:45] . Et regardez ça.
[08:45] Regardez ça.
[08:45] . Et regardez ça. Il a gagné en performance. Donc, encore
[08:45] Regardez ça. La productivité a augmenté. Donc, encore une fois
[08:47] Il a gagné en performance. Donc, encore
[08:47] Il a gagné en performance. Donc, encore une fois, les harnais peuvent affecter
[08:48] La productivité a augmenté. Donc, encore une fois
[08:48] La productivité a augmenté. Donc, encore une fois oui, les outils peuvent avoir un impact
[08:49] une fois, les harnais peuvent affecter
[08:49] une fois, les harnais peuvent affecter votre façon de travailler.
[08:50] oui, les outils peuvent avoir un impact
[08:50] oui, les outils peuvent avoir un impact votre travail.
[08:52] votre façon de travailler.
[08:52] votre façon de travailler. Maintenant, nos amis de Hugging Face,
[08:52] votre travail.
[08:52] votre travail. Nos amis de Hugging Face — j'adore
[08:54] Maintenant, nos amis de Hugging Face,
[08:54] Maintenant, nos amis de Hugging Face, j'adore Hugging Face. J'y ai travaillé
[08:55] Nos amis de Hugging Face — j'adore
[08:55] Nos amis de Hugging Face — j'adore Visage qui fait un câlin. J'y ai travaillé auparavant.
[08:57] j'adore Hugging Face. J'y ai travaillé
[08:57] j'adore Hugging Face. J'y ai travaillé autrefois.
[08:57] Visage qui fait un câlin. J'y ai travaillé auparavant.
[08:57] Visage qui fait un câlin. J'y ai travaillé auparavant. Ils ont pris le temps de revoir
[08:57] autrefois.
[08:57] autrefois. Ils ont pris le temps d'examiner environ
[08:59] Ils ont pris le temps de revoir
[08:59] Ils ont pris le temps de revoir environ 30 outils différents pour
[09:00] Ils ont pris le temps d'examiner environ
[09:00] Ils ont pris le temps d'examiner environ 30 harnais de codage différents et de
[09:01] environ 30 outils différents pour
[09:01] environ 30 outils différents pour coder et documenter ce qu'ils sont
[09:02] 30 harnais de codage différents et de
[09:02] 30 harnais de codage différents et de documenter leurs différences.
[09:03] coder et documenter ce qu'ils sont
[09:03] coder et documenter ce qu'ils sont sont différents. Donc si vous pensez : «
[09:05] documenter leurs différences.
[09:05] documenter leurs différences. Donc, si vous vous demandez : « Hé, j'ai
[09:05] sont différents. Donc si vous pensez : «
[09:05] sont différents. Donc si vous pensez : « Salut, j'ai besoin d'un spécifique
[09:07] Donc, si vous vous demandez : « Hé, j'ai
[09:07] Donc, si vous vous demandez : « Hé, j'ai besoin d'un harnais spécifique qui fait
[09:07] Salut, j'ai besoin d'un spécifique
[09:07] Salut, j'ai besoin d'un spécifique un outil qui fait quelque chose comme ça,
[09:09] besoin d'un harnais spécifique qui fait
[09:09] besoin d'un harnais spécifique qui fait ceci » ou si vous voulez connaître les
[09:09] un outil qui fait quelque chose comme ça,
[09:09] un outil qui fait quelque chose comme ça, Ou vous vous demandez quelle est la différence entre eux ?
[09:10] ceci » ou si vous voulez connaître les
[09:10] ceci » ou si vous voulez connaître les variations entre eux, regardez ceci.
[09:11] Ou vous vous demandez quelle est la différence entre eux ?
[09:11] Ou vous vous demandez quelle est la différence entre eux ? , regardez ça. Ils ont dépensé beaucoup
[09:12] variations entre eux, regardez ceci.
[09:12] variations entre eux, regardez ceci. Ils ont passé beaucoup de temps à bien
[09:14] , regardez ça. Ils ont dépensé beaucoup
[09:14] , regardez ça. Ils ont dépensé beaucoup Il est temps de trouver une solution. Il y a
[09:15] Ils ont passé beaucoup de temps à bien
[09:15] Ils ont passé beaucoup de temps à bien faire les choses. Utilisez donc cela
[09:16] Il est temps de trouver une solution. Il y a
[09:16] Il est temps de trouver une solution. Il y a Utilisez ceci comme une ressource supplémentaire.
[09:17] faire les choses. Utilisez donc cela
[09:17] faire les choses. Utilisez donc cela comme une autre ressource à ce sujet.
[09:19] Utilisez ceci comme une ressource supplémentaire.
[09:19] Utilisez ceci comme une ressource supplémentaire. Et une dernière chose que je voulais ajouter&nbsp;: je…
[09:20] comme une autre ressource à ce sujet.
[09:20] comme une autre ressource à ce sujet. Et la dernière chose que je veux ajouter
[09:22] Et une dernière chose que je voulais ajouter&nbsp;: je…
[09:22] Et une dernière chose que je voulais ajouter&nbsp;: je… Je pense qu'il est important que les outils que vous utilisez
[09:22] Et la dernière chose que je veux ajouter
[09:22] Et la dernière chose que je veux ajouter , c'est que je pense vraiment qu'il est
[09:23] , c'est que je pense vraiment qu'il est
[09:23] , c'est que je pense vraiment qu'il est important que lorsque vous utilisez des
[09:24] Je pense qu'il est important que les outils que vous utilisez
[09:24] Je pense qu'il est important que les outils que vous utilisez Les logiciels utilisés étaient open source.
[09:24] important que lorsque vous utilisez des
[09:24] important que lorsque vous utilisez des harnais, ils soient open source.
[09:27] harnais, ils soient open source.
[09:27] harnais, ils soient open source. La raison est que les développeurs, des
[09:27] Les logiciels utilisés étaient open source.
[09:27] Les logiciels utilisés étaient open source. Et la raison en est que des développeurs tels que
[09:29] La raison est que les développeurs, des
[09:29] La raison est que les développeurs, des gens comme vous, veulent pouvoir
[09:29] Et la raison en est que des développeurs tels que
[09:29] Et la raison en est que des développeurs tels que vous souhaitez pouvoir personnaliser
[09:31] gens comme vous, veulent pouvoir
[09:31] gens comme vous, veulent pouvoir personnaliser les choses. Vous voulez
[09:32] vous souhaitez pouvoir personnaliser
[09:32] vous souhaitez pouvoir personnaliser Tout pour vous. Vous voulez vous adapter
[09:33] personnaliser les choses. Vous voulez
[09:33] personnaliser les choses. Vous voulez que les outils soient adaptés à votre
[09:34] Tout pour vous. Vous voulez vous adapter
[09:34] Tout pour vous. Vous voulez vous adapter des outils adaptés à leur tâche. Ouvrir
[09:35] que les outils soient adaptés à votre
[09:35] que les outils soient adaptés à votre problème.
[09:37] des outils adaptés à leur tâche. Ouvrir
[09:37] des outils adaptés à leur tâche. Ouvrir Le code présente également un avantage&nbsp;: plus de personnes
[09:37] problème.
[09:37] problème. L'open source a aussi l'avantage d'avoir
[09:38] L'open source a aussi l'avantage d'avoir
[09:38] L'open source a aussi l'avantage d'avoir plus d'yeux sur les bugs pour les
[09:38] Le code présente également un avantage&nbsp;: plus de personnes
[09:38] Le code présente également un avantage&nbsp;: plus de personnes Je recherche les erreurs afin de l'améliorer. Toi
[09:40] plus d'yeux sur les bugs pour les
[09:40] plus d'yeux sur les bugs pour les corriger.
[09:41] Je recherche les erreurs afin de l'améliorer. Toi
[09:41] Je recherche les erreurs afin de l'améliorer. Toi vous pouvez utiliser des agents pour
[09:41] corriger.
[09:41] corriger. Vous pouvez utiliser des agents pour
[09:42] Vous pouvez utiliser des agents pour
[09:42] Vous pouvez utiliser des agents pour aider à améliorer cette qualité. Mais je
[09:43] vous pouvez utiliser des agents pour
[09:43] vous pouvez utiliser des agents pour amélioration de la qualité. Mais je pense que
[09:44] aider à améliorer cette qualité. Mais je
[09:44] aider à améliorer cette qualité. Mais je pense que pour la plupart d'entre nous,
[09:44] amélioration de la qualité. Mais je pense que
[09:44] amélioration de la qualité. Mais je pense que La plupart d'entre nous veulent simplement posséder
[09:46] pense que pour la plupart d'entre nous,
[09:46] pense que pour la plupart d'entre nous, nous voulons simplement posséder cette
[09:46] La plupart d'entre nous veulent simplement posséder
[09:46] La plupart d'entre nous veulent simplement posséder ce composant et être capable de
[09:47] nous voulons simplement posséder cette
[09:47] nous voulons simplement posséder cette pièce et pouvoir l'adapter à nos besoins
[09:48] ce composant et être capable de
[09:48] ce composant et être capable de Personnalisez-le selon vos besoins.
[09:49] pièce et pouvoir l'adapter à nos besoins
[09:49] pièce et pouvoir l'adapter à nos besoins .
[09:51] Personnalisez-le selon vos besoins.
[09:51] Personnalisez-le selon vos besoins. D'ACCORD.
[09:52] D'ACCORD.
[09:52] D'ACCORD. J'espère que vous êtes avec moi.
[09:53] Très bien.
[09:53] Très bien. J'espère que vous me suivez. Passons
[09:55] J'espère que vous êtes avec moi.
[09:55] J'espère que vous êtes avec moi. Passons aux outils.
[09:55] J'espère que vous me suivez. Passons
[09:55] J'espère que vous me suivez. Passons maintenant aux outils.
[09:59] maintenant aux outils.
[09:59] maintenant aux outils. Les outils sont ce qui a permis aux
[10:01] Les outils sont ce qui a permis aux
[10:01] Les outils sont ce qui a permis aux agents modèles d'exister. À l'époque,
[10:02] Ce sont les outils qui ont rendu l'existence possible.
[10:02] Ce sont les outils qui ont rendu l'existence possible. modèles et agents. Autrefois, nous avions
[10:04] agents modèles d'exister. À l'époque,
[10:04] agents modèles d'exister. À l'époque, nous avions juste ChatGPT et nous ne
[10:04] modèles et agents. Autrefois, nous avions
[10:04] modèles et agents. Autrefois, nous avions Il n'y avait que ChatGPT, et nous n'avons vu que ça.
[10:06] nous avions juste ChatGPT et nous ne
[10:06] nous avions juste ChatGPT et nous ne voyions que du texte.
[10:07] Il n'y avait que ChatGPT, et nous n'avons vu que ça.
[10:07] Il n'y avait que ChatGPT, et nous n'avons vu que ça. texte. Puis nous avons découvert que nous pouvions
[10:07] voyions que du texte.
[10:07] voyions que du texte. Puis nous avons découvert que nous
[10:09] Puis nous avons découvert que nous
[10:09] Puis nous avons découvert que nous pouvions connecter un terminal, un
[10:09] texte. Puis nous avons découvert que nous pouvions
[10:09] texte. Puis nous avons découvert que nous pouvions Connectez le terminal et le système de fichiers.
[10:11] pouvions connecter un terminal, un
[10:11] pouvions connecter un terminal, un système de fichiers. Et soudain, nous
[10:12] Connectez le terminal et le système de fichiers.
[10:12] Connectez le terminal et le système de fichiers. Et soudain, nous avions des agents qui
[10:13] système de fichiers. Et soudain, nous
[10:13] système de fichiers. Et soudain, nous avions des agents capables d'effectuer
[10:14] Et soudain, nous avions des agents qui
[10:15] Et soudain, nous avions des agents qui pourrait vraiment nous être utile.
[10:16] avions des agents capables d'effectuer
[10:16] avions des agents capables d'effectuer un travail utile pour nous. Au début,
[10:17] pourrait vraiment nous être utile.
[10:17] pourrait vraiment nous être utile. travail.
[10:18] travail.
[10:18] travail. Dans les premières étapes, nous avons dû
[10:19] un travail utile pour nous. Au début,
[10:19] un travail utile pour nous. Au début, nous devions construire des outils très
[10:20] Dans les premières étapes, nous avons dû
[10:20] Dans les premières étapes, nous avons dû créer des spécialistes très puissants
[10:21] nous devions construire des outils très
[10:21] nous devions construire des outils très robustes, des outils conçus
[10:22] robustes, des outils conçus
[10:22] robustes, des outils conçus spécifiquement pour être utilisés par
[10:23] créer des spécialistes très puissants
[10:23] créer des spécialistes très puissants outils qui seraient utilisés
[10:25] spécifiquement pour être utilisés par
[10:25] spécifiquement pour être utilisés par les agents.
[10:25] outils qui seraient utilisés
[10:25] outils qui seraient utilisés agents. La tendance actuelle est la suivante : parce que
[10:26] les agents.
[10:26] les agents. Désormais, la tendance est que, à mesure
[10:27] agents. La tendance actuelle est la suivante : parce que
[10:27] agents. La tendance actuelle est la suivante : parce que Ces modèles se sont améliorés, nous pouvons
[10:28] Désormais, la tendance est que, à mesure
[10:28] Désormais, la tendance est que, à mesure que ces modèles s'améliorent, on peut
[10:29] Ces modèles se sont améliorés, nous pouvons
[10:29] Ces modèles se sont améliorés, nous pouvons Il suffit de leur donner, par exemple, une ligne de commande
[10:30] que ces modèles s'améliorent, on peut
[10:30] que ces modèles s'améliorent, on peut simplement leur donner une invite bash
[10:32] simplement leur donner une invite bash
[10:32] simplement leur donner une invite bash et boum, ils sont opérationnels. Les
[10:32] Il suffit de leur donner, par exemple, une ligne de commande
[10:32] Il suffit de leur donner, par exemple, une ligne de commande Boum ! Et hop ! Ça marche déjà. Modèles
[10:34] et boum, ils sont opérationnels. Les
[10:34] et boum, ils sont opérationnels. Les modèles ont compris comment utiliser les
[10:34] Boum ! Et hop ! Ça marche déjà. Modèles
[10:34] Boum ! Et hop ! Ça marche déjà. Modèles appris à utiliser les indices pour
[10:35] modèles ont compris comment utiliser les
[10:36] modèles ont compris comment utiliser les invites pour être capables de gérer
[10:37] appris à utiliser les indices pour
[10:37] appris à utiliser les indices pour maîtriser des outils plus complexes.
[10:37] invites pour être capables de gérer
[10:37] invites pour être capables de gérer toutes les tâches de plus haut niveau.
[10:39] maîtriser des outils plus complexes.
[10:39] maîtriser des outils plus complexes. Mon ami Phil Schmidt a récemment parlé avec
[10:40] toutes les tâches de plus haut niveau.
[10:40] toutes les tâches de plus haut niveau. Mon ami Phil Schmidt a fait une
[10:41] Mon ami Phil Schmidt a fait une
[10:41] Mon ami Phil Schmidt a fait une présentation récente où il parlait de
[10:42] Mon ami Phil Schmidt a récemment parlé avec
[10:42] Mon ami Phil Schmidt a récemment parlé avec présentation, où il a parlé de la façon dont plusieurs
[10:43] présentation récente où il parlait de
[10:43] présentation récente où il parlait de cela, expliquant qu'il y a quelques
[10:44] présentation, où il a parlé de la façon dont plusieurs
[10:44] présentation, où il a parlé de la façon dont plusieurs Il y a des années, nous avions des flux de travail et
[10:44] cela, expliquant qu'il y a quelques
[10:44] cela, expliquant qu'il y a quelques années, nous avions des flux de travail
[10:45] années, nous avions des flux de travail
[10:45] années, nous avions des flux de travail où il fallait orchestrer le modèle de
[10:46] Il y a des années, nous avions des flux de travail et
[10:46] Il y a des années, nous avions des flux de travail et ont été contraints de gérer de manière très stricte
[10:47] où il fallait orchestrer le modèle de
[10:47] où il fallait orchestrer le modèle de manière très rigide.
[10:48] ont été contraints de gérer de manière très stricte
[10:48] ont été contraints de gérer de manière très stricte modèle.
[10:49] modèle.
[10:49] modèle. Et aujourd'hui, vous pouvez commencer à utiliser
[10:50] manière très rigide.
[10:50] manière très rigide. Aujourd'hui, vous pouvez passer à un
[10:51] Et aujourd'hui, vous pouvez commencer à utiliser
[10:51] Aujourd'hui, vous pouvez passer à un
[10:51] Et aujourd'hui, vous pouvez commencer à utiliser un seul outil pour l'agent, et
[10:51] Aujourd'hui, vous pouvez passer à un seul outil pour un agent et vous n'avez
[10:53] seul outil pour un agent et vous n'avez
[10:53] seul outil pour un agent et vous n'avez plus besoin d'autant de mécanismes de
[10:53] un seul outil pour l'agent, et
[10:53] un seul outil pour l'agent, et vous n'avez pratiquement pas besoin d'aide
[10:55] plus besoin d'autant de mécanismes de
[10:55] plus besoin d'autant de mécanismes de contrôle.
[10:55] vous n'avez pratiquement pas besoin d'aide
[10:55] vous n'avez pratiquement pas besoin d'aide infrastructure.
[10:57] contrôle.
[10:57] contrôle. Nous devrions donc étudier cela.
[10:57] infrastructure.
[10:57] infrastructure. Nous devrions donc enquêter sur cette question.
[11:00] Nous devrions donc enquêter sur cette question.
[11:00] Nous devrions donc enquêter sur cette question. C’est ce que le séminaire suivant explore.
[11:00] Nous devrions donc étudier cela.
[11:00] Nous devrions donc étudier cela. C'est ce qu'examine le prochain atelier
[11:02] C'est ce qu'examine le prochain atelier
[11:02] C'est ce qu'examine le prochain atelier .
[11:03] .
[11:03] . Il propose de considérer trois manières
[11:03] C’est ce que le séminaire suivant explore.
[11:03] C’est ce que le séminaire suivant explore. Il envisage trois manières différentes
[11:05] Il propose de considérer trois manières
[11:05] Il propose de considérer trois manières différentes de concevoir un outil pour
[11:05] Il envisage trois manières différentes
[11:05] Il envisage trois manières différentes Concevoir un outil pour cette tâche.
[11:07] différentes de concevoir un outil pour
[11:07] différentes de concevoir un outil pour une tâche.
[11:09] une tâche.
[11:09] une tâche. À gauche, il s'agit simplement
[11:09] Concevoir un outil pour cette tâche.
[11:09] Concevoir un outil pour cette tâche. À gauche, en utilisant simplement bash ou
[11:11] À gauche, il s'agit simplement
[11:11] À gauche, il s'agit simplement d'utiliser un élément de type bash, un
[11:12] À gauche, en utilisant simplement bash ou
[11:12] À gauche, en utilisant simplement bash ou interface terminale. Voilà ce que je
[11:13] d'utiliser un élément de type bash, un
[11:13] d'utiliser un élément de type bash, un terminal. C'est ce que j'appelle le côté
[11:14] interface terminale. Voilà ce que je
[11:14] interface terminale. Voilà ce que je Je l'appelle une approche de recherche.
[11:15] terminal. C'est ce que j'appelle le côté
[11:15] terminal. C'est ce que j'appelle le côté exploration. N'est-ce pas ? Vous partez
[11:16] Je l'appelle une approche de recherche.
[11:16] Je l'appelle une approche de recherche. Droite? Vous supposez que le modèle
[11:17] exploration. N'est-ce pas ? Vous partez
[11:17] exploration. N'est-ce pas ? Vous partez du principe que le modèle va trouver
[11:19] Droite? Vous supposez que le modèle
[11:19] Droite? Vous supposez que le modèle trouvera son propre chemin à partir des bases jusqu'à
[11:19] du principe que le modèle va trouver
[11:19] du principe que le modèle va trouver lui-même le moyen, à partir des
[11:21] lui-même le moyen, à partir des
[11:21] lui-même le moyen, à partir des fondamentaux, de résoudre le problème
[11:21] trouvera son propre chemin à partir des bases jusqu'à
[11:21] trouvera son propre chemin à partir des bases jusqu'à résoudre un problème spécifique.
[11:23] fondamentaux, de résoudre le problème
[11:23] fondamentaux, de résoudre le problème spécifique.
[11:25] spécifique.
[11:25] spécifique. D'un autre côté, à l'opposé, il s'agit
[11:25] résoudre un problème spécifique.
[11:25] résoudre un problème spécifique. En revanche, au pôle opposé —
[11:27] D'un autre côté, à l'opposé, il s'agit
[11:27] D'un autre côté, à l'opposé, il s'agit de construire un outil sur mesure qui
[11:27] En revanche, au pôle opposé —
[11:27] En revanche, au pôle opposé — création d'un outil spécial qui
[11:29] de construire un outil sur mesure qui
[11:29] de construire un outil sur mesure qui fait exactement le travail dont nous
[11:30] création d'un outil spécial qui
[11:30] création d'un outil spécial qui Cela correspond exactement à ce dont nous avons besoin.
[11:31] fait exactement le travail dont nous
[11:31] fait exactement le travail dont nous avons besoin.
[11:33] Cela correspond exactement à ce dont nous avons besoin.
[11:33] Cela correspond exactement à ce dont nous avons besoin. Dans ce cas, j'ai créé un intermédiaire
[11:33] avons besoin.
[11:33] avons besoin. Dans ce cas précis, j'ai conçu une
[11:35] Dans ce cas précis, j'ai conçu une
[11:35] Dans ce cas précis, j'ai conçu une solution intermédiaire où nous lui
[11:35] Dans ce cas, j'ai créé un intermédiaire
[11:35] Dans ce cas, j'ai créé un intermédiaire solution où nous proposons plusieurs
[11:37] solution intermédiaire où nous lui
[11:37] solution intermédiaire où nous lui donnons quelques outils GitHub pour
[11:37] solution où nous proposons plusieurs
[11:37] solution où nous proposons plusieurs Outils GitHub pour obtenir un peu
[11:39] Outils GitHub pour obtenir un peu
[11:39] Outils GitHub pour obtenir un peu diriger le modèle. La tâche consiste ici à…
[11:39] donnons quelques outils GitHub pour
[11:39] donnons quelques outils GitHub pour l'aider à avancer. La tâche ici est
[11:41] l'aider à avancer. La tâche ici est
[11:41] l'aider à avancer. La tâche ici est d'expliquer une requête de tirage (PR)
[11:41] diriger le modèle. La tâche consiste ici à…
[11:41] diriger le modèle. La tâche consiste ici à… Expliquer la PR GitHub. Donc, tout cela est logique.
[11:42] d'expliquer une requête de tirage (PR)
[11:42] d'expliquer une requête de tirage (PR) GitHub. Donc, tout cela s'articule assez
[11:44] Expliquer la PR GitHub. Donc, tout cela est logique.
[11:44] Expliquer la PR GitHub. Donc, tout cela est logique. connectés les uns aux autres. J'espère que vous
[11:44] GitHub. Donc, tout cela s'articule assez
[11:44] GitHub. Donc, tout cela s'articule assez bien.
[11:45] bien.
[11:45] bien. J'espère que vous percevez la tension
[11:46] connectés les uns aux autres. J'espère que vous
[11:46] connectés les uns aux autres. J'espère que vous voir la différence entre permettre
[11:47] J'espère que vous percevez la tension
[11:47] J'espère que vous percevez la tension ici entre laisser le modèle explorer les
[11:49] voir la différence entre permettre
[11:49] voir la différence entre permettre des modèles pour tout explorer par eux-mêmes, et donc,
[11:49] ici entre laisser le modèle explorer les
[11:49] ici entre laisser le modèle explorer les choses et trouver par lui-même, versus
[11:51] des modèles pour tout explorer par eux-mêmes, et donc,
[11:51] des modèles pour tout explorer par eux-mêmes, et donc, pour lui proposer des solutions toutes faites.
[11:51] choses et trouver par lui-même, versus
[11:51] choses et trouver par lui-même, versus lui fournir directement les solutions.
[11:54] pour lui proposer des solutions toutes faites.
[11:54] pour lui proposer des solutions toutes faites. Lorsque nous faisons cela, vous devriez courir
[11:54] lui fournir directement les solutions.
[11:54] lui fournir directement les solutions. Maintenant, quand nous faisons cela,
[11:55] Maintenant, quand nous faisons cela,
[11:55] Maintenant, quand nous faisons cela, c'est là que vous devriez les exécuter
[11:56] Lorsque nous faisons cela, vous devriez courir
[11:56] Lorsque nous faisons cela, vous devriez courir Essayez vous-même ces exemples.
[11:57] c'est là que vous devriez les exécuter
[11:57] c'est là que vous devriez les exécuter vous-mêmes et les modifier. Vous
[11:58] Essayez vous-même ces exemples.
[11:58] Essayez vous-même ces exemples. changement. Vous n'obtiendrez pas toujours
[11:59] vous-mêmes et les modifier. Vous
[11:59] vous-mêmes et les modifier. Vous n'obtiendrez pas toujours les mêmes
[12:00] changement. Vous n'obtiendrez pas toujours
[12:00] changement. Vous n'obtiendrez pas toujours mêmes résultats, mais, comme
[12:01] n'obtiendrez pas toujours les mêmes
[12:01] n'obtiendrez pas toujours les mêmes résultats, mais comme prévu, lorsque le
[12:02] mêmes résultats, mais, comme
[12:02] mêmes résultats, mais, comme attendu lorsque le modèle a bash-
[12:02] résultats, mais comme prévu, lorsque le
[12:02] résultats, mais comme prévu, lorsque le modèle dispose de l'invite bash, il
[12:04] modèle dispose de l'invite bash, il
[12:04] modèle dispose de l'invite bash, il cherche, il récupère et il définit son
[12:04] attendu lorsque le modèle a bash-
[12:04] attendu lorsque le modèle a bash- terminal, il se trouve et s'extrait lui-même
[12:06] cherche, il récupère et il définit son
[12:06] cherche, il récupère et il définit son propre processus de recherche dans le
[12:06] terminal, il se trouve et s'extrait lui-même
[12:06] terminal, il se trouve et s'extrait lui-même Des données sont nécessaires via le système.
[12:07] propre processus de recherche dans le
[12:07] propre processus de recherche dans le système.
[12:09] Des données sont nécessaires via le système.
[12:09] Des données sont nécessaires via le système. Quand je lui ai donné les outils GitHub, sous
[12:10] système.
[12:10] système. Lorsque je lui ai donné ces outils
[12:11] Quand je lui ai donné les outils GitHub, sous
[12:11] Quand je lui ai donné les outils GitHub, sous De nombreuses erreurs ont été commises lors de la première tentative.
[12:11] Lorsque je lui ai donné ces outils
[12:11] Lorsque je lui ai donné ces outils GitHub, la première fois, il a rencontré
[12:13] GitHub, la première fois, il a rencontré
[12:13] GitHub, la première fois, il a rencontré un tas d'erreurs car il ne savait pas
[12:13] De nombreuses erreurs ont été commises lors de la première tentative.
[12:13] De nombreuses erreurs ont été commises lors de la première tentative. parce qu'elle ne savait pas comment les utiliser
[12:15] parce qu'elle ne savait pas comment les utiliser
[12:15] parce qu'elle ne savait pas comment les utiliser utiliser. Donc, si vous donnez
[12:15] un tas d'erreurs car il ne savait pas
[12:15] un tas d'erreurs car il ne savait pas comment les utiliser. Donc, ce n'est pas
[12:16] comment les utiliser. Donc, ce n'est pas
[12:16] comment les utiliser. Donc, ce n'est pas parce que vous lui donnez des outils que
[12:17] utiliser. Donc, si vous donnez
[12:17] utiliser. Donc, si vous donnez outils, cela ne signifie pas que tout
[12:17] parce que vous lui donnez des outils que
[12:17] parce que vous lui donnez des outils que cela va nécessairement fonctionner.
[12:18] outils, cela ne signifie pas que tout
[12:18] outils, cela ne signifie pas que tout Ça marchera à coup sûr. Et quand je lui ai donné
[12:19] cela va nécessairement fonctionner.
[12:19] cela va nécessairement fonctionner. Et quand je lui ai donné cet outil
[12:20] Ça marchera à coup sûr. Et quand je lui ai donné
[12:20] Ça marchera à coup sûr. Et quand je lui ai donné outil spécial, ça a fonctionné
[12:21] Et quand je lui ai donné cet outil
[12:21] Et quand je lui ai donné cet outil personnalisé, il a parfaitement
[12:23] outil spécial, ça a fonctionné
[12:23] outil spécial, ça a fonctionné idéalement.
[12:23] personnalisé, il a parfaitement
[12:23] personnalisé, il a parfaitement fonctionné. Il a récupéré toutes les
[12:24] idéalement.
[12:24] idéalement. Il a téléchargé tout ce dont il avait besoin et même
[12:25] fonctionné. Il a récupéré toutes les
[12:25] fonctionné. Il a récupéré toutes les données, a même fait des choses en plus
[12:26] Il a téléchargé tout ce dont il avait besoin et même
[12:26] Il a téléchargé tout ce dont il avait besoin et même a fait quelque chose de plus, et voici comment
[12:27] données, a même fait des choses en plus
[12:27] données, a même fait des choses en plus , et voici à quoi ressemblent les
[12:28] a fait quelque chose de plus, et voici comment
[12:28] a fait quelque chose de plus, et voici comment Voici à quoi ressemblent les résultats à la fin. Tu peux
[12:29] , et voici à quoi ressemblent les
[12:29] , et voici à quoi ressemblent les résultats à la fin.
[12:30] Voici à quoi ressemblent les résultats à la fin. Tu peux
[12:30] Voici à quoi ressemblent les résultats à la fin. Tu peux On constate ici beaucoup moins de difficultés.
[12:30] résultats à la fin.
[12:30] résultats à la fin. Vous pouvez voir qu'il y a beaucoup
[12:32] Vous pouvez voir qu'il y a beaucoup
[12:32] Vous pouvez voir qu'il y a beaucoup moins d'appels ici quand j'ai utilisé un
[12:32] On constate ici beaucoup moins de difficultés.
[12:32] On constate ici beaucoup moins de difficultés. J'ai utilisé mon propre outil. Tous
[12:33] moins d'appels ici quand j'ai utilisé un
[12:33] moins d'appels ici quand j'ai utilisé un outil personnalisé.
[12:34] J'ai utilisé mon propre outil. Tous
[12:34] J'ai utilisé mon propre outil. Tous Ils se sont terminés à peu près en même temps.
[12:35] outil personnalisé.
[12:35] outil personnalisé. Ils se sont tous terminés à peu près au
[12:36] Ils se sont tous terminés à peu près au
[12:36] Ils se sont tous terminés à peu près au même moment. Je veux dire, le terminal a
[12:36] Ils se sont terminés à peu près en même temps.
[12:36] Ils se sont terminés à peu près en même temps. au moment précis. Je veux dire, terminal
[12:38] même moment. Je veux dire, le terminal a
[12:38] même moment. Je veux dire, le terminal a en fait été un peu plus rapide.
[12:38] au moment précis. Je veux dire, terminal
[12:38] au moment précis. Je veux dire, terminal J'ai en fait réussi un peu plus vite. Et vous aussi
[12:40] en fait été un peu plus rapide.
[12:40] en fait été un peu plus rapide. Et puis, vous pouvez voir que
[12:40] J'ai en fait réussi un peu plus vite. Et vous aussi
[12:40] J'ai en fait réussi un peu plus vite. Et vous aussi vous pouvez constater que l'utilisation des jetons,
[12:41] Et puis, vous pouvez voir que
[12:41] Et puis, vous pouvez voir que l'utilisation des jetons varie aussi pas
[12:42] vous pouvez constater que l'utilisation des jetons,
[12:42] vous pouvez constater que l'utilisation des jetons, Bien sûr, cela varie aussi beaucoup.
[12:43] l'utilisation des jetons varie aussi pas
[12:43] l'utilisation des jetons varie aussi pas mal, bien sûr.
[12:44] Bien sûr, cela varie aussi beaucoup.
[12:44] Bien sûr, cela varie aussi beaucoup. Donc, encore une fois, une réponse claire
[12:44] mal, bien sûr.
[12:44] mal, bien sûr. Donc encore une fois, il n'y a pas de
[12:46] Donc encore une fois, il n'y a pas de
[12:46] Donc encore une fois, il n'y a pas de réponse unique ici.
[12:46] Donc, encore une fois, une réponse claire
[12:46] Donc, encore une fois, une réponse claire Il n'y en a pas ici. Je veux que vous compreniez ce que
[12:47] réponse unique ici.
[12:47] réponse unique ici. Je veux que vous compreniez les
[12:49] Il n'y en a pas ici. Je veux que vous compreniez ce que
[12:49] Il n'y en a pas ici. Je veux que vous compreniez ce que il existe des compromis entre seulement
[12:49] Je veux que vous compreniez les
[12:49] Je veux que vous compreniez les compromis entre se contenter de l'invite
[12:50] il existe des compromis entre seulement
[12:50] il existe des compromis entre seulement s'appuyer sur l'invite de commande bash, et donc cela
[12:51] compromis entre se contenter de l'invite
[12:51] compromis entre se contenter de l'invite bash et prendre le temps de créer un
[12:52] s'appuyer sur l'invite de commande bash, et donc cela
[12:52] s'appuyer sur l'invite de commande bash, et donc cela consacrer du temps à créer un spécial
[12:53] bash et prendre le temps de créer un
[12:53] bash et prendre le temps de créer un outil personnalisé pour une tâche
[12:55] consacrer du temps à créer un spécial
[12:55] consacrer du temps à créer un spécial outil pour une tâche spécifique.
[12:55] outil personnalisé pour une tâche
[12:55] outil personnalisé pour une tâche spécifique.
[12:58] spécifique.
[12:58] spécifique. Et voyez-vous, nous parlons d'outils
[12:58] outil pour une tâche spécifique.
[12:58] outil pour une tâche spécifique. Écoutez, nous en parlons depuis longtemps.
[13:00] Et voyez-vous, nous parlons d'outils
[13:00] Et voyez-vous, nous parlons d'outils personnalisés depuis longtemps. L'année
[13:00] Écoutez, nous en parlons depuis longtemps.
[13:00] Écoutez, nous en parlons depuis longtemps. outils spéciaux.
[13:02] outils spéciaux.
[13:02] outils spéciaux. L'année dernière, j'ai passé du temps à parler
[13:02] personnalisés depuis longtemps. L'année
[13:02] personnalisés depuis longtemps. L'année dernière, j'ai passé du temps à parler
[13:04] L'année dernière, j'ai passé du temps à parler
[13:04] L'année dernière, j'ai passé du temps à parler À propos de l'ingénierie du contexte. Fournissons
[13:04] dernière, j'ai passé du temps à parler
[13:04] dernière, j'ai passé du temps à parler d'ingénierie du contexte.
[13:06] d'ingénierie du contexte.
[13:06] d'ingénierie du contexte. Fournissons-vous des outils de
[13:07] À propos de l'ingénierie du contexte. Fournissons
[13:07] À propos de l'ingénierie du contexte. Fournissons vos outils de recherche spéciaux.
[13:07] Fournissons-vous des outils de
[13:07] Fournissons-vous des outils de récupération spécifiques.
[13:09] vos outils de recherche spéciaux.
[13:09] vos outils de recherche spéciaux. Nous avons parlé de l'utilisation des mots-clés.
[13:09] récupération spécifiques.
[13:09] récupération spécifiques. Nous avons parlé de l'utilisation de
[13:11] Nous avons parlé de l'utilisation de
[13:11] Nous avons parlé de l'utilisation de mots-clés grep, de BM25 et d'embeddings
[13:12] Nous avons parlé de l'utilisation des mots-clés.
[13:12] Nous avons parlé de l'utilisation des mots-clés. grep, BM25 et mots sémantiques
[13:13] mots-clés grep, de BM25 et d'embeddings
[13:13] mots-clés grep, de BM25 et d'embeddings sémantiques.
[13:14] grep, BM25 et mots sémantiques
[13:14] grep, BM25 et mots sémantiques Intégrations. Et puis soudain, nous sommes passés à autre chose.
[13:15] sémantiques.
[13:15] sémantiques. Et puis soudainement, nous sommes passés
[13:16] Intégrations. Et puis soudain, nous sommes passés à autre chose.
[13:16] Intégrations. Et puis soudain, nous sommes passés à autre chose. pour représenter graphiquement le chiffon et toutes ces approches
[13:17] Et puis soudainement, nous sommes passés
[13:17] Et puis soudainement, nous sommes passés au graph rag et à toutes ces approches
[13:18] au graph rag et à toutes ces approches
[13:18] au graph rag et à toutes ces approches pour vous aider à récupérer des données
[13:18] pour représenter graphiquement le chiffon et toutes ces approches
[13:18] pour représenter graphiquement le chiffon et toutes ces approches vous aider dans vos recherches.
[13:20] pour vous aider à récupérer des données
[13:20] pour vous aider à récupérer des données .
[13:20] vous aider dans vos recherches.
[13:20] vous aider dans vos recherches. Et nous savons qu'il existe différentes façons de procéder.
[13:21] .
[13:21] . Et nous savons qu'il existe différentes
[13:22] Et nous savons qu'il existe différentes façons de procéder.
[13:22] Et nous savons qu'il existe différentes façons de procéder. faire : du chiffon traditionnel, où vous
[13:23] Et nous savons qu'il existe différentes
[13:23] Et nous savons qu'il existe différentes manières de procéder, du rag
[13:24] faire : du chiffon traditionnel, où vous
[13:24] faire : du chiffon traditionnel, où vous il suffit d'utiliser l'outil pour
[13:24] manières de procéder, du rag
[13:24] manières de procéder, du rag traditionnel où vous utilisez l'outil
[13:26] il suffit d'utiliser l'outil pour
[13:26] il suffit d'utiliser l'outil pour obtenir des données, avant de connecter le modèle, pour
[13:27] traditionnel où vous utilisez l'outil
[13:27] traditionnel où vous utilisez l'outil pour simplement récupérer, à :
[13:28] pour simplement récupérer, à :
[13:28] pour simplement récupérer, à : connectons un modèle pour récupérer des
[13:29] obtenir des données, avant de connecter le modèle, pour
[13:29] obtenir des données, avant de connecter le modèle, pour avec lequel nous pouvons obtenir
[13:31] avec lequel nous pouvons obtenir
[13:31] avec lequel nous pouvons obtenir les informations, mais si elles ne sont pas disponibles pour nous
[13:31] connectons un modèle pour récupérer des
[13:31] connectons un modèle pour récupérer des éléments, et si cela ne nous convient
[13:32] les informations, mais si elles ne sont pas disponibles pour nous
[13:32] les informations, mais si elles ne sont pas disponibles pour nous Par exemple, nous demandons un modèle
[13:33] éléments, et si cela ne nous convient
[13:33] éléments, et si cela ne nous convient pas, nous demandons au modèle de
[13:34] Par exemple, nous demandons un modèle
[13:34] Par exemple, nous demandons un modèle Repensez, reformulez la demande de manière à ce que
[13:35] pas, nous demandons au modèle de
[13:35] pas, nous demandons au modèle de repenser et reformuler la requête
[13:36] Repensez, reformulez la demande de manière à ce que
[13:36] Repensez, reformulez la demande de manière à ce que à un autre et éventuellement obtenir des informations
[13:36] repenser et reformuler la requête
[13:36] repenser et reformuler la requête différemment pour peut-être extraire
[13:38] différemment pour peut-être extraire
[13:38] différemment pour peut-être extraire l'information ainsi. Ce sont donc tous
[13:39] à un autre et éventuellement obtenir des informations
[13:39] à un autre et éventuellement obtenir des informations donc. Ce ne sont là que quelques exemples.
[13:40] l'information ainsi. Ce sont donc tous
[13:40] l'information ainsi. Ce sont donc tous des exemples d'outils que nous utilisons
[13:40] donc. Ce ne sont là que quelques exemples.
[13:40] donc. Ce ne sont là que quelques exemples. les outils que nous utilisons. ET
[13:42] des exemples d'outils que nous utilisons
[13:42] des exemples d'outils que nous utilisons .
[13:42] .
[13:42] . De nos jours, si vous travaillez sur du
[13:42] les outils que nous utilisons. ET
[13:42] les outils que nous utilisons. ET Aujourd'hui, si vous travaillez avec du code,
[13:44] De nos jours, si vous travaillez sur du
[13:44] De nos jours, si vous travaillez sur du code, par exemple, vous pouvez utiliser
[13:45] Aujourd'hui, si vous travaillez avec du code,
[13:45] Aujourd'hui, si vous travaillez avec du code, par exemple, vous pouvez utiliser
[13:46] code, par exemple, vous pouvez utiliser
[13:46] code, par exemple, vous pouvez utiliser des outils comme un graph rag qui
[13:47] par exemple, vous pouvez utiliser
[13:47] par exemple, vous pouvez utiliser des outils comme GraphRag, qui
[13:48] des outils comme un graph rag qui
[13:48] des outils comme un graph rag qui examine toutes les relations dans votre
[13:49] des outils comme GraphRag, qui
[13:49] des outils comme GraphRag, qui prend en compte toutes les connexions de votre base de code
[13:50] examine toutes les relations dans votre
[13:50] examine toutes les relations dans votre base de code, cartographie tous les
[13:51] prend en compte toutes les connexions de votre base de code
[13:51] prend en compte toutes les connexions de votre base de code base de données, affiche tous les fragments et
[13:52] base de code, cartographie tous les
[13:52] base de code, cartographie tous les éléments et vous aide à effectuer des
[13:53] base de données, affiche tous les fragments et
[13:53] base de données, affiche tous les fragments et permet de formuler des demandes plus efficaces
[13:54] éléments et vous aide à effectuer des
[13:54] éléments et vous aide à effectuer des requêtes plus efficaces sur de grandes
[13:56] permet de formuler des demandes plus efficaces
[13:56] permet de formuler des demandes plus efficaces de grandes quantités d'informations. Et je l'ai fait.
[13:56] requêtes plus efficaces sur de grandes
[13:56] requêtes plus efficaces sur de grandes quantités d'informations.
[13:58] quantités d'informations.
[13:58] quantités d'informations. Et j'ai fait une publication sur
[13:58] de grandes quantités d'informations. Et je l'ai fait.
[13:58] de grandes quantités d'informations. Et je l'ai fait. article sur l'utilisation de Get Nexus,
[14:00] Et j'ai fait une publication sur
[14:00] Et j'ai fait une publication sur l'utilisation de Get Nexus par exemple.
[14:00] article sur l'utilisation de Get Nexus,
[14:00] article sur l'utilisation de Get Nexus, Par exemple, de cette manière. Écoutez, il y a
[14:02] l'utilisation de Get Nexus par exemple.
[14:02] l'utilisation de Get Nexus par exemple. Et voyez-vous, il y a de nombreuses
[14:02] Par exemple, de cette manière. Écoutez, il y a
[14:02] Par exemple, de cette manière. Écoutez, il y a de nombreuses façons d'utiliser
[14:03] Et voyez-vous, il y a de nombreuses
[14:03] Et voyez-vous, il y a de nombreuses façons d'utiliser des outils. Vous
[14:04] de nombreuses façons d'utiliser
[14:04] de nombreuses façons d'utiliser outils. Vous pouvez utiliser
[14:04] façons d'utiliser des outils. Vous
[14:04] façons d'utiliser des outils. Vous pouvez utiliser des CLI, vous pouvez
[14:06] outils. Vous pouvez utiliser
[14:06] outils. Vous pouvez utiliser CLI, vous pouvez utiliser MCP pour
[14:07] pouvez utiliser des CLI, vous pouvez
[14:07] pouvez utiliser des CLI, vous pouvez utiliser des MCP pour faire cela. Mais
[14:07] CLI, vous pouvez utiliser MCP pour
[14:07] CLI, vous pouvez utiliser MCP pour pour le mettre en œuvre d'une manière ou d'une autre. Mais les outils—
[14:09] utiliser des MCP pour faire cela. Mais
[14:09] utiliser des MCP pour faire cela. Mais les outils sont géniaux, n'est-ce pas ?
[14:09] pour le mettre en œuvre d'une manière ou d'une autre. Mais les outils—
[14:09] pour le mettre en œuvre d'une manière ou d'une autre. Mais les outils— C'est formidable, n'est-ce pas ? Ils aident
[14:11] les outils sont géniaux, n'est-ce pas ?
[14:11] les outils sont géniaux, n'est-ce pas ? Ils aident nos agents à accomplir des
[14:11] C'est formidable, n'est-ce pas ? Ils aident
[14:11] C'est formidable, n'est-ce pas ? Ils aident nos agents pour effectuer le travail. Mais ici
[14:12] Ils aident nos agents à accomplir des
[14:12] Ils aident nos agents à accomplir des choses.
[14:13] choses.
[14:13] choses. Mais voici ce à quoi vous devez faire
[14:14] nos agents pour effectuer le travail. Mais ici
[14:14] nos agents pour effectuer le travail. Mais ici Éléments à prendre en compte. Toutes ces définitions
[14:14] Mais voici ce à quoi vous devez faire
[14:14] Mais voici ce à quoi vous devez faire attention.
[14:15] attention.
[14:15] attention. Toutes ces définitions d'outils,
[14:16] Éléments à prendre en compte. Toutes ces définitions
[14:16] Éléments à prendre en compte. Toutes ces définitions des outils, vous savez ?
[14:17] Toutes ces définitions d'outils,
[14:17] Toutes ces définitions d'outils, n'est-ce pas ?
[14:19] des outils, vous savez ?
[14:19] des outils, vous savez ? Vous devez expliquer les modèles qui
[14:19] n'est-ce pas ?
[14:19] n'est-ce pas ? Vous devez expliquer au modèle quels
[14:21] Vous devez expliquer au modèle quels
[14:21] Vous devez expliquer au modèle quels outils sont disponibles, ils peuvent
[14:21] Vous devez expliquer les modèles qui
[14:21] Vous devez expliquer les modèles qui vous avez les outils, et ils peuvent
[14:23] outils sont disponibles, ils peuvent
[14:23] outils sont disponibles, ils peuvent commencer à occuper tout votre contexte
[14:23] vous avez les outils, et ils peuvent
[14:23] vous avez les outils, et ils peuvent commencer à occuper tout votre contexte. Ils
[14:25] commencer à occuper tout votre contexte
[14:25] commencer à occuper tout votre contexte .
[14:25] commencer à occuper tout votre contexte. Ils
[14:25] commencer à occuper tout votre contexte. Ils peut le surcharger. Par conséquent, beaucoup
[14:26] .
[14:26] . Ils peuvent le saturer. C'est donc pour
[14:28] peut le surcharger. Par conséquent, beaucoup
[14:28] peut le surcharger. Par conséquent, beaucoup Les gens sont maintenant passés à l'utilisation
[14:28] Ils peuvent le saturer. C'est donc pour
[14:28] Ils peuvent le saturer. C'est donc pour cela que beaucoup de gens utilisent
[14:29] cela que beaucoup de gens utilisent
[14:29] cela que beaucoup de gens utilisent maintenant la recherche, afin de trouver
[14:30] Les gens sont maintenant passés à l'utilisation
[14:30] Les gens sont maintenant passés à l'utilisation effectuez une recherche pour trouver ce dont vous avez besoin.
[14:31] maintenant la recherche, afin de trouver
[14:31] effectuez une recherche pour trouver ce dont vous avez besoin.
[14:31] maintenant la recherche, afin de trouver les outils au moment où ils en ont
[14:31] effectuez une recherche pour trouver ce dont vous avez besoin. n'utiliser les outils que lorsqu'ils sont nécessaires
[14:33] les outils au moment où ils en ont
[14:33] les outils au moment où ils en ont besoin.
[14:33] n'utiliser les outils que lorsqu'ils sont nécessaires
[14:33] n'utiliser les outils que lorsqu'ils sont nécessaires nécessaire.
[14:34] besoin.
[14:34] besoin. Cloudflare a fait une publication il y a
[14:35] nécessaire.
[14:35] nécessaire. Cloudflare il y a environ six mois
[14:36] Cloudflare a fait une publication il y a
[14:36] Cloudflare a fait une publication il y a environ six mois expliquant comment ils
[14:37] Cloudflare il y a environ six mois
[14:37] Cloudflare il y a environ six mois ont publié un article sur la façon dont ils
[14:38] environ six mois expliquant comment ils
[14:38] environ six mois expliquant comment ils ont procédé sur des milliers de leurs
[14:39] ont publié un article sur la façon dont ils
[14:39] ont publié un article sur la façon dont ils ils ont fait cela pour des milliers de leurs points de terminaison,
[14:40] ont procédé sur des milliers de leurs
[14:40] ont procédé sur des milliers de leurs points de terminaison et ils ont
[14:41] ils ont fait cela pour des milliers de leurs points de terminaison,
[14:41] ils ont fait cela pour des milliers de leurs points de terminaison, en créant un programme de recherche et
[14:42] points de terminaison et ils ont
[14:42] points de terminaison et ils ont construit une sorte de programme de
[14:43] en créant un programme de recherche et
[14:43] en créant un programme de recherche et répondre à ces demandes.
[14:43] construit une sorte de programme de
[14:43] construit une sorte de programme de recherche et d'exécution pour cela.
[14:45] recherche et d'exécution pour cela.
[14:45] recherche et d'exécution pour cela. C'est donc l'une des façons de faire.
[14:45] répondre à ces demandes.
[14:45] répondre à ces demandes. Voilà donc une façon de procéder. Pas
[14:48] Voilà donc une façon de procéder. Pas
[14:48] Voilà donc une façon de procéder. Pas Je ne sais pas si vous êtes au courant, mais les modèles
[14:49] C'est donc l'une des façons de faire.
[14:49] C'est donc l'une des façons de faire. Maintenant, je ne sais pas si vous le
[14:49] Je ne sais pas si vous êtes au courant, mais les modèles
[14:49] Je ne sais pas si vous êtes au courant, mais les modèles La prise de décision est populaire en ce moment, donc je
[14:50] Maintenant, je ne sais pas si vous le
[14:50] Maintenant, je ne sais pas si vous le savez, mais les modèles de décision sont
[14:51] savez, mais les modèles de décision sont
[14:51] savez, mais les modèles de décision sont très tendance, alors j'ai même fait des
[14:51] La prise de décision est populaire en ce moment, donc je
[14:51] La prise de décision est populaire en ce moment, donc je a même expérimenté l'utilisation
[14:53] très tendance, alors j'ai même fait des
[14:53] très tendance, alors j'ai même fait des essais avec des modèles de décision pour
[14:54] a même expérimenté l'utilisation
[14:54] a même expérimenté l'utilisation de tels modèles pour cela. Maintenant, celui-ci
[14:54] essais avec des modèles de décision pour
[14:54] essais avec des modèles de décision pour cela.
[14:55] cela.
[14:55] cela. Ce visuel est horrible, mais laissez-moi
[14:55] de tels modèles pour cela. Maintenant, celui-ci
[14:56] de tels modèles pour cela. Maintenant, celui-ci Les images sont affreuses, mais laissez-moi
[14:57] Ce visuel est horrible, mais laissez-moi
[14:57] Ce visuel est horrible, mais laissez-moi vous l'expliquer.
[14:58] Les images sont affreuses, mais laissez-moi
[14:58] Les images sont affreuses, mais laissez-moi Expliquez-le. À droite, nous voyons que
[14:59] vous l'expliquer.
[14:59] vous l'expliquer. Sur la droite, on voit que le nombre
[15:00] Expliquez-le. À droite, nous voyons que
[15:00] Expliquez-le. À droite, nous voyons que nombre total de jetons et temps
[15:01] Sur la droite, on voit que le nombre
[15:01] Sur la droite, on voit que le nombre total de jetons et le temps écoulé sont
[15:02] nombre total de jetons et temps
[15:02] nombre total de jetons et temps Les exécutions sont beaucoup plus courtes et plus rapides.
[15:02] total de jetons et le temps écoulé sont
[15:02] total de jetons et le temps écoulé sont bien moindres, c'est plus rapide.
[15:05] Les exécutions sont beaucoup plus courtes et plus rapides.
[15:05] Les exécutions sont beaucoup plus courtes et plus rapides. Et voici ce que j'ai fait : j'ai utilisé le modèle
[15:05] bien moindres, c'est plus rapide.
[15:05] bien moindres, c'est plus rapide. Ce que j'ai fait, c'est utiliser un
[15:07] Et voici ce que j'ai fait : j'ai utilisé le modèle
[15:07] Et voici ce que j'ai fait : j'ai utilisé le modèle prendre des décisions pour s'aider soi-même
[15:08] Ce que j'ai fait, c'est utiliser un
[15:08] Ce que j'ai fait, c'est utiliser un modèle de décision pour m'aider à
[15:09] prendre des décisions pour s'aider soi-même
[15:09] prendre des décisions pour s'aider soi-même comprendre quels outils conviennent à
[15:10] modèle de décision pour m'aider à
[15:10] modèle de décision pour m'aider à déterminer les bons outils pour une
[15:11] comprendre quels outils conviennent à
[15:11] comprendre quels outils conviennent à tâche. Donc, au lieu de chercher, le modèle
[15:12] déterminer les bons outils pour une
[15:12] déterminer les bons outils pour une tâche. Au lieu d'une recherche, c'est le
[15:13] tâche. Donc, au lieu de chercher, le modèle
[15:13] tâche. Donc, au lieu de chercher, le modèle Elle les a choisis elle-même. Alors finalement j'ai changé.
[15:14] tâche. Au lieu d'une recherche, c'est le
[15:14] tâche. Au lieu d'une recherche, c'est le modèle qui a choisi. Je suis donc passé
[15:15] modèle qui a choisi. Je suis donc passé
[15:15] modèle qui a choisi. Je suis donc passé d'une cinquantaine d'outils à
[15:16] Elle les a choisis elle-même. Alors finalement j'ai changé.
[15:16] Elle les a choisis elle-même. Alors finalement j'ai changé. d'environ 50 instruments. Modèle
[15:16] d'une cinquantaine d'outils à
[15:16] d'une cinquantaine d'outils à quelques-uns. Le modèle a dit : « Hé, je
[15:17] d'environ 50 instruments. Modèle
[15:17] d'environ 50 instruments. Modèle dit-il : « Hé, je n'ai besoin que de ces trois-là. »
[15:18] quelques-uns. Le modèle a dit : « Hé, je
[15:18] quelques-uns. Le modèle a dit : « Hé, je n'ai besoin que de ces trois outils pour
[15:19] dit-il : « Hé, je n'ai besoin que de ces trois-là. »
[15:19] dit-il : « Hé, je n'ai besoin que de ces trois-là. » des outils pour y parvenir. Des modèles
[15:20] n'ai besoin que de ces trois outils pour
[15:20] n'ai besoin que de ces trois outils pour le faire ».
[15:21] le faire ».
[15:21] le faire ». Les modèles de décision fonctionnent
[15:21] des outils pour y parvenir. Des modèles
[15:21] des outils pour y parvenir. Des modèles La prise de décision est très rapide. ET
[15:22] Les modèles de décision fonctionnent
[15:22] Les modèles de décision fonctionnent très rapidement.
[15:23] La prise de décision est très rapide. ET
[15:23] La prise de décision est très rapide. ET Je pense que nous en verrons d'autres.
[15:24] très rapidement.
[15:24] très rapidement. Je pense que nous verrons davantage de
[15:25] Je pense que nous en verrons d'autres.
[15:25] Je pense que nous en verrons d'autres. modèles de prise de décision, et nous
[15:25] Je pense que nous verrons davantage de
[15:25] Je pense que nous verrons davantage de ces modèles de décision ; nous en
[15:26] modèles de prise de décision, et nous
[15:26] modèles de prise de décision, et nous Nous en reparlerons plus tard, dans son contexte.
[15:27] ces modèles de décision ; nous en
[15:27] ces modèles de décision ; nous en reparlerons plus tard, car ils ajoutent
[15:28] Nous en reparlerons plus tard, dans son contexte.
[15:28] Nous en reparlerons plus tard, dans son contexte. harnais, parce qu'ils
[15:28] reparlerons plus tard, car ils ajoutent
[15:28] reparlerons plus tard, car ils ajoutent une touche d'intelligence aux systèmes.
[15:29] harnais, parce qu'ils
[15:29] harnais, parce qu'ils contribuer à ajouter un peu d'intelligence. ET
[15:31] une touche d'intelligence aux systèmes.
[15:31] une touche d'intelligence aux systèmes. Il existe un document, Jev Agent Harness
[15:32] contribuer à ajouter un peu d'intelligence. ET
[15:32] contribuer à ajouter un peu d'intelligence. ET Voici un article, Jev Agent Harness, qui
[15:33] Il existe un document, Jev Agent Harness
[15:33] Il existe un document, Jev Agent Harness , qui traite explicitement de ce type
[15:34] Voici un article, Jev Agent Harness, qui
[15:34] Voici un article, Jev Agent Harness, qui il vous parle directement de cette approche.
[15:36] , qui traite explicitement de ce type
[15:36] , qui traite explicitement de ce type d'approche pour vous.
[15:38] il vous parle directement de cette approche.
[15:38] il vous parle directement de cette approche. En résumé&nbsp;: les outils sont
[15:38] d'approche pour vous.
[15:38] d'approche pour vous. Résumons : les outils sont formidables,
[15:40] Résumons : les outils sont formidables,
[15:40] Résumons : les outils sont formidables, mais il faut être vigilant en les
[15:40] En résumé&nbsp;: les outils sont
[15:40] En résumé&nbsp;: les outils sont C'est super, mais quand vous les utilisez,
[15:42] mais il faut être vigilant en les
[15:42] mais il faut être vigilant en les utilisant, n'est-ce pas ? Assurez-vous
[15:43] C'est super, mais quand vous les utilisez,
[15:43] C'est super, mais quand vous les utilisez, N'est-ce pas ? Assurez-vous de choisir
[15:44] utilisant, n'est-ce pas ? Assurez-vous
[15:44] utilisant, n'est-ce pas ? Assurez-vous de choisir le bon outil, d'avoir les
[15:45] N'est-ce pas ? Assurez-vous de choisir
[15:45] N'est-ce pas ? Assurez-vous de choisir l'outil adéquat, vous avez le bon
[15:46] de choisir le bon outil, d'avoir les
[15:46] de choisir le bon outil, d'avoir les bons arguments et valeurs, et de penser
[15:47] l'outil adéquat, vous avez le bon
[15:47] l'outil adéquat, vous avez le bon arguments et significations, et réfléchissez à
[15:48] bons arguments et valeurs, et de penser
[15:48] bons arguments et valeurs, et de penser à la séquence d'exécution.
[15:49] arguments et significations, et réfléchissez à
[15:49] arguments et significations, et réfléchissez à séquence d'actions. Et comment allons-nous communiquer ?
[15:50] à la séquence d'exécution.
[15:50] à la séquence d'exécution. Comme nous le verrons plus tard, vos
[15:51] séquence d'actions. Et comment allons-nous communiquer ?
[15:51] séquence d'actions. Et comment allons-nous communiquer ? plus tard, vos outils devraient
[15:52] Comme nous le verrons plus tard, vos
[15:52] Comme nous le verrons plus tard, vos outils doivent vous fournir des preuves
[15:54] plus tard, vos outils devraient
[15:54] plus tard, vos outils devraient vous fournir des preuves fiables.
[15:55] outils doivent vous fournir des preuves
[15:55] outils doivent vous fournir des preuves solides.
[15:56] vous fournir des preuves fiables.
[15:56] vous fournir des preuves fiables. Se relever de ses erreurs.
[15:57] solides.
[15:57] solides. Ils doivent permettre de corriger les
[15:58] Ils doivent permettre de corriger les
[15:58] Ils doivent permettre de corriger les erreurs. Ils doivent vous dire si la
[15:58] Se relever de ses erreurs.
[15:58] Se relever de ses erreurs. Indiquez si vous avez effectivement terminé
[15:59] erreurs. Ils doivent vous dire si la
[15:59] erreurs. Ils doivent vous dire si la tâche a été réellement accomplie ou non
[16:00] Indiquez si vous avez effectivement terminé
[16:00] Indiquez si vous avez effectivement terminé tâche ou non.
[16:01] tâche a été réellement accomplie ou non
[16:01] tâche a été réellement accomplie ou non .
[16:02] tâche ou non.
[16:02] tâche ou non. Tout ceci vous sera utile.
[16:02] .
[16:02] . Autant d'éléments très utiles.
[16:04] Tout ceci vous sera utile.
[16:05] Tout ceci vous sera utile. Bien.
[16:05] Autant d'éléments très utiles.
[16:05] Autant d'éléments très utiles. Très bien.
[16:06] Très bien.
[16:06] Très bien. Nous allons passer à l'étape suivante, à
[16:06] Bien.
[16:06] Bien. Ensemble, nous passerons à la suite
[16:09] Ensemble, nous passerons à la suite
[16:09] Ensemble, nous passerons à la suite étape, à savoir le contexte et la mémoire.
[16:09] Nous allons passer à l'étape suivante, à
[16:09] Nous allons passer à l'étape suivante, à savoir le contexte et la mémoire.
[16:12] savoir le contexte et la mémoire.
[16:12] savoir le contexte et la mémoire. Wouah. C'est un vaste sujet.
[16:12] étape, à savoir le contexte et la mémoire.
[16:12] étape, à savoir le contexte et la mémoire. Hum hum. C'est une grande zone.
[16:14] Hum hum. C'est une grande zone.
[16:14] Hum hum. C'est une grande zone. Pour commencer, nous savons tous que
[16:14] Wouah. C'est un vaste sujet.
[16:14] Wouah. C'est un vaste sujet. Pour commencer, nous savons tous que le
[16:17] Pour commencer, nous savons tous que
[16:17] Pour commencer, nous savons tous que Il y a un contexte plus large, et nous devons l'utiliser.
[16:17] Pour commencer, nous savons tous que le
[16:17] Pour commencer, nous savons tous que le contexte est vaste et qu'il faut le
[16:19] Il y a un contexte plus large, et nous devons l'utiliser.
[16:19] Il y a un contexte plus large, et nous devons l'utiliser. gérer.
[16:19] contexte est vaste et qu'il faut le
[16:19] contexte est vaste et qu'il faut le gérer.
[16:21] gérer.
[16:21] gérer. Et la gestion de la qualité de ce contexte
[16:22] gérer.
[16:22] gérer. En gérant la qualité de cette fenêtre
[16:24] Et la gestion de la qualité de ce contexte
[16:24] Et la gestion de la qualité de ce contexte fenêtres, nous savons que nous pouvons significativement
[16:24] En gérant la qualité de cette fenêtre
[16:24] En gérant la qualité de cette fenêtre contextuelle, nous savons que nous
[16:26] fenêtres, nous savons que nous pouvons significativement
[16:26] fenêtres, nous savons que nous pouvons significativement améliorer la précision de ce processus.
[16:26] contextuelle, nous savons que nous
[16:26] contextuelle, nous savons que nous pouvons gagner en précision.
[16:29] améliorer la précision de ce processus.
[16:29] améliorer la précision de ce processus. Nous l'apprenons tous en pratique chaque jour. ET
[16:29] pouvons gagner en précision.
[16:29] pouvons gagner en précision. Nous l'apprenons tous sur le terrain au
[16:31] Nous l'apprenons tous sur le terrain au
[16:31] Nous l'apprenons tous sur le terrain au quotidien. Si l'on pense à un modèle de
[16:31] Nous l'apprenons tous en pratique chaque jour. ET
[16:31] Nous l'apprenons tous en pratique chaque jour. ET si l'on considère le modèle
[16:33] quotidien. Si l'on pense à un modèle de
[16:33] quotidien. Si l'on pense à un modèle de codage
[16:33] si l'on considère le modèle
[16:33] si l'on considère le modèle programmation
[16:34] programmation
[16:34] programmation ou tâche de programmation, contexte
[16:35] codage
[16:35] codage ou à une tâche de programmation, le
[16:36] ou à une tâche de programmation, le
[16:36] ou à une tâche de programmation, le contexte entre en jeu en permanence
[16:36] ou tâche de programmation, contexte
[16:36] ou tâche de programmation, contexte entre constamment en jeu lorsque nous
[16:38] contexte entre en jeu en permanence
[16:38] contexte entre en jeu en permanence lorsque nous chargeons du code, que nous
[16:38] entre constamment en jeu lorsque nous
[16:38] entre constamment en jeu lorsque nous Téléchargez le code, enregistrez-le,
[16:40] lorsque nous chargeons du code, que nous
[16:40] lorsque nous chargeons du code, que nous l'enregistrons et que nous le vérifions
[16:40] Téléchargez le code, enregistrez-le,
[16:40] Téléchargez le code, enregistrez-le, Nous vérifions, nous revérifions. Tout cela
[16:41] l'enregistrons et que nous le vérifions
[16:41] l'enregistrons et que nous le vérifions .
[16:42] .
[16:42] . Tout cela se produit régulièrement.
[16:42] Nous vérifions, nous revérifions. Tout cela
[16:42] Nous vérifions, nous revérifions. Tout cela Cela se produit régulièrement.
[16:45] Tout cela se produit régulièrement.
[16:45] Tout cela se produit régulièrement. Une chose à garder à l'esprit est que
[16:46] Cela se produit régulièrement.
[16:46] Cela se produit régulièrement. Il est bon de se rappeler que lorsqu'on travaille avec
[16:47] Une chose à garder à l'esprit est que
[16:47] Une chose à garder à l'esprit est que lorsque nous travaillons avec n'importe
[16:48] Il est bon de se rappeler que lorsqu'on travaille avec
[16:48] Il est bon de se rappeler que lorsqu'on travaille avec tout type d'agent, au fil du temps votre empreinte
[16:50] lorsque nous travaillons avec n'importe
[16:50] lorsque nous travaillons avec n'importe quel type d'agent, votre trace, votre
[16:50] tout type d'agent, au fil du temps votre empreinte
[16:50] tout type d'agent, au fil du temps votre empreinte , votre trajectoire, votre conversation
[16:52] quel type d'agent, votre trace, votre
[16:52] quel type d'agent, votre trace, votre trajectoire et votre conversation vont
[16:52] , votre trajectoire, votre conversation
[16:52] , votre trajectoire, votre conversation va s'allonger de plus en plus, donc
[16:54] trajectoire et votre conversation vont
[16:54] trajectoire et votre conversation vont s'allonger avec le temps, car vous
[16:55] va s'allonger de plus en plus, donc
[16:55] va s'allonger de plus en plus, donc que vous les construirez sur la base de tout
[16:56] s'allonger avec le temps, car vous
[16:56] s'allonger avec le temps, car vous construirez sur tous les éléments passés
[16:57] que vous les construirez sur la base de tout
[16:57] que vous les construirez sur la base de tout parties précédentes.
[16:58] construirez sur tous les éléments passés
[16:58] construirez sur tous les éléments passés .
[17:00] .
[17:00] . Votre contexte finira donc par s'étoffer
[17:00] parties précédentes.
[17:00] parties précédentes. Votre contexte finira donc par s'étoffer.
[17:02] Votre contexte finira donc par s'étoffer.
[17:02] Votre contexte finira donc par s'étoffer
[17:02] Votre contexte finira donc par s'étoffer. .
[17:02] Votre contexte finira donc par s'étoffer .
[17:04] .
[17:04] . Bien qu'on nous ait promis des modèles
[17:04] .
[17:04] . Et bien qu'on nous ait promis des modèles avec contexte
[17:05] Bien qu'on nous ait promis des modèles
[17:05] Bien qu'on nous ait promis des modèles avec un million de jetons de contexte,
[17:06] Et bien qu'on nous ait promis des modèles avec contexte
[17:06] Et bien qu'on nous ait promis des modèles avec contexte Pour 1 million, nous savons tous de
[17:07] avec un million de jetons de contexte,
[17:07] avec un million de jetons de contexte, nous savons tous, par l'expérience
[17:08] Pour 1 million, nous savons tous de
[17:08] Pour 1 million, nous savons tous de expérience pratique et recherche
[17:09] nous savons tous, par l'expérience
[17:09] nous savons tous, par l'expérience pratique et la recherche, que ce
[17:10] expérience pratique et recherche
[17:11] pratique et la recherche, que ce
[17:11] pratique et la recherche, que ce contexte ne tient pas la route.
[17:13] contexte ne tient pas la route.
[17:13] contexte ne tient pas la route. Nous avons la dégradation du contexte,
[17:15] Nous avons la dégradation du contexte,
[17:15] Nous avons la dégradation du contexte, nous avons des aiguilles dans la botte
[17:17] nous avons des aiguilles dans la botte
[17:17] nous avons des aiguilles dans la botte de foin qui passent à travers les
[17:18] des aiguilles dans une botte de foin qui se perdent et ne se retrouvent pas
[17:18] des aiguilles dans une botte de foin qui se perdent et ne se retrouvent pas sont situés.
[17:19] de foin qui passent à travers les
[17:19] de foin qui passent à travers les mailles du filet.
[17:20] sont situés.
[17:20] sont situés. Et bien sûr, nous savons qu'il existe des solutions simples
[17:21] mailles du filet.
[17:21] mailles du filet. Et nous savons qu'il existe des
[17:22] Et nous savons qu'il existe des
[17:22] Et nous savons qu'il existe des techniques simples. Certains utilisent
[17:22] Et bien sûr, nous savons qu'il existe des solutions simples
[17:22] Et bien sûr, nous savons qu'il existe des solutions simples méthodes. Some people use methods like this,
[17:24] techniques simples. Certains utilisent
[17:24] techniques simples. Certains utilisent des techniques consistant à tout effacer
[17:25] méthodes. Some people use methods like this,
[17:25] méthodes. Some people use methods like this, comme le nettoyage périodique de tout, de sorte que
[17:26] des techniques consistant à tout effacer
[17:26] des techniques consistant à tout effacer de temps en temps, pour s'assurer de
[17:26] comme le nettoyage périodique de tout, de sorte que
[17:26] comme le nettoyage périodique de tout, de sorte que Assurons-nous de repartir de zéro.
[17:27] de temps en temps, pour s'assurer de
[17:27] de temps en temps, pour s'assurer de repartir sur un contexte neuf, c'est
[17:28] Assurons-nous de repartir de zéro.
[17:28] Assurons-nous de repartir de zéro. Le contexte est très important et utile.
[17:29] repartir sur un contexte neuf, c'est
[17:29] repartir sur un contexte neuf, c'est très important et très utile. Utilisez
[17:30] Le contexte est très important et utile.
[17:30] Le contexte est très important et utile. Utilisez ceci constamment. Tel
[17:31] très important et très utile. Utilisez
[17:31] très important et très utile. Utilisez cela tout le temps. Des entreprises
[17:32] Utilisez ceci constamment. Tel
[17:32] Utilisez ceci constamment. Tel des entreprises comme Anthropic proposent
[17:33] cela tout le temps. Des entreprises
[17:33] cela tout le temps. Des entreprises comme Anthropic proposent différentes
[17:34] des entreprises comme Anthropic proposent
[17:34] des entreprises comme Anthropic proposent plusieurs façons différentes de contrôler la fenêtre
[17:35] comme Anthropic proposent différentes
[17:35] comme Anthropic proposent différentes manières de gérer une fenêtre de
[17:36] manières de gérer une fenêtre de
[17:36] manières de gérer une fenêtre de contexte. Nous allons en aborder
[17:36] plusieurs façons différentes de contrôler la fenêtre
[17:36] plusieurs façons différentes de contrôler la fenêtre contexte. Nous aborderons certains d'entre eux,
[17:38] contexte. Nous allons en aborder
[17:38] contexte. Nous allons en aborder quelques-unes ici car je pense que
[17:39] contexte. Nous aborderons certains d'entre eux,
[17:39] contexte. Nous aborderons certains d'entre eux, parce que je les considère importants.
[17:40] quelques-unes ici car je pense que
[17:40] quelques-unes ici car je pense que certaines sont importantes. La première
[17:42] parce que je les considère importants.
[17:42] parce que je les considère importants. Commençons par l'un d'eux : la compression.
[17:42] certaines sont importantes. La première
[17:42] certaines sont importantes. La première par laquelle nous allons commencer est
[17:43] par laquelle nous allons commencer est
[17:44] par laquelle nous allons commencer est la compaction.
[17:45] la compaction.
[17:45] la compaction. La compaction consiste à prendre une
[17:48] La compaction consiste à prendre une
[17:48] La compaction consiste à prendre une grande quantité d'informations et à
[17:48] La compression, c'est donc quand on prend
[17:48] La compression, c'est donc quand on prend nous avons une grande quantité d'informations.
[17:50] grande quantité d'informations et à
[17:50] grande quantité d'informations et à devoir en réduire le volume. Nous la
[17:51] nous avons une grande quantité d'informations.
[17:51] nous avons une grande quantité d'informations. réduire.
[17:53] devoir en réduire le volume. Nous la
[17:53] devoir en réduire le volume. Nous la compactons, nous la résumons, nous la
[17:53] réduire.
[17:53] réduire. Nous le condensons, le résumons,
[17:55] Nous le condensons, le résumons,
[17:55] Nous le condensons, le résumons, Résumez-le en une sorte de résumé.
[17:56] compactons, nous la résumons, nous la
[17:56] compactons, nous la résumons, nous la condensons en un résumé de ce type. Il
[17:58] Résumez-le en une sorte de résumé.
[17:58] Résumez-le en une sorte de résumé. Il existe de très nombreuses méthodes pour cela. je
[17:59] condensons en un résumé de ce type. Il
[17:59] condensons en un résumé de ce type. Il existe de très nombreuses techniques
[18:00] existe de très nombreuses techniques
[18:00] existe de très nombreuses techniques pour y parvenir. Je sais que certains
[18:00] Il existe de très nombreuses méthodes pour cela. je
[18:00] Il existe de très nombreuses méthodes pour cela. je Je sais que les gens aiment dépenser de l'argent pour ça.
[18:01] pour y parvenir. Je sais que certains
[18:01] pour y parvenir. Je sais que certains aiment y passer des heures. Je ne pense
[18:02] Je sais que les gens aiment dépenser de l'argent pour ça.
[18:02] Je sais que les gens aiment dépenser de l'argent pour ça. heures. Je ne pense pas que nous devrions l'être aussi
[18:03] aiment y passer des heures. Je ne pense
[18:03] aiment y passer des heures. Je ne pense pas que nous devions nous focaliser
[18:04] pas que nous devions nous focaliser
[18:04] pas que nous devions nous focaliser outre mesure là-dessus.
[18:05] heures. Je ne pense pas que nous devrions l'être aussi
[18:05] heures. Je ne pense pas que nous devrions l'être aussi s'inquiéter de cela. Un de mes préférés
[18:05] outre mesure là-dessus.
[18:05] outre mesure là-dessus. L'une de mes nouvelles méthodes
[18:07] s'inquiéter de cela. Un de mes préférés
[18:07] s'inquiéter de cela. Un de mes préférés nouvelles approches – c’est ce qu’on appelle le « compactage des falaises » (
[18:07] L'une de mes nouvelles méthodes
[18:07] L'une de mes nouvelles méthodes préférées est la « cliff compaction » ,
[18:09] nouvelles approches – c’est ce qu’on appelle le « compactage des falaises » (
[18:09] nouvelles approches – c’est ce qu’on appelle le « compactage des falaises » ( compression par type de rupture), lorsque votre
[18:09] préférées est la « cliff compaction » ,
[18:09] préférées est la « cliff compaction » , où, au fur et à mesure que votre
[18:11] compression par type de rupture), lorsque votre
[18:11] compression par type de rupture), lorsque votre Le contexte suit le processus
[18:11] où, au fur et à mesure que votre
[18:11] où, au fur et à mesure que votre contexte défile, il subit une compaction
[18:13] Le contexte suit le processus
[18:13] Le contexte suit le processus compression, à savoir, élagage.
[18:14] contexte défile, il subit une compaction
[18:14] contexte défile, il subit une compaction qui consiste en un élagage.
[18:16] compression, à savoir, élagage.
[18:16] compression, à savoir, élagage. Il ne s'agit pas vraiment d'un résumé, pendant
[18:16] qui consiste en un élagage.
[18:16] qui consiste en un élagage. Elle ne fait pas réellement de résumé,
[18:18] Elle ne fait pas réellement de résumé,
[18:18] Elle ne fait pas réellement de résumé, car un résumé peut finir par entraîner
[18:18] Il ne s'agit pas vraiment d'un résumé, pendant
[18:18] Il ne s'agit pas vraiment d'un résumé, pendant vous risquez de perdre des données importantes.
[18:20] car un résumé peut finir par entraîner
[18:20] car un résumé peut finir par entraîner une perte d'informations. Au lieu de
[18:20] vous risquez de perdre des données importantes.
[18:20] vous risquez de perdre des données importantes. Au lieu de cela, il coupe simplement et
[18:21] une perte d'informations. Au lieu de
[18:21] une perte d'informations. Au lieu de cela, elle se contente de couper et de
[18:22] Au lieu de cela, il coupe simplement et
[18:22] Au lieu de cela, il coupe simplement et raccourcit les fragments individuels. Tu peux
[18:23] cela, elle se contente de couper et de
[18:23] cela, elle se contente de couper et de tronquer certains passages. Vous pouvez
[18:24] raccourcit les fragments individuels. Tu peux
[18:24] raccourcit les fragments individuels. Tu peux Utilisez ceci avec le code de Claude, Codex
[18:24] tronquer certains passages. Vous pouvez
[18:24] tronquer certains passages. Vous pouvez l'utiliser avec votre code Claude, Codex
[18:25] Utilisez ceci avec le code de Claude, Codex
[18:25] Utilisez ceci avec le code de Claude, Codex et tous les logiciels libres
[18:26] l'utiliser avec votre code Claude, Codex
[18:26] l'utiliser avec votre code Claude, Codex , tout ce qui est open source. Vous
[18:26] et tous les logiciels libres
[18:26] et tous les logiciels libres disposition. Vous pouvez essayer. Toi
[18:27] , tout ce qui est open source. Vous
[18:27] , tout ce qui est open source. Vous pouvez l'essayer. Vous obtenez de
[18:28] disposition. Vous pouvez essayer. Toi
[18:28] disposition. Vous pouvez essayer. Toi obtenir de meilleures performances,
[18:29] pouvez l'essayer. Vous obtenez de
[18:29] pouvez l'essayer. Vous obtenez de meilleures performances en utilisant
[18:30] meilleures performances en utilisant
[18:30] meilleures performances en utilisant cela.
[18:30] obtenir de meilleures performances,
[18:30] obtenir de meilleures performances, en utilisant ceci. Nous voyons comment
[18:31] cela.
[18:31] cela. Et nous voyons la recherche trouver de
[18:32] en utilisant ceci. Nous voyons comment
[18:32] en utilisant ceci. Nous voyons comment La recherche révèle de nouvelles façons de
[18:33] Et nous voyons la recherche trouver de
[18:33] Et nous voyons la recherche trouver de nouvelles façons de faire cela. Par
[18:34] La recherche révèle de nouvelles façons de
[18:34] La recherche révèle de nouvelles façons de ce.
[18:35] nouvelles façons de faire cela. Par
[18:35] nouvelles façons de faire cela. Par exemple, pouvons-nous apprendre de
[18:35] ce.
[18:35] ce. Par exemple, pouvons-nous tirer des leçons de
[18:37] exemple, pouvons-nous apprendre de
[18:37] exemple, pouvons-nous apprendre de l'expérience au fil du temps pour mieux
[18:38] Par exemple, pouvons-nous tirer des leçons de
[18:38] Par exemple, pouvons-nous tirer des leçons de Avec le temps, comment mieux compresser grâce à l'expérience
[18:39] l'expérience au fil du temps pour mieux
[18:39] l'expérience au fil du temps pour mieux compresser les informations de cette
[18:40] Avec le temps, comment mieux compresser grâce à l'expérience
[18:40] Avec le temps, comment mieux compresser grâce à l'expérience information? Il y a donc beaucoup de choses à dire.
[18:40] compresser les informations de cette
[18:40] compresser les informations de cette manière ? Il y a donc de nombreux
[18:42] information? Il y a donc beaucoup de choses à dire.
[18:42] information? Il y a donc beaucoup de choses à dire. compromis. Nous devons tenir la fenêtre.
[18:42] manière ? Il y a donc de nombreux
[18:42] manière ? Il y a donc de nombreux compromis ici. Nous devons garder cette
[18:44] compromis ici. Nous devons garder cette
[18:44] compromis ici. Nous devons garder cette fenêtre de contexte propre. Il existe de
[18:44] compromis. Nous devons tenir la fenêtre.
[18:44] compromis. Nous devons tenir la fenêtre. Contexte propre. Il existe de nombreuses variétés différentes
[18:46] fenêtre de contexte propre. Il existe de
[18:46] fenêtre de contexte propre. Il existe de nombreuses approches différentes pour y
[18:47] Contexte propre. Il existe de nombreuses variétés différentes
[18:47] Contexte propre. Il existe de nombreuses variétés différentes des approches à ce sujet. Je veux juste
[18:47] nombreuses approches différentes pour y
[18:47] nombreuses approches différentes pour y parvenir. Je voulais juste vous mettre
[18:49] des approches à ce sujet. Je veux juste
[18:49] des approches à ce sujet. Je veux juste pour vous mettre en garde contre cela. Maintenant que vous
[18:49] parvenir. Je voulais juste vous mettre
[18:49] parvenir. Je voulais juste vous mettre en garde à ce sujet. Maintenant, lorsque
[18:51] pour vous mettre en garde contre cela. Maintenant que vous
[18:51] pour vous mettre en garde contre cela. Maintenant que vous En travaillant avec des agents, je crois que l'un des
[18:51] en garde à ce sujet. Maintenant, lorsque
[18:51] en garde à ce sujet. Maintenant, lorsque vous travaillez avec des agents, je
[18:53] vous travaillez avec des agents, je
[18:53] vous travaillez avec des agents, je pense que l'une des choses que nous
[18:53] En travaillant avec des agents, je crois que l'un des
[18:53] En travaillant avec des agents, je crois que l'un des des choses que nous voulons tous faire — et c'est
[18:55] pense que l'une des choses que nous
[18:55] pense que l'une des choses que nous voulons tous faire, et c'est l'histoire
[18:55] des choses que nous voulons tous faire — et c'est
[18:55] des choses que nous voulons tous faire — et c'est L'histoire de Summer vise à garantir que
[18:56] voulons tous faire, et c'est l'histoire
[18:56] voulons tous faire, et c'est l'histoire de Summer, c'est de s'assurer de définir
[18:57] L'histoire de Summer vise à garantir que
[18:57] L'histoire de Summer vise à garantir que vous avez établi les bonnes règles pour
[18:58] de Summer, c'est de s'assurer de définir
[18:58] de Summer, c'est de s'assurer de définir de bonnes règles pour l'agent.
[18:59] vous avez établi les bonnes règles pour
[18:59] vous avez établi les bonnes règles pour agent.
[19:01] agent.
[19:01] agent. Alors, Summer a établi une règle pour
[19:01] de bonnes règles pour l'agent.
[19:01] de bonnes règles pour l'agent. Summer a donc défini la règle avec
[19:03] Summer a donc défini la règle avec
[19:03] Summer a donc défini la règle avec laquelle elle travaillait, Open Claw, «
[19:03] Alors, Summer a établi une règle pour
[19:03] Alors, Summer a établi une règle pour l'agent avec qui elle travaillait : « Hé, avant que tu
[19:05] laquelle elle travaillait, Open Claw, «
[19:05] laquelle elle travaillait, Open Claw, « hé, avant de faire quoi que ce soit,
[19:05] l'agent avec qui elle travaillait : « Hé, avant que tu
[19:05] l'agent avec qui elle travaillait : « Hé, avant que tu « Si vous voulez faire quelque chose, confirmez-le avec moi. »
[19:06] hé, avant de faire quoi que ce soit,
[19:06] hé, avant de faire quoi que ce soit, confirme-le-moi ».
[19:08] « Si vous voulez faire quelque chose, confirmez-le avec moi. »
[19:08] « Si vous voulez faire quelque chose, confirmez-le avec moi. » Faites-moi signe. Je veux juste
[19:08] confirme-le-moi ».
[19:08] confirme-le-moi ». Fais-le-moi simplement savoir. Je veux
[19:10] Fais-le-moi simplement savoir. Je veux
[19:10] Fais-le-moi simplement savoir. Je veux juste, vous savez, vérifier ce que vous
[19:10] Faites-moi signe. Je veux juste
[19:10] Faites-moi signe. Je veux juste Tu sais, vérifie ce que tu fais. Agent
[19:11] juste, vous savez, vérifier ce que vous
[19:11] juste, vous savez, vérifier ce que vous faites.
[19:13] faites.
[19:13] faites. L'agent a répondu : « oui, bien sûr, je
[19:13] Tu sais, vérifie ce que tu fais. Agent
[19:13] Tu sais, vérifie ce que tu fais. Agent a répondu : « Oui, bien sûr, je ferai tout. »
[19:14] L'agent a répondu : « oui, bien sûr, je
[19:14] L'agent a répondu : « oui, bien sûr, je confirmerai tout avec vous ».
[19:14] a répondu : « Oui, bien sûr, je ferai tout. »
[19:15] a répondu : « Oui, bien sûr, je ferai tout. » pour confirmer avec vous. Bien sûr, elle aussi.
[19:16] confirmerai tout avec vous ».
[19:16] confirmerai tout avec vous ». Bien sûr, et elle continue de l'utiliser
[19:17] pour confirmer avec vous. Bien sûr, elle aussi.
[19:17] pour confirmer avec vous. Bien sûr, elle aussi. continue de l'utiliser. Et à travers
[19:19] Bien sûr, et elle continue de l'utiliser
[19:19] Bien sûr, et elle continue de l'utiliser . Et un peu plus tard, devinez quoi ?
[19:19] continue de l'utiliser. Et à travers
[19:19] continue de l'utiliser. Et à travers pendant un certain temps, devinez quoi ? L'agent commence
[19:21] . Et un peu plus tard, devinez quoi ?
[19:21] . Et un peu plus tard, devinez quoi ? L'agent commence à supprimer tous ses
[19:22] pendant un certain temps, devinez quoi ? L'agent commence
[19:22] pendant un certain temps, devinez quoi ? L'agent commence Supprimer tous ses courriels. Et elle
[19:23] L'agent commence à supprimer tous ses
[19:23] L'agent commence à supprimer tous ses e-mails.
[19:24] e-mails.
[19:24] e-mails. Et elle se demande : « pourquoi cela ? »
[19:24] Supprimer tous ses courriels. Et elle
[19:24] Supprimer tous ses courriels. Et elle comme ceci : « Pourquoi cela se produit-il ? » "JE
[19:26] Et elle se demande : « pourquoi cela ? »
[19:26] Et elle se demande : « pourquoi cela ? » « J'ai défini une règle vous disant
[19:26] comme ceci : « Pourquoi cela se produit-il ? » "JE
[19:26] comme ceci : « Pourquoi cela se produit-il ? » "JE a établi une règle qui interdisait clairement
[19:27] « J'ai défini une règle vous disant
[19:27] « J'ai défini une règle vous disant explicitement de ne pas le faire.
[19:28] a établi une règle qui interdisait clairement
[19:28] a établi une règle qui interdisait clairement pour le faire.
[19:29] explicitement de ne pas le faire.
[19:29] explicitement de ne pas le faire. » Eh bien, après un peu de travail
[19:30] pour le faire.
[19:30] pour le faire. Eh bien, après une petite enquête
[19:32] » Eh bien, après un peu de travail
[19:32] » Eh bien, après un peu de travail d'investigation, il s'avère que la
[19:33] Eh bien, après une petite enquête
[19:33] Eh bien, après une petite enquête il s'est avéré que la compression qu'elle
[19:34] d'investigation, il s'avère que la
[19:34] d'investigation, il s'avère que la compaction qu'elle a utilisée a résumé
[19:35] il s'est avéré que la compression qu'elle
[19:35] il s'est avéré que la compression qu'elle informations utilisées et résumées
[19:37] compaction qu'elle a utilisée a résumé
[19:37] compaction qu'elle a utilisée a résumé les choses.
[19:37] informations utilisées et résumées
[19:37] informations utilisées et résumées .
[19:38] les choses.
[19:38] les choses. Et dans ce résumé, certaines règles ont
[19:39] .
[19:39] . Et certaines choses se sont perdues dans ce résumé.
[19:41] Et dans ce résumé, certaines règles ont
[19:41] Et dans ce résumé, certaines règles ont été supprimées, comme « demander
[19:41] Et certaines choses se sont perdues dans ce résumé.
[19:41] Et certaines choses se sont perdues dans ce résumé. des règles comme « demander confirmation »
[19:43] été supprimées, comme « demander
[19:43] été supprimées, comme « demander confirmation avant d'agir ».
[19:43] des règles comme « demander confirmation »
[19:43] des règles comme « demander confirmation » avant l'action.
[19:45] avant l'action.
[19:45] avant l'action. Alors il a fini par commencer à faire des choses sans
[19:45] confirmation avant d'agir ».
[19:45] confirmation avant d'agir ». Et il a donc fini par faire des choses
[19:47] Et il a donc fini par faire des choses
[19:47] Et il a donc fini par faire des choses sans elle. C'est donc l'inconvénient de
[19:47] Alors il a fini par commencer à faire des choses sans
[19:47] Alors il a fini par commencer à faire des choses sans ce. C'est le point faible de ce type
[19:49] sans elle. C'est donc l'inconvénient de
[19:49] sans elle. C'est donc l'inconvénient de ce genre de compaction. Vous pouvez
[19:50] ce. C'est le point faible de ce type
[19:50] ce. C'est le point faible de ce type compression. Vous risquez de perdre ceci
[19:51] ce genre de compaction. Vous pouvez
[19:51] ce genre de compaction. Vous pouvez perdre ces informations si vous ne
[19:52] compression. Vous risquez de perdre ceci
[19:52] compression. Vous risquez de perdre ceci des informations si vous n'êtes pas prudent.
[19:52] perdre ces informations si vous ne
[19:52] perdre ces informations si vous ne faites pas attention.
[19:55] faites pas attention.
[19:55] faites pas attention. Maintenant, un autre aspect du travail
[19:57] Maintenant, un autre aspect du travail
[19:57] Maintenant, un autre aspect du travail avec les agents est la façon dont ils
[19:58] L'autre aspect du travail avec des agents est…
[19:58] L'autre aspect du travail avec des agents est… comment ils résolvent les problèmes.
[20:00] avec les agents est la façon dont ils
[20:00] avec les agents est la façon dont ils résolvent les tâches.
[20:02] comment ils résolvent les problèmes.
[20:02] comment ils résolvent les problèmes. Prenons une tâche comme l'ajout
[20:02] résolvent les tâches.
[20:02] résolvent les tâches. Prenons une tâche comme celle de vouloir
[20:04] Prenons une tâche comme celle de vouloir
[20:04] Prenons une tâche comme celle de vouloir ajouter un casque à ma liste de souhaits
[20:04] Prenons une tâche comme l'ajout
[20:04] Prenons une tâche comme l'ajout Ajoutez des écouteurs à votre liste de souhaits.
[20:05] ajouter un casque à ma liste de souhaits
[20:05] ajouter un casque à ma liste de souhaits .
[20:06] Ajoutez des écouteurs à votre liste de souhaits.
[20:06] Ajoutez des écouteurs à votre liste de souhaits. L'agent doit accomplir un certain nombre de tâches différentes.
[20:07] .
[20:07] . L'agent doit effectuer un certain nombre
[20:08] L'agent doit effectuer un certain nombre
[20:08] L'agent doit effectuer un certain nombre d'étapes différentes pour y parvenir.
[20:08] L'agent doit accomplir un certain nombre de tâches différentes.
[20:08] L'agent doit accomplir un certain nombre de tâches différentes. étapes à suivre. Super, agents.
[20:10] d'étapes différentes pour y parvenir.
[20:10] d'étapes différentes pour y parvenir. Super, les agents peuvent s'en charger
[20:11] étapes à suivre. Super, agents.
[20:11] étapes à suivre. Super, agents. Je peux gérer ça. Mais que va-t-il se passer ?
[20:11] Super, les agents peuvent s'en charger
[20:11] Super, les agents peuvent s'en charger rapidement.
[20:12] rapidement.
[20:12] rapidement. Mais que se passe-t-il si j'ai une autre
[20:13] Je peux gérer ça. Mais que va-t-il se passer ?
[20:13] Je peux gérer ça. Mais que va-t-il se passer ? si j'ai une autre tâche similaire
[20:15] Mais que se passe-t-il si j'ai une autre
[20:15] Mais que se passe-t-il si j'ai une autre tâche similaire ?
[20:16] si j'ai une autre tâche similaire
[20:16] si j'ai une autre tâche similaire ?
[20:21] Souhaitez-vous que l'agent reparte de zéro et
[20:21] Souhaitez-vous que l'agent reparte de zéro et J'ai tout refait, est-ce que ça pourrait être utile ?
[20:21] Voulez-vous que l'agent reparte de zéro
[20:21] Voulez-vous que l'agent reparte de zéro et refasse tout, ou serait-il utile que
[20:23] J'ai tout refait, est-ce que ça pourrait être utile ?
[20:23] J'ai tout refait, est-ce que ça pourrait être utile ? si un agent pouvait apprendre d'un autre agent
[20:24] et refasse tout, ou serait-il utile que
[20:24] et refasse tout, ou serait-il utile que l'agent apprenne de l'autre agent ?
[20:26] si un agent pouvait apprendre d'un autre agent
[20:26] si un agent pouvait apprendre d'un autre agent ?
[20:27] ?
[20:27] ? Vous ne voulez pas tout, tout le temps.
[20:27] l'agent apprenne de l'autre agent ?
[20:27] l'agent apprenne de l'autre agent ? Pourquoi devrais-je tout refaire à
[20:28] Pourquoi devrais-je tout refaire à
[20:28] Pourquoi devrais-je tout refaire à chaque fois, personne ne veut ça.
[20:29] Vous ne voulez pas tout, tout le temps.
[20:29] Vous ne voulez pas tout, tout le temps. remodeler.
[20:31] chaque fois, personne ne veut ça.
[20:31] chaque fois, personne ne veut ça. Cela soulève donc le concept
[20:31] remodeler.
[20:31] remodeler. Ceci nous amène au concept d'apprentissage,
[20:32] Cela soulève donc le concept
[20:32] Cela soulève donc le concept d'apprentissage, de mémoire, et il y a
[20:34] Ceci nous amène au concept d'apprentissage,
[20:34] Ceci nous amène au concept d'apprentissage, la mémoire, et il reste beaucoup de questions en suspens ici.
[20:34] d'apprentissage, de mémoire, et il y a
[20:34] d'apprentissage, de mémoire, et il y a beaucoup de questions ouvertes ici. Par
[20:36] la mémoire, et il reste beaucoup de questions en suspens ici.
[20:36] la mémoire, et il reste beaucoup de questions en suspens ici. .
[20:37] beaucoup de questions ouvertes ici. Par
[20:37] beaucoup de questions ouvertes ici. Par exemple, comment stocker ces différentes
[20:37] .
[20:37] . Comment ranger ces différentes pièces que vous
[20:39] exemple, comment stocker ces différentes
[20:39] exemple, comment stocker ces différentes étapes que vous avez effectuées ?
[20:40] Comment ranger ces différentes pièces que vous
[20:40] Comment ranger ces différentes pièces que vous L'as-tu fait ?
[20:41] L'as-tu fait ?
[20:41] L'as-tu fait ? Faut-il enregistrer les instructions textuelles&nbsp;?
[20:41] étapes que vous avez effectuées ?
[20:41] étapes que vous avez effectuées ? Enregistrez-vous les instructions
[20:42] Enregistrez-vous les instructions
[20:42] Enregistrez-vous les instructions textuelles, le code exécutable, ou les
[20:43] Faut-il enregistrer les instructions textuelles&nbsp;?
[20:43] Faut-il enregistrer les instructions textuelles&nbsp;? code exécutable, ou les deux ?
[20:44] textuelles, le code exécutable, ou les
[20:44] textuelles, le code exécutable, ou les deux ?
[20:46] deux ?
[20:46] deux ? Comment extraire de toute cette
[20:46] code exécutable, ou les deux ?
[20:46] code exécutable, ou les deux ? Que retenir de toute cette expérience, comment
[20:47] Comment extraire de toute cette
[20:47] Comment extraire de toute cette expérience la manière exacte d'apprendre
[20:48] Que retenir de toute cette expérience, comment
[20:48] Que retenir de toute cette expérience, comment étudier ?
[20:49] expérience la manière exacte d'apprendre
[20:49] expérience la manière exacte d'apprendre ?
[20:50] étudier ?
[20:50] étudier ? Et à quel stade ce processus doit-il être vérifié&nbsp;?
[20:50] ?
[20:50] ? Et à quel moment vérifiez-vous ce
[20:52] Et à quel moment vérifiez-vous ce
[20:52] Et à quel moment vérifiez-vous ce processus ? Il y a donc beaucoup à
[20:52] Et à quel stade ce processus doit-il être vérifié&nbsp;?
[20:52] Et à quel stade ce processus doit-il être vérifié&nbsp;? Il y a donc beaucoup à apprendre ici.
[20:53] processus ? Il y a donc beaucoup à
[20:53] processus ? Il y a donc beaucoup à apprendre sur la façon dont les agents
[20:54] Il y a donc beaucoup à apprendre ici.
[20:54] Il y a donc beaucoup à apprendre ici. comment les agents peuvent tirer des leçons de l'expérience
[20:55] apprendre sur la façon dont les agents
[20:55] apprendre sur la façon dont les agents peuvent apprendre par l'expérience.
[20:56] comment les agents peuvent tirer des leçons de l'expérience
[20:56] comment les agents peuvent tirer des leçons de l'expérience .
[20:57] .
[20:57] . Nous en examinerons deux&nbsp;: contextuelle
[20:57] peuvent apprendre par l'expérience.
[20:58] peuvent apprendre par l'expérience. Nous allons en couvrir deux ici : la
[20:59] Nous en examinerons deux&nbsp;: contextuelle
[20:59] Nous en examinerons deux&nbsp;: contextuelle fenêtre, comment pouvons-nous l'utiliser
[20:59] Nous allons en couvrir deux ici : la
[20:59] Nous allons en couvrir deux ici : la fenêtre de contexte, comment l'utiliser
[21:01] fenêtre de contexte, comment l'utiliser
[21:01] fenêtre de contexte, comment l'utiliser pour enregistrer et mettre à jour
[21:02] fenêtre, comment pouvons-nous l'utiliser
[21:02] fenêtre, comment pouvons-nous l'utiliser pour enregistrer et mettre à jour l'agent, et
[21:03] pour enregistrer et mettre à jour
[21:03] pour enregistrer et mettre à jour l'agent, puis nous passerons du temps
[21:04] pour enregistrer et mettre à jour l'agent, et
[21:04] pour enregistrer et mettre à jour l'agent, et Nous consacrerons également du temps aux artefacts externes.
[21:05] l'agent, puis nous passerons du temps
[21:05] l'agent, puis nous passerons du temps sur les artefacts externes.
[21:06] Nous consacrerons également du temps aux artefacts externes.
[21:06] Nous consacrerons également du temps aux artefacts externes. . Je pense que le troisième endroit pour stocker
[21:07] sur les artefacts externes.
[21:07] sur les artefacts externes. Je pense qu'un troisième endroit pour
[21:08] Je pense qu'un troisième endroit pour
[21:08] . Je pense que le troisième endroit pour stocker
[21:08] Je pense qu'un troisième endroit pour enregistrer et mettre à jour
[21:08] . Je pense que le troisième endroit pour stocker et moderniser l'expérience des agents, c'est la balance
[21:09] enregistrer et mettre à jour
[21:09] enregistrer et mettre à jour l'expérience de l'agent est le poids des
[21:10] et moderniser l'expérience des agents, c'est la balance
[21:10] et moderniser l'expérience des agents, c'est la balance modèles. Cela dépasse un peu le cadre de ceci.
[21:10] l'expérience de l'agent est le poids des
[21:10] l'expérience de l'agent est le poids des modèles. C'est un peu en dehors de notre
[21:12] modèles. C'est un peu en dehors de notre
[21:12] modèles. C'est un peu en dehors de notre sujet. C'est un peu plus lent. C'est un
[21:12] modèles. Cela dépasse un peu le cadre de ceci.
[21:12] modèles. Cela dépasse un peu le cadre de ceci. . C'est un peu plus lent. C'est un peu plus compliqué.
[21:14] sujet. C'est un peu plus lent. C'est un
[21:14] sujet. C'est un peu plus lent. C'est un peu plus complexe à faire, mais je
[21:15] . C'est un peu plus lent. C'est un peu plus compliqué.
[21:15] . C'est un peu plus lent. C'est un peu plus compliqué. Je le fais, mais je voulais juste te montrer.
[21:15] peu plus complexe à faire, mais je
[21:15] peu plus complexe à faire, mais je voulais simplement vous présenter les
[21:17] Je le fais, mais je voulais juste te montrer.
[21:17] Je le fais, mais je voulais juste te montrer. options.
[21:17] voulais simplement vous présenter les
[21:17] voulais simplement vous présenter les options.
[21:19] options.
[21:19] options. Si l'on pense à la fenêtre de contexte,
[21:21] Si l'on pense à la fenêtre de contexte,
[21:21] Si l'on pense à la fenêtre de contexte, une chose que nous pourrions faire,
[21:23] Si l'on considère une fenêtre de contexte,
[21:23] Si l'on considère une fenêtre de contexte, Nous avons donc déjà parlé de la manière dont nous procédons.
[21:24] une chose que nous pourrions faire,
[21:24] une chose que nous pourrions faire, comme nous l'avons évoqué
[21:26] Nous avons donc déjà parlé de la manière dont nous procédons.
[21:26] Nous avons donc déjà parlé de la manière dont nous procédons. c'est traditionnel quand le système juste
[21:26] comme nous l'avons évoqué
[21:26] comme nous l'avons évoqué traditionnellement, c'est que le système
[21:28] c'est traditionnel quand le système juste
[21:28] c'est traditionnel quand le système juste Il en fait un résumé, mais les modèles sont intelligents.
[21:28] traditionnellement, c'est que le système
[21:28] traditionnellement, c'est que le système fasse un résumé, mais les modèles sont
[21:31] fasse un résumé, mais les modèles sont
[21:31] fasse un résumé, mais les modèles sont intelligents. Pourquoi,
[21:34] intelligents. Pourquoi,
[21:34] intelligents. Pourquoi, pourquoi le modèle ne pourrait-il pas
[21:34] Pourquoi pas...
[21:34] Pourquoi pas... Pourquoi le modèle ne peut-il pas se conduire tout seul ?
[21:36] pourquoi le modèle ne pourrait-il pas
[21:36] pourquoi le modèle ne pourrait-il pas gérer lui-même le contexte ?
[21:36] Pourquoi le modèle ne peut-il pas se conduire tout seul ?
[21:36] Pourquoi le modèle ne peut-il pas se conduire tout seul ? contexte?
[21:39] gérer lui-même le contexte ?
[21:39] gérer lui-même le contexte ? Nous le voyons maintenant avec les
[21:41] Nous le voyons maintenant avec les
[21:41] Nous le voyons maintenant avec les modèles de langage à contexte étendu et
[21:42] Nous le constatons aujourd'hui dans le langage contextuel
[21:42] Nous le constatons aujourd'hui dans le langage contextuel modèles, et il existe d'autres approches où nous
[21:43] modèles de langage à contexte étendu et
[21:43] modèles de langage à contexte étendu et d'autres approches où l'on laisse
[21:44] modèles, et il existe d'autres approches où nous
[21:44] modèles, et il existe d'autres approches où nous autoriser directement l'agent
[21:45] d'autres approches où l'on laisse
[21:45] d'autres approches où l'on laisse l'agent modifier directement le contexte
[21:46] autoriser directement l'agent
[21:46] autoriser directement l'agent changer le contexte.
[21:47] l'agent modifier directement le contexte
[21:47] l'agent modifier directement le contexte .
[21:51] Je ne sais pas quel est le taux de
[21:51] Je ne sais pas quel est le taux de succès. C'est plutôt un domaine de
[21:52] Je ne sais pas si cela a du succès. C'est plus
[21:52] Je ne sais pas si cela a du succès. C'est plus C'est un sujet de recherche, mais ça vaut la peine de le suivre.
[21:53] succès. C'est plutôt un domaine de
[21:53] succès. C'est plutôt un domaine de recherche, mais gardez un œil dessus à
[21:54] C'est un sujet de recherche, mais ça vaut la peine de le suivre.
[21:54] C'est un sujet de recherche, mais ça vaut la peine de le suivre. et ce, à mesure que les modèles s'améliorent.
[21:54] recherche, mais gardez un œil dessus à
[21:54] recherche, mais gardez un œil dessus à mesure que les modèles s'améliorent. Ils
[21:56] mesure que les modèles s'améliorent. Ils
[21:56] mesure que les modèles s'améliorent. Ils pourraient finir par le gérer eux-mêmes
[21:56] et ce, à mesure que les modèles s'améliorent.
[21:56] et ce, à mesure que les modèles s'améliorent. Ils semblent gérer le problème eux-mêmes.
[21:58] pourraient finir par le gérer eux-mêmes
[21:58] pourraient finir par le gérer eux-mêmes .
[21:59] .
[21:59] . Pour la plupart d'entre nous aujourd'hui
[22:00] Ils semblent gérer le problème eux-mêmes.
[22:00] Ils semblent gérer le problème eux-mêmes. C'est ainsi que nous travaillons tous aujourd'hui.
[22:01] Pour la plupart d'entre nous aujourd'hui
[22:01] Pour la plupart d'entre nous aujourd'hui , la façon dont nous travaillons
[22:02] C'est ainsi que nous travaillons tous aujourd'hui.
[22:02] C'est ainsi que nous travaillons tous aujourd'hui. nous utilisons beaucoup de ressources externes
[22:03] , la façon dont nous travaillons
[22:03] , la façon dont nous travaillons consiste à utiliser de nombreux endroits
[22:04] nous utilisons beaucoup de ressources externes
[22:04] nous utilisons beaucoup de ressources externes les lieux où nous stockons ces informations,
[22:05] consiste à utiliser de nombreux endroits
[22:05] consiste à utiliser de nombreux endroits externes pour stocker ces informations,
[22:07] les lieux où nous stockons ces informations,
[22:07] les lieux où nous stockons ces informations, mémoire.
[22:07] externes pour stocker ces informations,
[22:07] externes pour stocker ces informations, cette mémoire. Cela peut être le prompt
[22:08] mémoire.
[22:08] mémoire. Il peut s'agir d'un message système.
[22:09] cette mémoire. Cela peut être le prompt
[22:09] cette mémoire. Cela peut être le prompt système.
[22:11] système.
[22:11] système. Nous parlerons des agents et des
[22:11] Il peut s'agir d'un message système.
[22:11] Il peut s'agir d'un message système. Nous parlerons d'agents, de compétences,
[22:12] Nous parlerons des agents et des
[22:12] Nous parlerons des agents et des compétences, des points de contrôle, des
[22:13] Nous parlerons d'agents, de compétences,
[22:13] Nous parlerons d'agents, de compétences, points de contrôle, mémoires de stockage — tout cela
[22:14] compétences, des points de contrôle, des
[22:14] compétences, des points de contrôle, des banques de mémoire ; ce sont tous des
[22:16] points de contrôle, mémoires de stockage — tout cela
[22:16] points de contrôle, mémoires de stockage — tout cela méthodes externes de stockage de l'information
[22:16] banques de mémoire ; ce sont tous des
[22:16] banques de mémoire ; ce sont tous des moyens externes d'enregistrer des
[22:18] moyens externes d'enregistrer des
[22:18] moyens externes d'enregistrer des informations pour les transmettre à
[22:18] méthodes externes de stockage de l'information
[22:18] méthodes externes de stockage de l'information pour le transmettre à l'agent afin qu'il ait
[22:19] informations pour les transmettre à
[22:19] informations pour les transmettre à l'agent afin qu'il soit plus expérimenté
[22:20] pour le transmettre à l'agent afin qu'il ait
[22:20] pour le transmettre à l'agent afin qu'il ait plus d'expérience et nous avons appris de vous.
[22:21] l'agent afin qu'il soit plus expérimenté
[22:21] l'agent afin qu'il soit plus expérimenté et apprenne de nous.
[22:26] Une des méthodes traditionnelles, si
[22:27] Une des méthodes traditionnelles, si vous travaillez avec des agents depuis
[22:27] L'une des méthodes traditionnelles, et si vous
[22:27] L'une des méthodes traditionnelles, et si vous je travaille avec des agents depuis un certain temps, vous
[22:29] vous travaillez avec des agents depuis
[22:29] vous travaillez avec des agents depuis un certain temps, consiste à utiliser un
[22:30] je travaille avec des agents depuis un certain temps, vous
[22:30] je travaille avec des agents depuis un certain temps, vous vous savez qu'il existe un dossier de planification où vous
[22:31] un certain temps, consiste à utiliser un
[22:31] un certain temps, consiste à utiliser un fichier de planification pour définir
[22:32] vous savez qu'il existe un dossier de planification où vous
[22:32] vous savez qu'il existe un dossier de planification où vous En collaboration avec l'agent, vous déterminez les étapes à suivre, et
[22:33] fichier de planification pour définir
[22:33] fichier de planification pour définir les étapes à suivre avec l'agent, puis à
[22:34] En collaboration avec l'agent, vous déterminez les étapes à suivre, et
[22:34] En collaboration avec l'agent, vous déterminez les étapes à suivre, et puis, en les exécutant, l'agent semble
[22:36] les étapes à suivre avec l'agent, puis à
[22:36] les étapes à suivre avec l'agent, puis à les cocher une par une à mesure qu'il
[22:36] puis, en les exécutant, l'agent semble
[22:36] puis, en les exécutant, l'agent semble il les barre un par un.
[22:38] les cocher une par une à mesure qu'il
[22:38] les cocher une par une à mesure qu'il les exécute.
[22:39] il les barre un par un.
[22:39] il les barre un par un. Et nous avons dû le faire plus tôt parce que les agents
[22:39] les exécute.
[22:39] les exécute. Nous devions procéder ainsi par le passé
[22:41] Nous devions procéder ainsi par le passé
[22:41] Nous devions procéder ainsi par le passé , car les agents avaient tendance à
[22:42] Et nous avons dû le faire plus tôt parce que les agents
[22:42] Et nous avons dû le faire plus tôt parce que les agents Eh bien, ils ont tout oublié facilement et se sont perdus.
[22:43] , car les agents avaient tendance à
[22:43] , car les agents avaient tendance à oublier facilement les choses et à
[22:44] Eh bien, ils ont tout oublié facilement et se sont perdus.
[22:44] Eh bien, ils ont tout oublié facilement et se sont perdus. là où ils se trouvent.
[22:45] oublier facilement les choses et à
[22:45] oublier facilement les choses et à perdre le fil. En leur faisant charger
[22:47] là où ils se trouvent.
[22:47] là où ils se trouvent. Merci donc d'avoir téléchargé le plan étape par étape
[22:47] perdre le fil. En leur faisant charger
[22:47] perdre le fil. En leur faisant charger le plan étape par étape, cette forme de
[22:49] Merci donc d'avoir téléchargé le plan étape par étape
[22:49] Merci donc d'avoir téléchargé le plan étape par étape étape par étape, un tel souvenir de la tâche
[22:50] le plan étape par étape, cette forme de
[22:50] le plan étape par étape, cette forme de mémoire de tâche les aidait à mener à
[22:51] étape par étape, un tel souvenir de la tâche
[22:51] étape par étape, un tel souvenir de la tâche les ont aidés à mener à bien leur travail
[22:53] mémoire de tâche les aidait à mener à
[22:53] mémoire de tâche les aidait à mener à bien leurs missions.
[22:53] les ont aidés à mener à bien leur travail
[22:53] les ont aidés à mener à bien leur travail .
[22:58] Nous avons également remarqué que le
[22:58] Nous avons également remarqué que le dépôt de chacun est un peu différent,
[22:58] Nous avons également découvert que le dépôt dans
[22:58] Nous avons également découvert que le dépôt dans Chacun est un peu différent, alors pourquoi pas ?
[23:00] dépôt de chacun est un peu différent,
[23:00] dépôt de chacun est un peu différent, alors pourquoi ne pas inclure des
[23:00] Chacun est un peu différent, alors pourquoi pas ?
[23:00] Chacun est un peu différent, alors pourquoi pas ? ajouter des instructions au niveau du
[23:01] alors pourquoi ne pas inclure des
[23:01] alors pourquoi ne pas inclure des instructions au niveau du dépôt ?
[23:02] ajouter des instructions au niveau du
[23:02] ajouter des instructions au niveau du dépôt?
[23:04] dépôt?
[23:04] dépôt? Et c'est précisément le rôle du fichier agents.md. Plus tôt
[23:05] instructions au niveau du dépôt ?
[23:05] instructions au niveau du dépôt ? C'est précisément le rôle du fichier
[23:06] C'est précisément le rôle du fichier
[23:06] C'est précisément le rôle du fichier agents.md. Il s'agissait auparavant de
[23:07] Et c'est précisément le rôle du fichier agents.md. Plus tôt
[23:07] Et c'est précisément le rôle du fichier agents.md. Plus tôt Il y avait une première version de Claude MD, mais maintenant
[23:08] agents.md. Il s'agissait auparavant de
[23:08] agents.md. Il s'agissait auparavant de Claude.md, mais aujourd'hui, tout le
[23:10] Il y avait une première version de Claude MD, mais maintenant
[23:10] Il y avait une première version de Claude MD, mais maintenant Tout le monde utilise agents.md. Ceci est un fichier,
[23:10] Claude.md, mais aujourd'hui, tout le
[23:10] Claude.md, mais aujourd'hui, tout le monde utilise agents.md.
[23:12] monde utilise agents.md.
[23:12] monde utilise agents.md. C'est un fichier que vous placez dans
[23:12] Tout le monde utilise agents.md. Ceci est un fichier,
[23:12] Tout le monde utilise agents.md. Ceci est un fichier, que vous ajoutez à votre dépôt avec
[23:14] C'est un fichier que vous placez dans
[23:14] C'est un fichier que vous placez dans votre dépôt avec des instructions sur
[23:15] que vous ajoutez à votre dépôt avec
[23:15] que vous ajoutez à votre dépôt avec des instructions à ce sujet, de sorte que
[23:16] des instructions à ce sujet, de sorte que
[23:16] des instructions à ce sujet, de sorte que donner des instructions à tout agent ou mannequin
[23:16] votre dépôt avec des instructions sur
[23:16] votre dépôt avec des instructions sur celui-ci, afin de guider tout agent ou
[23:18] celui-ci, afin de guider tout agent ou
[23:18] celui-ci, afin de guider tout agent ou modèle qui y accède.
[23:19] donner des instructions à tout agent ou mannequin
[23:19] donner des instructions à tout agent ou mannequin qui y arrivent. Vous le méritez tous.
[23:20] modèle qui y accède.
[23:20] modèle qui y accède. Vous devriez tous l'utiliser, c'est un
[23:21] qui y arrivent. Vous le méritez tous.
[23:21] qui y arrivent. Vous le méritez tous. Utilisez ceci, c'est très familier,
[23:22] Vous devriez tous l'utiliser, c'est un
[23:22] Vous devriez tous l'utiliser, c'est un outil très familier, excellent et utile
[23:23] Utilisez ceci, c'est très familier,
[23:23] Utilisez ceci, c'est très familier, Outil très bon et utile. ET
[23:24] outil très familier, excellent et utile
[23:24] outil très familier, excellent et utile .
[23:25] Outil très bon et utile. ET
[23:25] Outil très bon et utile. ET Le troisième point concerne les compétences. Et encore une fois, je ne le fais pas
[23:25] .
[23:25] . La troisième chose, ce sont les
[23:26] La troisième chose, ce sont les
[23:26] La troisième chose, ce sont les compétences. Encore une fois, je ne vais
[23:27] Le troisième point concerne les compétences. Et encore une fois, je ne le fais pas
[23:27] Le troisième point concerne les compétences. Et encore une fois, je ne le fais pas Je vais consacrer beaucoup de temps au développement de mes compétences. je
[23:27] compétences. Encore une fois, je ne vais
[23:27] compétences. Encore une fois, je ne vais pas passer beaucoup de temps sur les
[23:28] pas passer beaucoup de temps sur les
[23:28] pas passer beaucoup de temps sur les compétences. Je suppose que vous
[23:29] Je vais consacrer beaucoup de temps au développement de mes compétences. je
[23:29] Je vais consacrer beaucoup de temps au développement de mes compétences. je Je suppose que vous savez déjà de quoi il s'agit.
[23:29] compétences. Je suppose que vous
[23:29] compétences. Je suppose que vous connaissez les compétences. Les
[23:30] connaissez les compétences. Les
[23:30] connaissez les compétences. Les compétences sont très utiles pour vos
[23:31] Je suppose que vous savez déjà de quoi il s'agit.
[23:31] Je suppose que vous savez déjà de quoi il s'agit. . Les compétences sont très utiles pour vos agents
[23:33] compétences sont très utiles pour vos
[23:33] compétences sont très utiles pour vos agents. Vous pouvez simplement charger
[23:33] . Les compétences sont très utiles pour vos agents
[23:33] . Les compétences sont très utiles pour vos agents . Vous pouvez simplement télécharger
[23:35] agents. Vous pouvez simplement charger
[23:35] agents. Vous pouvez simplement charger les informations lorsque vous en avez
[23:35] . Vous pouvez simplement télécharger
[23:35] . Vous pouvez simplement télécharger l'information quand vous en avez besoin
[23:37] les informations lorsque vous en avez
[23:37] les informations lorsque vous en avez besoin. J'aime beaucoup cela.
[23:37] l'information quand vous en avez besoin
[23:37] l'information quand vous en avez besoin . J'aime ça. C'est une excellente façon
[23:39] besoin. J'aime beaucoup cela.
[23:39] besoin. J'aime beaucoup cela. C'est un excellent moyen de garder une
[23:40] . J'aime ça. C'est une excellente façon
[23:40] . J'aime ça. C'est une excellente façon suivre les tâches, les compétences,
[23:40] C'est un excellent moyen de garder une
[23:40] C'est un excellent moyen de garder une trace des tâches, des compétences, des
[23:41] trace des tâches, des compétences, des
[23:41] trace des tâches, des compétences, des instructions et de tous les éléments
[23:41] suivre les tâches, les compétences,
[23:41] suivre les tâches, les compétences, instructions et tous les composants nécessaires.
[23:43] instructions et de tous les éléments
[23:43] instructions et de tous les éléments nécessaires.
[23:45] instructions et tous les composants nécessaires.
[23:45] instructions et tous les composants nécessaires. Donc, dans le troisième séminaire, nous abordons
[23:45] nécessaires.
[23:45] nécessaires. Le troisième atelier examine d'ailleurs
[23:47] Le troisième atelier examine d'ailleurs
[23:47] Le troisième atelier examine d'ailleurs un exemple concret : nous prenons une
[23:47] Donc, dans le troisième séminaire, nous abordons
[23:47] Donc, dans le troisième séminaire, nous abordons Voici un exemple où nous prenons une tâche et demandons&nbsp;:
[23:48] un exemple concret : nous prenons une
[23:48] un exemple concret : nous prenons une tâche et nous nous demandons ce qui se
[23:49] Voici un exemple où nous prenons une tâche et demandons&nbsp;:
[23:49] Voici un exemple où nous prenons une tâche et demandons&nbsp;: tu sais ce qui arrive si tu n'as pas
[23:50] tâche et nous nous demandons ce qui se
[23:50] tâche et nous nous demandons ce qui se passe si vous n'avez aucune mémoire.
[23:51] tu sais ce qui arrive si tu n'as pas
[23:51] tu sais ce qui arrive si tu n'as pas mémoire? Que se passe-t-il s'il y a de la mémoire ? Quoi
[23:52] passe si vous n'avez aucune mémoire.
[23:52] passe si vous n'avez aucune mémoire. Qu'arrive-t-il si vous avez de la
[23:53] Qu'arrive-t-il si vous avez de la
[23:53] Qu'arrive-t-il si vous avez de la mémoire ? Qu'arrive-t-il si votre
[23:53] mémoire? Que se passe-t-il s'il y a de la mémoire ? Quoi
[23:53] mémoire? Que se passe-t-il s'il y a de la mémoire ? Quoi Et si votre mémoire était obsolète ? Et nous
[23:54] mémoire ? Qu'arrive-t-il si votre
[23:54] mémoire ? Qu'arrive-t-il si votre mémoire est obsolète ?
[23:56] mémoire est obsolète ?
[23:56] mémoire est obsolète ? Nous passons donc en revue ces
[23:56] Et si votre mémoire était obsolète ? Et nous
[23:56] Et si votre mémoire était obsolète ? Et nous Analysons ces différents scénarios. Bien sûr, nous
[23:57] Nous passons donc en revue ces
[23:57] Nous passons donc en revue ces différents scénarios. Et bien sûr, nous
[23:59] Analysons ces différents scénarios. Bien sûr, nous
[23:59] Analysons ces différents scénarios. Bien sûr, nous nous concluons que l'utilisation
[23:59] différents scénarios. Et bien sûr, nous
[23:59] différents scénarios. Et bien sûr, nous finissons par constater que
[24:00] finissons par constater que
[24:00] finissons par constater que l'utilisation de la mémoire est une
[24:01] nous concluons que l'utilisation
[24:01] nous concluons que l'utilisation La mémoire est merveilleuse. S'il n'y a pas de mémoire,
[24:01] l'utilisation de la mémoire est une
[24:01] l'utilisation de la mémoire est une excellente chose. Si vous n'avez pas de
[24:03] La mémoire est merveilleuse. S'il n'y a pas de mémoire,
[24:03] La mémoire est merveilleuse. S'il n'y a pas de mémoire, Il faut plus de temps pour comprendre
[24:03] excellente chose. Si vous n'avez pas de
[24:03] excellente chose. Si vous n'avez pas de mémoire, il faut plus de temps pour
[24:04] mémoire, il faut plus de temps pour
[24:04] mémoire, il faut plus de temps pour comprendre les choses. Une mémoire
[24:05] Il faut plus de temps pour comprendre
[24:05] Il faut plus de temps pour comprendre des choses. Et une mémoire obsolète peut également
[24:06] comprendre les choses. Une mémoire
[24:06] comprendre les choses. Une mémoire périmée peut également vous induire en
[24:07] des choses. Et une mémoire obsolète peut également
[24:07] des choses. Et une mémoire obsolète peut également vous embrouiller. Encore,
[24:08] périmée peut également vous induire en
[24:08] périmée peut également vous induire en erreur.
[24:09] erreur.
[24:09] erreur. Encore une fois, la mémoire est vraiment
[24:10] vous embrouiller. Encore,
[24:10] vous embrouiller. Encore, La mémoire, c'est vraiment génial. Compétences,
[24:11] Encore une fois, la mémoire est vraiment
[24:11] Encore une fois, la mémoire est vraiment géniale.
[24:12] La mémoire, c'est vraiment génial. Compétences,
[24:12] géniale.
[24:12] La mémoire, c'est vraiment génial. Compétences, par exemple, est l'une des meilleures façons
[24:12] géniale. Les compétences, par exemple, sont l'un
[24:13] Les compétences, par exemple, sont l'un
[24:13] Les compétences, par exemple, sont l'un des meilleurs moyens d'y parvenir.
[24:14] par exemple, est l'une des meilleures façons
[24:14] par exemple, est l'une des meilleures façons pour le mettre en œuvre.
[24:15] des meilleurs moyens d'y parvenir.
[24:15] des meilleurs moyens d'y parvenir. Les compétences aident, mais comme le
[24:17] pour le mettre en œuvre.
[24:18] Les compétences aident, mais comme le
[24:18] Les compétences aident, mais comme le dit la diapositive, en moyenne, pourquoi
[24:20] Les compétences sont utiles, mais comme l'indique la diapositive,
[24:20] Les compétences sont utiles, mais comme l'indique la diapositive, , en moyenne, pourquoi les compétences peuvent
[24:22] dit la diapositive, en moyenne, pourquoi
[24:22] dit la diapositive, en moyenne, pourquoi une compétence ne serait-elle pas utile
[24:22] , en moyenne, pourquoi les compétences peuvent
[24:22] , en moyenne, pourquoi les compétences peuvent être inutile ?
[24:25] une compétence ne serait-elle pas utile
[24:25] une compétence ne serait-elle pas utile ?
[24:26] ?
[24:26] ? Réfléchissez-y.
[24:28] Réfléchissez-y.
[24:28] Réfléchissez-y. La raison est souvent liée aux
[24:28] Réfléchissez-y.
[24:28] Réfléchissez-y. Et la raison réside souvent dans des changements avec
[24:30] La raison est souvent liée aux
[24:30] La raison est souvent liée aux changements au fil du temps.
[24:30] Et la raison réside souvent dans des changements avec
[24:30] Et la raison réside souvent dans des changements avec au fil du temps.
[24:32] au fil du temps.
[24:32] au fil du temps. Les modèles s'améliorent. Vous avez créé
[24:32] changements au fil du temps.
[24:32] changements au fil du temps. Les modèles s'améliorent.
[24:34] Les modèles s'améliorent.
[24:34] Les modèles s'améliorent. Vous avez créé une compétence sur le
[24:34] Les modèles s'améliorent. Vous avez créé
[24:34] Les modèles s'améliorent. Vous avez créé compétences sur le modèle de l'année dernière, où vous
[24:36] Vous avez créé une compétence sur le
[24:36] Vous avez créé une compétence sur le modèle de l'année dernière où vous
[24:37] compétences sur le modèle de l'année dernière, où vous
[24:37] compétences sur le modèle de l'année dernière, où vous il a fallu donner des instructions claires, étape par étape.
[24:37] modèle de l'année dernière où vous
[24:37] modèle de l'année dernière où vous deviez donner des instructions étape par
[24:39] il a fallu donner des instructions claires, étape par étape.
[24:39] il a fallu donner des instructions claires, étape par étape. les instructions indiquent comment écrire un fichier
[24:39] deviez donner des instructions étape par
[24:39] deviez donner des instructions étape par étape, par exemple, pour rédiger un
[24:41] étape, par exemple, pour rédiger un
[24:41] étape, par exemple, pour rédiger un fichier PowerPoint ou créer un PDF.
[24:41] les instructions indiquent comment écrire un fichier
[24:41] les instructions indiquent comment écrire un fichier PowerPoint ou comment créer un PDF. Tu sais
[24:44] PowerPoint ou comment créer un PDF. Tu sais
[24:44] PowerPoint ou comment créer un PDF. Tu sais Quoi? Les modèles plus récents savent tout simplement comment
[24:44] fichier PowerPoint ou créer un PDF.
[24:44] fichier PowerPoint ou créer un PDF. Vous savez quoi ? Les modèles plus
[24:45] Vous savez quoi ? Les modèles plus
[24:45] Vous savez quoi ? Les modèles plus récents savent tout simplement comment
[24:46] Quoi? Les modèles plus récents savent tout simplement comment
[24:46] Quoi? Les modèles plus récents savent tout simplement comment pour le faire. Ils savent comment faire.
[24:46] récents savent tout simplement comment
[24:46] récents savent tout simplement comment faire. Ils savent le faire très
[24:47] faire. Ils savent le faire très
[24:47] faire. Ils savent le faire très efficacement.
[24:47] pour le faire. Ils savent comment faire.
[24:47] pour le faire. Ils savent comment faire. très efficacement. Alors quand tu reviendras
[24:48] efficacement.
[24:48] efficacement. Et donc, quand vous revenez à votre
[24:49] Et donc, quand vous revenez à votre
[24:49] Et donc, quand vous revenez à votre ancienne compétence qui contient ces
[24:49] très efficacement. Alors quand tu reviendras
[24:49] très efficacement. Alors quand tu reviendras à ta vieille habitude avec ces
[24:51] ancienne compétence qui contient ces
[24:51] ancienne compétence qui contient ces instructions, cela ralentit le modèle et
[24:51] à ta vieille habitude avec ces
[24:51] à ta vieille habitude avec ces des instructions, cela le ralentit, le rend
[24:52] instructions, cela ralentit le modèle et
[24:52] instructions, cela ralentit le modèle et le fait régresser.
[24:53] des instructions, cela le ralentit, le rend
[24:53] des instructions, cela le ralentit, le rend travailler pire. C'est donc ici que vous devez
[24:54] le fait régresser.
[24:54] le fait régresser. C'est donc là que vous devez constamment
[24:55] travailler pire. C'est donc ici que vous devez
[24:55] travailler pire. C'est donc ici que vous devez Je pense constamment aux mises à jour et
[24:56] C'est donc là que vous devez constamment
[24:56] C'est donc là que vous devez constamment penser à mettre à jour et à réviser vos
[24:57] Je pense constamment aux mises à jour et
[24:57] Je pense constamment aux mises à jour et réviser régulièrement vos compétences
[24:57] penser à mettre à jour et à réviser vos
[24:57] penser à mettre à jour et à réviser vos compétences régulièrement.
[24:59] réviser régulièrement vos compétences
[24:59] réviser régulièrement vos compétences base. C’est pourquoi j’ai écrit cet article de blog.
[24:59] compétences régulièrement.
[24:59] compétences régulièrement. J'ai écrit un article de blog il y a
[25:01] J'ai écrit un article de blog il y a
[25:01] base. C’est pourquoi j’ai écrit cet article de blog.
[25:01] J'ai écrit un article de blog il y a quelque temps sur l'évaluation d'une
[25:01] base. C’est pourquoi j’ai écrit cet article de blog. Il y a quelque temps, à propos de l'évaluation des compétences.
[25:02] quelque temps sur l'évaluation d'une
[25:02] quelque temps sur l'évaluation d'une compétence.
[25:05] Il y a quelque temps, à propos de l'évaluation des compétences.
[25:05] Il y a quelque temps, à propos de l'évaluation des compétences. Ce n'est pas toujours possible, mais si vous avez
[25:07] On ne peut pas toujours le faire, mais
[25:07] On ne peut pas toujours le faire, mais si vous avez un bon test pour savoir si
[25:07] Ce n'est pas toujours possible, mais si vous avez
[25:07] Ce n'est pas toujours possible, mais si vous avez un bon test qui permet de déterminer si une compétence est présente
[25:09] si vous avez un bon test pour savoir si
[25:09] si vous avez un bon test pour savoir si une compétence est efficace ou non, vous
[25:10] un bon test qui permet de déterminer si une compétence est présente
[25:10] un bon test qui permet de déterminer si une compétence est présente En effet, vous pouvez l'exécuter sur
[25:11] une compétence est efficace ou non, vous
[25:11] une compétence est efficace ou non, vous pouvez l'exécuter sur différents modèles
[25:12] En effet, vous pouvez l'exécuter sur
[25:12] En effet, vous pouvez l'exécuter sur différents modèles, suivez les changements avec
[25:13] pouvez l'exécuter sur différents modèles
[25:13] pouvez l'exécuter sur différents modèles , observer les changements au fil du
[25:14] , observer les changements au fil du
[25:14] , observer les changements au fil du temps et voir quand votre compétence
[25:14] différents modèles, suivez les changements avec
[25:14] différents modèles, suivez les changements avec parfois et voir quand la compétence s'améliore
[25:16] temps et voir quand votre compétence
[25:16] temps et voir quand votre compétence apporte une réelle valeur ajoutée.
[25:17] parfois et voir quand la compétence s'améliore
[25:17] parfois et voir quand la compétence s'améliore résultat, et quand non.
[25:19] résultat, et quand non.
[25:19] résultat, et quand non. C'est donc quelque chose que vous devez faire régulièrement.
[25:19] apporte une réelle valeur ajoutée.
[25:19] apporte une réelle valeur ajoutée. C'est quelque chose que vous devez faire
[25:21] C'est quelque chose que vous devez faire
[25:21] C'est quelque chose que vous devez faire régulièrement, que ce soit par un
[25:21] C'est donc quelque chose que vous devez faire régulièrement.
[25:21] C'est donc quelque chose que vous devez faire régulièrement. : qu'il s'agisse d'un contrôle complet ou seulement
[25:22] régulièrement, que ce soit par un
[25:22] régulièrement, que ce soit par un contrôle complet ou simplement en
[25:23] : qu'il s'agisse d'un contrôle complet ou seulement
[25:23] : qu'il s'agisse d'un contrôle complet ou seulement contrôle épisodique des compétences,
[25:24] contrôle complet ou simplement en
[25:24] contrôle complet ou simplement en vérifiant vos compétences de manière
[25:25] contrôle épisodique des compétences,
[25:25] contrôle épisodique des compétences, en veillant à les garder dans
[25:25] vérifiant vos compétences de manière
[25:25] vérifiant vos compétences de manière informelle, pour vous assurer qu'elles
[25:27] en veillant à les garder dans
[25:27] en veillant à les garder dans au courant des derniers modèles
[25:27] informelle, pour vous assurer qu'elles
[25:27] informelle, pour vous assurer qu'elles restent à jour avec les derniers modèles
[25:29] restent à jour avec les derniers modèles
[25:29] restent à jour avec les derniers modèles .
[25:29] au courant des derniers modèles
[25:29] au courant des derniers modèles .
[25:30] .
[25:30] . Une autre chose que je trouve utile, c'est
[25:31] .
[25:31] . Une autre chose que je trouve utile,
[25:32] Une autre chose que je trouve utile,
[25:32] Une autre chose que je trouve utile, c'est cette notion de mémoire. Nous
[25:33] Une autre chose que je trouve utile, c'est
[25:33] Une autre chose que je trouve utile, c'est l'idée de mémoire. Nous voyons comment ils apparaissent
[25:34] c'est cette notion de mémoire. Nous
[25:34] c'est cette notion de mémoire. Nous voyons apparaître de nouveaux benchmarks
[25:35] l'idée de mémoire. Nous voyons comment ils apparaissent
[25:35] l'idée de mémoire. Nous voyons comment ils apparaissent de nouveaux benchmarks pour la mémoire, par exemple,
[25:36] voyons apparaître de nouveaux benchmarks
[25:36] voyons apparaître de nouveaux benchmarks de mémoire, comme celui-ci.
[25:37] de nouveaux benchmarks pour la mémoire, par exemple,
[25:37] de nouveaux benchmarks pour la mémoire, par exemple, tel. Je vois beaucoup de systèmes complexes
[25:38] de mémoire, comme celui-ci.
[25:38] de mémoire, comme celui-ci. Je vois beaucoup de systèmes de
[25:40] Je vois beaucoup de systèmes de
[25:40] Je vois beaucoup de systèmes de structure de mémoire complexes.
[25:40] tel. Je vois beaucoup de systèmes complexes
[25:40] tel. Je vois beaucoup de systèmes complexes structures de mémoire. Je pense aussi souvent,
[25:42] structure de mémoire complexes.
[25:42] structure de mémoire complexes. Je pense aussi souvent qu'un simple
[25:42] structures de mémoire. Je pense aussi souvent,
[25:42] structures de mémoire. Je pense aussi souvent, Qu'est-ce qu'un fichier Markdown simple ?
[25:43] Je pense aussi souvent qu'un simple
[25:43] Je pense aussi souvent qu'un simple fichier Markdown peut suffire.
[25:44] Qu'est-ce qu'un fichier Markdown simple ?
[25:44] Qu'est-ce qu'un fichier Markdown simple ? largement suffisant.
[25:46] fichier Markdown peut suffire.
[25:46] fichier Markdown peut suffire. Il est toujours utile de garder à
[25:46] largement suffisant.
[25:46] largement suffisant. Il est toujours bon de se rappeler quand vous
[25:47] Il est toujours utile de garder à
[25:47] Il est toujours utile de garder à l'esprit, dès que vous cherchez cela, de
[25:48] Il est toujours bon de se rappeler quand vous
[25:48] Il est toujours bon de se rappeler quand vous Vous cherchez quelque chose de similaire ? Faites-nous confiance.
[25:49] l'esprit, dès que vous cherchez cela, de
[25:49] l'esprit, dès que vous cherchez cela, de faire des vérifications instinctives
[25:50] Vous cherchez quelque chose de similaire ? Faites-nous confiance.
[25:50] Vous cherchez quelque chose de similaire ? Faites-nous confiance. à votre intuition.
[25:51] faire des vérifications instinctives
[25:51] faire des vérifications instinctives simples.
[25:53] à votre intuition.
[25:53] à votre intuition. Nous l'avons constaté avec RAG, comme la recherche d'agents
[25:53] simples.
[25:53] simples. Nous l'avons vu avec le RAG et comment
[25:55] Nous l'avons vu avec le RAG et comment
[25:55] Nous l'avons vu avec le RAG et comment la recherche agentique a fini par
[25:55] Nous l'avons constaté avec RAG, comme la recherche d'agents
[25:55] Nous l'avons constaté avec RAG, comme la recherche d'agents Finalement, de nombreux complexes ont simplement été remplacés.
[25:56] la recherche agentique a fini par
[25:56] la recherche agentique a fini par supplanter de nombreux systèmes RAG
[25:58] Finalement, de nombreux complexes ont simplement été remplacés.
[25:58] Finalement, de nombreux complexes ont simplement été remplacés. Systèmes RAG. Et vous savez quoi ? Nous pouvons
[25:58] supplanter de nombreux systèmes RAG
[25:58] supplanter de nombreux systèmes RAG complexes. Et vous savez quoi ? Nous
[26:00] complexes. Et vous savez quoi ? Nous
[26:00] complexes. Et vous savez quoi ? Nous pourrions observer la même chose avec la
[26:00] Systèmes RAG. Et vous savez quoi ? Nous pouvons
[26:00] Systèmes RAG. Et vous savez quoi ? Nous pouvons On observe le même phénomène avec la mémoire. Voici un exemple
[26:01] pourrions observer la même chose avec la
[26:01] pourrions observer la même chose avec la mémoire.
[26:02] mémoire.
[26:02] mémoire. Par exemple, j'ai vu quelqu'un dire : «
[26:03] On observe le même phénomène avec la mémoire. Voici un exemple
[26:03] On observe le même phénomène avec la mémoire. Voici un exemple , que j'ai vu où quelqu'un a dit : tu sais
[26:04] Par exemple, j'ai vu quelqu'un dire : «
[26:04] Par exemple, j'ai vu quelqu'un dire : « Vous savez quoi ? » Au lieu de votre
[26:05] , que j'ai vu où quelqu'un a dit : tu sais
[26:05] , que j'ai vu où quelqu'un a dit : tu sais Quoi? Au lieu de votre système compliqué
[26:06] Vous savez quoi ? » Au lieu de votre
[26:06] Vous savez quoi ? » Au lieu de votre système de mémoire complexe, je peux
[26:06] Quoi? Au lieu de votre système compliqué
[26:06] Quoi? Au lieu de votre système compliqué Je peux simplement utiliser la mémoire
[26:07] système de mémoire complexe, je peux
[26:07] système de mémoire complexe, je peux simplement faire une recherche. Je vais
[26:08] Je peux simplement utiliser la mémoire
[26:08] Je peux simplement utiliser la mémoire recherche. Je vais simplement chercher tout ce qui est ancien et
[26:09] simplement faire une recherche. Je vais
[26:09] simplement faire une recherche. Je vais juste chercher dans toutes les anciennes
[26:10] juste chercher dans toutes les anciennes
[26:10] juste chercher dans toutes les anciennes données et les trouver.
[26:10] recherche. Je vais simplement chercher tout ce qui est ancien et
[26:10] recherche. Je vais simplement chercher tout ce qui est ancien et Je le trouverai. Cela a mieux fonctionné que d'avoir
[26:11] données et les trouver.
[26:11] données et les trouver. Cela a mieux fonctionné que d'avoir une
[26:13] Cela a mieux fonctionné que d'avoir une
[26:13] Cela a mieux fonctionné que d'avoir une couche de mémoire sophistiquée de ce
[26:13] Je le trouverai. Cela a mieux fonctionné que d'avoir
[26:13] Je le trouverai. Cela a mieux fonctionné que d'avoir une sorte de couche de mémoire sophistiquée.
[26:15] couche de mémoire sophistiquée de ce
[26:15] couche de mémoire sophistiquée de ce genre.
[26:16] genre.
[26:16] genre. Donc, en avançant, faites confiance à
[26:16] une sorte de couche de mémoire sophistiquée.
[26:16] une sorte de couche de mémoire sophistiquée. Donc, en passant par là, juste
[26:17] Donc, en avançant, faites confiance à
[26:17] Donc, en avançant, faites confiance à votre intuition pour vérifier si cette
[26:18] Donc, en passant par là, juste
[26:18] Donc, en passant par là, juste Vérifiez par vous-même si la valeur ajoutée en vaut la peine.
[26:19] votre intuition pour vérifier si cette
[26:19] votre intuition pour vérifier si cette complexité ajoutée en vaut la peine, car
[26:20] Vérifiez par vous-même si la valeur ajoutée en vaut la peine.
[26:20] Vérifiez par vous-même si la valeur ajoutée en vaut la peine. sa complexité, car autant que
[26:21] complexité ajoutée en vaut la peine, car
[26:21] complexité ajoutée en vaut la peine, car à mesure que ces modèles s'améliorent,
[26:22] sa complexité, car autant que
[26:22] sa complexité, car autant que Les modèles s'améliorent, ils sont capables de le faire eux-mêmes
[26:23] à mesure que ces modèles s'améliorent,
[26:23] à mesure que ces modèles s'améliorent, ils deviennent capables de gérer
[26:24] Les modèles s'améliorent, ils sont capables de le faire eux-mêmes
[26:24] Les modèles s'améliorent, ils sont capables de le faire eux-mêmes pour accomplir bon nombre de ces tâches.
[26:25] ils deviennent capables de gérer
[26:25] ils deviennent capables de gérer eux-mêmes bon nombre de ces tâches.
[26:28] eux-mêmes bon nombre de ces tâches.
[26:28] eux-mêmes bon nombre de ces tâches. Très bien.
[26:28] pour accomplir bon nombre de ces tâches.
[26:28] pour accomplir bon nombre de ces tâches. D'ACCORD. Prêt à passer à autre chose ?
[26:29] Très bien.
[26:30] Très bien. Prêts à passer à la suite ?
[26:32] D'ACCORD. Prêt à passer à autre chose ?
[26:32] D'ACCORD. Prêt à passer à autre chose ? Très bien, passons au routage.
[26:32] Prêts à passer à la suite ?
[26:32] Prêts à passer à la suite ? Ok, passons au routage de modèles.
[26:34] Très bien, passons au routage.
[26:34] Très bien, passons au routage. modèles.
[26:35] modèles.
[26:35] modèles. L'idée ici est que les modèles arrivent en
[26:35] Ok, passons au routage de modèles.
[26:35] Ok, passons au routage de modèles. L'idée ici est que les modèles ont des
[26:37] L'idée ici est que les modèles arrivent en
[26:37] L'idée ici est que les modèles arrivent en formes, tailles et avec différentes
[26:37] L'idée ici est que les modèles ont des
[26:37] L'idée ici est que les modèles ont des formes, des tailles et des puissances
[26:39] formes, des tailles et des puissances
[26:39] formes, des tailles et des puissances différentes.
[26:39] formes, tailles et avec différentes
[26:39] formes, tailles et avec différentes avantages. Quand utiliser
[26:41] différentes.
[26:41] différentes. Quand faut-il en utiliser un meilleur ?
[26:42] avantages. Quand utiliser
[26:42] avantages. Quand utiliser le meilleur modèle ? J'ai donc dû
[26:43] Quand faut-il en utiliser un meilleur ?
[26:43] Quand faut-il en utiliser un meilleur ? J'ai dû créer un atelier pour cela.
[26:44] le meilleur modèle ? J'ai donc dû
[26:44] le meilleur modèle ? J'ai donc dû créer un atelier pour cela. C'était très
[26:45] J'ai dû créer un atelier pour cela.
[26:45] J'ai dû créer un atelier pour cela. C'était un atelier très difficile à
[26:46] créer un atelier pour cela. C'était très
[26:46] créer un atelier pour cela. C'était très un atelier difficile car je voulais montrer,
[26:47] C'était un atelier très difficile à
[26:47] C'était un atelier très difficile à concevoir car je voulais montrer que,
[26:49] un atelier difficile car je voulais montrer,
[26:49] un atelier difficile car je voulais montrer, que parfois un modèle faible ne suffit pas et
[26:49] concevoir car je voulais montrer que,
[26:49] concevoir car je voulais montrer que, parfois, un modèle faible ne suffit pas
[26:51] que parfois un modèle faible ne suffit pas et
[26:51] que parfois un modèle faible ne suffit pas et Vous devez en utiliser un plus puissant.
[26:51] parfois, un modèle faible ne suffit pas
[26:51] parfois, un modèle faible ne suffit pas et qu'il faut utiliser un modèle plus
[26:53] et qu'il faut utiliser un modèle plus
[26:53] et qu'il faut utiliser un modèle plus puissant.
[26:55] Vous devez en utiliser un plus puissant.
[26:55] Vous devez en utiliser un plus puissant. Mais toutes les tâches que j'ai préparées et qui
[26:55] puissant.
[26:55] puissant. Mais toutes les tâches que j'avais
[26:57] Mais toutes les tâches que j'avais
[26:57] Mais toutes les tâches que j'avais créées pour un modèle faible, et qu'un
[26:57] Mais toutes les tâches que j'ai préparées et qui
[26:57] Mais toutes les tâches que j'ai préparées et qui ne pouvait pas être réalisé par un modèle faible, mais
[26:59] créées pour un modèle faible, et qu'un
[26:59] créées pour un modèle faible, et qu'un modèle performant pouvait accomplir, ne
[27:00] ne pouvait pas être réalisé par un modèle faible, mais
[27:00] ne pouvait pas être réalisé par un modèle faible, mais Elle aurait pu être forte, mais elle s'est avérée éphémère.
[27:01] modèle performant pouvait accomplir, ne
[27:01] modèle performant pouvait accomplir, ne duraient pas longtemps car les modèles
[27:02] Elle aurait pu être forte, mais elle s'est avérée éphémère.
[27:02] Elle aurait pu être forte, mais elle s'est avérée éphémère. parce que les modèles faibles deviennent meilleurs
[27:03] duraient pas longtemps car les modèles
[27:03] duraient pas longtemps car les modèles faibles s'améliorent littéralement
[27:04] parce que les modèles faibles deviennent meilleurs
[27:04] parce que les modèles faibles deviennent meilleurs Littéralement tous les mois.
[27:05] faibles s'améliorent littéralement
[27:05] faibles s'améliorent littéralement chaque mois.
[27:06] Littéralement tous les mois.
[27:06] Littéralement tous les mois. C'était une tâche très difficile, et au final...
[27:07] chaque mois.
[27:07] chaque mois. C'était donc une tâche très complexe, et
[27:09] C'était donc une tâche très complexe, et
[27:09] C'était donc une tâche très complexe, et j'ai fini par faire un peu comme Simon
[27:09] C'était une tâche très difficile, et au final...
[27:09] C'était une tâche très difficile, et au final... J'ai finalement fait comme Simon.
[27:11] j'ai fini par faire un peu comme Simon
[27:11] j'ai fini par faire un peu comme Simon Williamson : évaluons la qualité du
[27:11] J'ai finalement fait comme Simon.
[27:11] J'ai finalement fait comme Simon. Williamson : évaluons la qualité du modèle,
[27:13] Williamson : évaluons la qualité du
[27:13] Williamson : évaluons la qualité du modèle en leur demandant de créer un SVG
[27:13] Williamson : évaluons la qualité du modèle,
[27:13] Williamson : évaluons la qualité du modèle, leur demander de créer un SVG.
[27:15] modèle en leur demandant de créer un SVG
[27:15] modèle en leur demandant de créer un SVG .
[27:19] Tu pourrais créer un jeu vidéo, tu pourrais
[27:19] Tu pourrais créer un jeu vidéo, tu pourrais Il s'agirait de faire une animation, mais cela donne
[27:20] J'aurais pu créer un jeu vidéo, j'aurais
[27:20] J'aurais pu créer un jeu vidéo, j'aurais pu faire une animation, mais cela donne
[27:21] Il s'agirait de faire une animation, mais cela donne
[27:21] Il s'agirait de faire une animation, mais cela donne une certaine compréhension de ce que signifie être bon
[27:22] pu faire une animation, mais cela donne
[27:22] pu faire une animation, mais cela donne un aperçu de la capacité des modèles à
[27:24] une certaine compréhension de ce que signifie être bon
[27:24] une certaine compréhension de ce que signifie être bon Les modèles peuvent le faire si vous leur donnez
[27:25] un aperçu de la capacité des modèles à
[27:25] un aperçu de la capacité des modèles à gérer des tâches visuelles complexes.
[27:26] Les modèles peuvent le faire si vous leur donnez
[27:26] Les modèles peuvent le faire si vous leur donnez une tâche visuelle complexe.
[27:29] une tâche visuelle complexe.
[27:29] une tâche visuelle complexe. Nous constatons que les différents modèles fonctionnent différemment.
[27:31] On voit ici que les modèles réagissent
[27:31] On voit ici que les modèles réagissent différemment, car ils possèdent des
[27:31] Nous constatons que les différents modèles fonctionnent différemment.
[27:31] Nous constatons que les différents modèles fonctionnent différemment. différemment, et c'est parce que les modèles ont
[27:33] différemment, car ils possèdent des
[27:33] différemment, car ils possèdent des points forts différents, n'est-ce pas ?
[27:33] différemment, et c'est parce que les modèles ont
[27:33] différemment, et c'est parce que les modèles ont Des forces différentes, n'est-ce pas ? Est-ce
[27:35] points forts différents, n'est-ce pas ?
[27:35] points forts différents, n'est-ce pas ? Qu'il s'agisse de génération de code, de
[27:36] Des forces différentes, n'est-ce pas ? Est-ce
[27:36] Des forces différentes, n'est-ce pas ? Est-ce concerne la génération de code, visuelle
[27:38] Qu'il s'agisse de génération de code, de
[27:38] Qu'il s'agisse de génération de code, de conception visuelle, ou dans ce cas, de
[27:38] concerne la génération de code, visuelle
[27:38] concerne la génération de code, visuelle conception, ou, comme dans ce cas,
[27:40] conception visuelle, ou dans ce cas, de
[27:40] conception visuelle, ou dans ce cas, de cohérence de mouvement.
[27:40] conception, ou, comme dans ce cas,
[27:40] conception, ou, comme dans ce cas, coordination des mouvements.
[27:41] cohérence de mouvement.
[27:41] cohérence de mouvement. Les modèles ont des forces distinctes et
[27:42] coordination des mouvements.
[27:42] coordination des mouvements. Ainsi, chaque modèle présente des atouts différents.
[27:44] Les modèles ont des forces distinctes et
[27:44] Les modèles ont des forces distinctes et , devinez quoi, des coûts différents.
[27:44] Ainsi, chaque modèle présente des atouts différents.
[27:44] Ainsi, chaque modèle présente des atouts différents. Et devinez quoi, des coûts différents.
[27:47] Et devinez quoi, des coûts différents.
[27:47] Et devinez quoi, des coûts différents. Donc, si vous pouvez choisir le bon
[27:48] , devinez quoi, des coûts différents.
[27:48] , devinez quoi, des coûts différents. Donc, si vous choisissez le bon modèle
[27:49] Donc, si vous pouvez choisir le bon
[27:49] Donc, si vous pouvez choisir le bon modèle pour la bonne tâche, et si
[27:50] Donc, si vous choisissez le bon modèle
[27:50] Donc, si vous choisissez le bon modèle pour la bonne tâche, et si c'est une
[27:51] modèle pour la bonne tâche, et si
[27:51] modèle pour la bonne tâche, et si C'est une tâche plus facile, utilisez
[27:52] pour la bonne tâche, et si c'est une
[27:52] pour la bonne tâche, et si c'est une tâche simple, utilisez un modèle simple
[27:53] C'est une tâche plus facile, utilisez
[27:53] C'est une tâche plus facile, utilisez avec un modèle plus simple, vous pouvez significativement
[27:54] tâche simple, utilisez un modèle simple
[27:54] tâche simple, utilisez un modèle simple pour économiser beaucoup d'argent.
[27:55] avec un modèle plus simple, vous pouvez significativement
[27:55] avec un modèle plus simple, vous pouvez significativement économiser de l'argent. Nous constatons cela grâce à
[27:57] pour économiser beaucoup d'argent.
[27:57] pour économiser beaucoup d'argent. C'est ce qu'on observe avec le routage
[27:57] économiser de l'argent. Nous constatons cela grâce à
[27:57] économiser de l'argent. Nous constatons cela grâce à modèles de routage. Voici un exemple tiré de
[27:58] C'est ce qu'on observe avec le routage
[27:58] C'est ce qu'on observe avec le routage de modèles. Ceci est un exemple de
[27:59] modèles de routage. Voici un exemple tiré de
[27:59] modèles de routage. Voici un exemple tiré de Curseur, mais presque tous les produits pour
[27:59] de modèles. Ceci est un exemple de
[27:59] de modèles. Ceci est un exemple de Kursor, mais quasiment tous les produits
[28:01] Curseur, mais presque tous les produits pour
[28:01] Curseur, mais presque tous les produits pour En matière de programmation, tous les acteurs du marché proposent désormais ce service.
[28:01] Kursor, mais quasiment tous les produits
[28:01] Kursor, mais quasiment tous les produits de programmation proposent désormais un
[28:03] En matière de programmation, tous les acteurs du marché proposent désormais ce service.
[28:03] En matière de programmation, tous les acteurs du marché proposent désormais ce service. un certain routage des modèles. Et maintenant je
[28:04] de programmation proposent désormais un
[28:04] de programmation proposent désormais un système de routage de modèles. Je veux
[28:06] un certain routage des modèles. Et maintenant je
[28:06] un certain routage des modèles. Et maintenant je Je veux que vous réfléchissiez au routage.
[28:06] système de routage de modèles. Je veux
[28:06] système de routage de modèles. Je veux que vous réfléchissiez au routage de
[28:07] que vous réfléchissiez au routage de
[28:07] que vous réfléchissiez au routage de modèles.
[28:08] Je veux que vous réfléchissiez au routage.
[28:08] Je veux que vous réfléchissiez au routage. modèles. Excellente idée, n'est-ce pas ?
[28:08] modèles.
[28:08] modèles. Excellente idée, n'est-ce pas ?
[28:11] modèles. Excellente idée, n'est-ce pas ? Mettons en place le routage
[28:11] Excellente idée, n'est-ce pas ?
[28:11] Excellente idée, n'est-ce pas ? Faisons en sorte que le routage de
[28:13] Faisons en sorte que le routage de
[28:13] Faisons en sorte que le routage de modèles fonctionne à chaque étape
[28:13] Mettons en place le routage
[28:13] Mettons en place le routage Les modèles ont été travaillés sur chaque individu
[28:15] modèles fonctionne à chaque étape
[28:15] modèles fonctionne à chaque étape individuelle. À chaque étape de votre
[28:15] Les modèles ont été travaillés sur chaque individu
[28:15] Les modèles ont été travaillés sur chaque individu étape. À chaque étape de votre tâche
[28:17] individuelle. À chaque étape de votre
[28:17] individuelle. À chaque étape de votre tâche, vous devriez appliquer le routage
[28:17] étape. À chaque étape de votre tâche
[28:17] étape. À chaque étape de votre tâche Le routage du modèle devrait fonctionner.
[28:18] tâche, vous devriez appliquer le routage
[28:18] tâche, vous devriez appliquer le routage de modèles.
[28:20] Le routage du modèle devrait fonctionner.
[28:20] Le routage du modèle devrait fonctionner. Si vous hochez la tête maintenant,
[28:20] de modèles.
[28:20] de modèles. Si vous hochez la tête en m'écoutant,
[28:22] Si vous hochez la tête maintenant,
[28:22] Si vous hochez la tête maintenant, Si vous êtes d'accord avec cela, vous avez tort.
[28:23] Si vous hochez la tête en m'écoutant,
[28:23] Si vous hochez la tête en m'écoutant, vous avez tort.
[28:25] Si vous êtes d'accord avec cela, vous avez tort.
[28:25] Si vous êtes d'accord avec cela, vous avez tort. Je t'ai piégé.
[28:25] vous avez tort.
[28:25] vous avez tort. Je vous ai piégés.
[28:27] Je t'ai piégé.
[28:27] Je t'ai piégé. En fait, si vous parvenez à le faire fonctionner
[28:27] Je vous ai piégés.
[28:27] Je vous ai piégés. En réalité, si vous le faites à chaque
[28:29] En fait, si vous parvenez à le faire fonctionner
[28:29] En fait, si vous parvenez à le faire fonctionner à chaque étape du voyage, peut-être
[28:30] En réalité, si vous le faites à chaque
[28:30] En réalité, si vous le faites à chaque étape, cela pourrait être meilleur, mais
[28:31] à chaque étape du voyage, peut-être
[28:31] à chaque étape du voyage, peut-être Les résultats seront meilleurs, mais vous venez de…
[28:33] étape, cela pourrait être meilleur, mais
[28:33] étape, cela pourrait être meilleur, mais vous gaspillez votre argent.
[28:34] Les résultats seront meilleurs, mais vous venez de…
[28:34] Les résultats seront meilleurs, mais vous venez de… Vous gaspillez de l'argent.
[28:37] Vous gaspillez de l'argent.
[28:37] Vous gaspillez de l'argent. Et les modèles de programmation modernes ou
[28:39] Et les modèles de programmation modernes ou
[28:39] Et les modèles de programmation modernes ou les modèles modernes en général, de sorte que
[28:40] Pour utiliser efficacement les modèles
[28:40] Pour utiliser efficacement les modèles de programmation modernes, vous devez
[28:41] les modèles modernes en général, de sorte que
[28:41] les modèles modernes en général, de sorte que Pour les utiliser efficacement, il faut
[28:42] de programmation modernes, vous devez
[28:42] de programmation modernes, vous devez tirer parti du cache.
[28:43] Pour les utiliser efficacement, il faut
[28:43] Pour les utiliser efficacement, il faut en tenant compte de la mise en cache.
[28:45] tirer parti du cache.
[28:45] tirer parti du cache. Sinon, vous allez payer très cher en
[28:45] en tenant compte de la mise en cache.
[28:45] en tenant compte de la mise en cache. Sinon, vous paierez cher pour refaire les travaux.
[28:47] Sinon, vous paierez cher pour refaire les travaux.
[28:47] Sinon, vous paierez cher pour refaire les travaux. en utilisant.
[28:47] Sinon, vous allez payer très cher en
[28:47] Sinon, vous allez payer très cher en réutilisation.
[28:49] réutilisation.
[28:49] réutilisation. Il ne faut donc pas changer de modèle
[28:49] en utilisant.
[28:49] en utilisant. Par conséquent, il ne faut pas changer trop souvent.
[28:51] Il ne faut donc pas changer de modèle
[28:51] Il ne faut donc pas changer de modèle trop souvent, car cela gâche le bénéfice
[28:52] Par conséquent, il ne faut pas changer trop souvent.
[28:52] Par conséquent, il ne faut pas changer trop souvent. des modèles, car cela gaspille de l'argent.
[28:53] trop souvent, car cela gâche le bénéfice
[28:53] trop souvent, car cela gâche le bénéfice du cache.
[28:55] du cache.
[28:55] du cache. Au lieu de cela, je conseille
[28:57] Au lieu de cela, je conseille
[28:57] Au lieu de cela, je conseille d'appliquer le routage de modèles au
[28:57] Au lieu de cela, je parle aux gens de
[28:57] Au lieu de cela, je parle aux gens de modèles de routage&nbsp;: faites ceci sur
[28:59] d'appliquer le routage de modèles au
[28:59] d'appliquer le routage de modèles au niveau de la tâche entière, et non à
[29:00] modèles de routage&nbsp;: faites ceci sur
[29:00] modèles de routage&nbsp;: faites ceci sur le niveau de la tâche, et non ses parties individuelles
[29:01] niveau de la tâche entière, et non à
[29:01] niveau de la tâche entière, et non à chaque étape individuelle.
[29:02] le niveau de la tâche, et non ses parties individuelles
[29:02] le niveau de la tâche, et non ses parties individuelles étapes.
[29:03] étapes.
[29:03] étapes. Quelques points supplémentaires&nbsp;: parfois pour des choses où
[29:03] chaque étape individuelle.
[29:03] chaque étape individuelle. Autre chose : pour certaines tâches
[29:05] Autre chose : pour certaines tâches
[29:05] Autre chose : pour certaines tâches nécessitant un vérificateur ou une
[29:05] Quelques points supplémentaires&nbsp;: parfois pour des choses où
[29:05] Quelques points supplémentaires&nbsp;: parfois pour des choses où vous pouvez avoir un vérificateur ou un mécanisme
[29:07] nécessitant un vérificateur ou une
[29:07] nécessitant un vérificateur ou une sélection, demandez au modèle
[29:07] vous pouvez avoir un vérificateur ou un mécanisme
[29:07] vous pouvez avoir un vérificateur ou un mécanisme choix, il vaut la peine de laisser le modèle faire
[29:08] sélection, demandez au modèle
[29:08] sélection, demandez au modèle d'effectuer plusieurs exécutions.
[29:09] choix, il vaut la peine de laisser le modèle faire
[29:10] choix, il vaut la peine de laisser le modèle faire plusieurs tentatives. Dans ce cas, utilisez
[29:11] d'effectuer plusieurs exécutions.
[29:11] d'effectuer plusieurs exécutions. Dans ce cas, utiliser un modèle moins
[29:12] plusieurs tentatives. Dans ce cas, utilisez
[29:12] plusieurs tentatives. Dans ce cas, utilisez modèle moins cher pour plusieurs essais
[29:13] Dans ce cas, utiliser un modèle moins
[29:13] Dans ce cas, utiliser un modèle moins coûteux pour plusieurs exécutions offre
[29:14] modèle moins cher pour plusieurs essais
[29:14] modèle moins cher pour plusieurs essais au final, cela offre une meilleure précision et reste
[29:15] coûteux pour plusieurs exécutions offre
[29:15] coûteux pour plusieurs exécutions offre une meilleure précision tout en restant
[29:16] au final, cela offre une meilleure précision et reste
[29:16] au final, cela offre une meilleure précision et reste est moins cher que d'utiliser
[29:17] une meilleure précision tout en restant
[29:17] une meilleure précision tout en restant moins onéreux qu'un modèle plus cher.
[29:18] est moins cher que d'utiliser
[29:18] est moins cher que d'utiliser modèle plus cher. Je pense que nous en avons encore beaucoup
[29:20] moins onéreux qu'un modèle plus cher.
[29:20] moins onéreux qu'un modèle plus cher. Je pense qu'il y a encore beaucoup à
[29:20] modèle plus cher. Je pense que nous en avons encore beaucoup
[29:20] modèle plus cher. Je pense que nous en avons encore beaucoup Ce qu'il faut savoir
[29:21] Je pense qu'il y a encore beaucoup à
[29:21] Je pense qu'il y a encore beaucoup à apprendre sur le routage de modèles.
[29:21] Ce qu'il faut savoir
[29:21] Ce qu'il faut savoir modèles de routage. Nous voyons ici
[29:22] apprendre sur le routage de modèles.
[29:22] apprendre sur le routage de modèles. Nous voyons d'autres approches
[29:23] modèles de routage. Nous voyons ici
[29:23] modèles de routage. Nous voyons ici d'autres approches dont nous apprenons constamment
[29:24] Nous voyons d'autres approches
[29:24] Nous voyons d'autres approches consistant à apprendre de manière
[29:25] consistant à apprendre de manière
[29:25] consistant à apprendre de manière répétée au fil du temps comment ces
[29:26] d'autres approches dont nous apprenons constamment
[29:26] d'autres approches dont nous apprenons constamment parfois comment ces tâches fonctionnent.
[29:27] répétée au fil du temps comment ces
[29:27] répétée au fil du temps comment ces tâches fonctionnent.
[29:28] parfois comment ces tâches fonctionnent.
[29:28] parfois comment ces tâches fonctionnent. Utilisez ceci pour vous aider
[29:28] tâches fonctionnent.
[29:28] tâches fonctionnent. Utilisez cela pour orienter le routage
[29:30] Utilisez ceci pour vous aider
[29:30] Utilisez ceci pour vous aider améliorer le routage des modèles dans
[29:30] Utilisez cela pour orienter le routage
[29:30] Utilisez cela pour orienter le routage de modèles de cette façon.
[29:32] améliorer le routage des modèles dans
[29:32] améliorer le routage des modèles dans Par ici.
[29:34] de modèles de cette façon.
[29:34] de modèles de cette façon. Bien sûr, au-delà du simple choix de
[29:34] Par ici.
[29:34] Par ici. Bien sûr, outre le simple fait de choisir différents
[29:36] Bien sûr, au-delà du simple choix de
[29:36] Bien sûr, au-delà du simple choix de modèles, on peut toujours se demander :
[29:36] Bien sûr, outre le simple fait de choisir différents
[29:36] Bien sûr, outre le simple fait de choisir différents des modèles, on peut toujours se dire : « Hmm »
[29:38] modèles, on peut toujours se demander :
[29:38] modèles, on peut toujours se demander : devrions-nous entraîner notre propre
[29:38] des modèles, on peut toujours se dire : « Hmm »
[29:38] des modèles, on peut toujours se dire : « Hmm » ", devrions-nous entraîner le modèle ?"
[29:40] devrions-nous entraîner notre propre
[29:40] devrions-nous entraîner notre propre modèle ?
[29:42] modèle ?
[29:42] modèle ? L'entraînement est un aspect important,
[29:45] L'entraînement est un aspect important,
[29:45] L'entraînement est un aspect important, mais il demande beaucoup de travail
[29:46] Je crois que l'apprentissage est une partie importante de
[29:46] Je crois que l'apprentissage est une partie importante de mais je dirai que cela demande beaucoup
[29:47] mais il demande beaucoup de travail
[29:47] mais il demande beaucoup de travail initial, surtout quand on sait que les
[29:48] mais je dirai que cela demande beaucoup
[29:48] mais je dirai que cela demande beaucoup travaux antérieurs, et aussi le modèle
[29:50] travaux antérieurs, et aussi le modèle
[29:50] travaux antérieurs, et aussi le modèle s'améliorent constamment.
[29:50] initial, surtout quand on sait que les
[29:50] initial, surtout quand on sait que les modèles s'améliorent constamment. Vous
[29:53] s'améliorent constamment.
[29:53] s'améliorent constamment. Il faut donc prendre tout cela en compte.
[29:53] modèles s'améliorent constamment. Vous
[29:53] modèles s'améliorent constamment. Vous devez donc prendre tout cela en
[29:55] Il faut donc prendre tout cela en compte.
[29:55] Il faut donc prendre tout cela en compte. lorsqu'on envisage la possibilité d'utiliser
[29:55] devez donc prendre tout cela en
[29:55] devez donc prendre tout cela en considération lorsque vous envisagez
[29:56] considération lorsque vous envisagez
[29:56] considération lorsque vous envisagez d'utiliser un meilleur modèle ou d'en
[29:57] lorsqu'on envisage la possibilité d'utiliser
[29:57] lorsqu'on envisage la possibilité d'utiliser un meilleur modèle ou apprendre par soi-même
[29:58] d'utiliser un meilleur modèle ou d'en
[29:58] d'utiliser un meilleur modèle ou d'en entraîner un pour votre propre système.
[29:59] un meilleur modèle ou apprendre par soi-même
[29:59] un meilleur modèle ou apprendre par soi-même Des modèles adaptés à vos besoins.
[30:04] D'accord, nous avons passé en revue le
[30:04] D'accord, nous avons passé en revue le choix du modèle.
[30:10] J'ai considérablement remanié cette section.
[30:10] J'ai considérablement remanié cette section. mois dernier.
[30:10] Cette section a été largement remaniée
[30:10] Cette section a été largement remaniée le mois dernier.
[30:12] mois dernier.
[30:12] mois dernier. C'est l'un des plus grands changements dans la façon dont nous
[30:12] le mois dernier.
[30:12] le mois dernier. C'est l'un des changements les plus
[30:14] C'est l'un des changements les plus
[30:14] C'est l'un des changements les plus importants dans l'utilisation des agents
[30:14] C'est l'un des plus grands changements dans la façon dont nous
[30:14] C'est l'un des plus grands changements dans la façon dont nous Nous utilisons des agents pour la programmation
[30:16] importants dans l'utilisation des agents
[30:16] importants dans l'utilisation des agents de codage.
[30:17] Nous utilisons des agents pour la programmation
[30:17] Nous utilisons des agents pour la programmation .
[30:18] de codage.
[30:18] de codage. Tout tourne autour des objectifs, de
[30:18] .
[30:18] . Tout est axé sur les objectifs, l'arrêt et
[30:20] Tout tourne autour des objectifs, de
[30:20] Tout tourne autour des objectifs, de l'arrêt et des critères de vérification
[30:20] Tout est axé sur les objectifs, l'arrêt et
[30:20] Tout est axé sur les objectifs, l'arrêt et les critères de vérification que nous établissons dans
[30:23] les critères de vérification que nous établissons dans
[30:23] les critères de vérification que nous établissons dans outils.
[30:23] l'arrêt et des critères de vérification
[30:23] l'arrêt et des critères de vérification dans les harnais.
[30:25] outils.
[30:25] outils. Je voudrais commencer par une histoire simple&nbsp;:
[30:25] dans les harnais.
[30:25] dans les harnais. Je veux commencer par une histoire
[30:26] Je veux commencer par une histoire
[30:26] Je veux commencer par une histoire simple : supposons que je veuille créer
[30:27] Je voudrais commencer par une histoire simple&nbsp;:
[30:27] Je voudrais commencer par une histoire simple&nbsp;: Disons que je veux créer un Android-
[30:28] simple : supposons que je veuille créer
[30:28] simple : supposons que je veuille créer une application Android.
[30:29] Disons que je veux créer un Android-
[30:29] Disons que je veux créer un Android- ajout.
[30:30] ajout.
[30:30] ajout. Je souhaite utiliser le modèle de programmation
[30:31] une application Android.
[30:31] une application Android. Je veux utiliser un modèle de codage
[30:32] Je veux utiliser un modèle de codage
[30:32] Je veux utiliser un modèle de codage pour le faire.
[30:32] Je souhaite utiliser le modèle de programmation
[30:32] Je souhaite utiliser le modèle de programmation pour faire cela. Vous pouvez dire : «
[30:33] pour le faire.
[30:33] pour le faire. Vous pourriez dire : hé, vous savez quoi
[30:34] pour faire cela. Vous pouvez dire : «
[30:34] pour faire cela. Vous pouvez dire : « Hé, tu sais quoi ? Utilise celui-ci.
[30:36] Vous pourriez dire : hé, vous savez quoi
[30:36] Vous pourriez dire : hé, vous savez quoi ? Utilisez ce dernier plan. Chaque
[30:37] Hé, tu sais quoi ? Utilise celui-ci.
[30:37] Hé, tu sais quoi ? Utilise celui-ci. plan". Chaque outil a une fonction
[30:37] ? Utilisez ce dernier plan. Chaque
[30:38] ? Utilisez ce dernier plan. Chaque harnais dispose d'une fonctionnalité de
[30:39] harnais dispose d'une fonctionnalité de
[30:39] plan". Chaque outil a une fonction
[30:39] harnais dispose d'une fonctionnalité de planification.
[30:39] plan". Chaque outil a une fonction planification.
[30:40] planification.
[30:40] planification. Vous devriez profiter de ce plan et
[30:41] planification.
[30:41] planification. Vous devriez utiliser ce plan et
[30:42] Vous devriez utiliser ce plan et
[30:42] Vous devriez utiliser ce plan et construire de cette façon. Très bien.
[30:42] Vous devriez profiter de ce plan et
[30:42] Vous devriez profiter de ce plan et Construisez en fonction de cela. Bien.
[30:45] Construisez en fonction de cela. Bien.
[30:45] Construisez en fonction de cela. Bien. Je vais élaborer un plan, mais vous savez ce qui se passe
[30:45] construire de cette façon. Très bien.
[30:45] construire de cette façon. Très bien. Je vais établir un plan, mais savez-vous
[30:47] Je vais établir un plan, mais savez-vous
[30:47] Je vais établir un plan, mais savez-vous ce qui va se passer ?
[30:48] Je vais élaborer un plan, mais vous savez ce qui se passe
[30:48] Je vais élaborer un plan, mais vous savez ce qui se passe ?
[30:48] ce qui va se passer ?
[30:48] ce qui va se passer ? Ce qui arrive toujours, c'est que vous
[30:49] ?
[30:49] ? Ça se passe toujours comme ça : vous commencez
[30:50] Ce qui arrive toujours, c'est que vous
[30:50] Ce qui arrive toujours, c'est que vous commencez à construire ce premier plan
[30:51] Ça se passe toujours comme ça : vous commencez
[30:51] Ça se passe toujours comme ça : vous commencez Élaborez ce premier plan, puis celui-ci.
[30:52] commencez à construire ce premier plan
[30:52] commencez à construire ce premier plan et là, vous vous dites : mince, je n'y
[30:53] Élaborez ce premier plan, puis celui-ci.
[30:53] Élaborez ce premier plan, puis celui-ci. : "Oh non, je n'y avais pas pensé." Oh
[30:54] et là, vous vous dites : mince, je n'y
[30:54] et là, vous vous dites : mince, je n'y avais pas pensé. Oh là là, on a un bug.
[30:55] : "Oh non, je n'y avais pas pensé." Oh
[30:55] : "Oh non, je n'y avais pas pensé." Oh Bon, on a trouvé un bug. je
[30:57] Bon, on a trouvé un bug. je
[30:57] Bon, on a trouvé un bug. je nous avons rencontré un problème que nous n'avions pas
[30:57] avais pas pensé. Oh là là, on a un bug.
[30:57] avais pas pensé. Oh là là, on a un bug. J'ai rencontré un problème auquel on ne
[30:59] J'ai rencontré un problème auquel on ne
[30:59] J'ai rencontré un problème auquel on ne s'attendait pas.
[30:59] nous avons rencontré un problème que nous n'avions pas
[30:59] nous avons rencontré un problème que nous n'avions pas prédit. Et c'est bien là le problème.
[31:00] s'attendait pas.
[31:00] s'attendait pas. Et voici le problème avec les plans.
[31:01] prédit. Et c'est bien là le problème.
[31:01] prédit. Et c'est bien là le problème. plans.
[31:02] Et voici le problème avec les plans.
[31:02] Et voici le problème avec les plans. Tout le monde a un plan jusqu'à ce qu'il
[31:02] plans.
[31:02] plans. Tout le monde a un plan jusqu'à ce qu'il soit touché.
[31:04] Tout le monde a un plan jusqu'à ce qu'il
[31:04] Tout le monde a un plan jusqu'à ce qu'il se prenne un coup de poing en pleine
[31:05] Tout le monde a un plan jusqu'à ce qu'il soit touché.
[31:05] Tout le monde a un plan jusqu'à ce qu'il soit touché. en plein visage.
[31:05] se prenne un coup de poing en pleine
[31:05] se prenne un coup de poing en pleine figure.
[31:06] en plein visage.
[31:06] en plein visage. Il en va de même pour la programmation. Allons-y
[31:07] figure.
[31:07] figure. C'est pareil pour le codage. Voyons
[31:09] Il en va de même pour la programmation. Allons-y
[31:09] Il en va de même pour la programmation. Allons-y Parlons de la façon de gérer la situation lorsque
[31:09] C'est pareil pour le codage. Voyons
[31:09] C'est pareil pour le codage. Voyons comment gérer la situation quand le plan
[31:11] Parlons de la façon de gérer la situation lorsque
[31:11] Parlons de la façon de gérer la situation lorsque Le plan ne se déroule pas comme prévu. L'un des
[31:11] comment gérer la situation quand le plan
[31:11] comment gérer la situation quand le plan échoue.
[31:12] échoue.
[31:12] échoue. Une solution serait : hé, vous savez
[31:13] Le plan ne se déroule pas comme prévu. L'un des
[31:13] Le plan ne se déroule pas comme prévu. L'un des des façons — c'est : « Hé, tu sais quoi ? »
[31:15] Une solution serait : hé, vous savez
[31:15] Une solution serait : hé, vous savez quoi ? Je développe une application
[31:16] des façons — c'est : « Hé, tu sais quoi ? »
[31:16] des façons — c'est : « Hé, tu sais quoi ? » Je suis en train de créer une application Android, mais j'ai
[31:17] quoi ? Je développe une application
[31:17] quoi ? Je développe une application Android, mais j'ai déjà une excellente
[31:18] Je suis en train de créer une application Android, mais j'ai
[31:18] Je suis en train de créer une application Android, mais j'ai Il existe déjà une excellente application iOS.
[31:19] Android, mais j'ai déjà une excellente
[31:19] Android, mais j'ai déjà une excellente application iOS.
[31:21] Il existe déjà une excellente application iOS.
[31:21] Il existe déjà une excellente application iOS. Pourquoi ne pas utiliser l'application iOS pour
[31:21] application iOS.
[31:21] application iOS. Pourquoi ne pas utiliser l'application
[31:23] Pourquoi ne pas utiliser l'application iOS pour
[31:23] Pourquoi ne pas utiliser l'application iOS pour Aide pour l'application Android Direct&nbsp;? Pour
[31:24] Pourquoi ne pas utiliser l'application
[31:24] Pourquoi ne pas utiliser l'application iOS pour guider l'application Android ?
[31:26] Aide pour l'application Android Direct&nbsp;? Pour
[31:26] Aide pour l'application Android Direct&nbsp;? Pour Ils ont tous les deux la même chose
[31:26] iOS pour guider l'application Android ?
[31:26] iOS pour guider l'application Android ? Parce qu'elles ont toutes deux le même
[31:27] Ils ont tous les deux la même chose
[31:27] Ils ont tous les deux la même chose chemin personnalisé. Il existe un comportement similaire,
[31:27] Parce qu'elles ont toutes deux le même
[31:27] Parce qu'elles ont toutes deux le même flux utilisateur. Il y a des
[31:29] flux utilisateur. Il y a des
[31:29] flux utilisateur. Il y a des comportements similaires que nous
[31:30] chemin personnalisé. Il existe un comportement similaire,
[31:30] chemin personnalisé. Il existe un comportement similaire, que nous voulons recréer.
[31:30] comportements similaires que nous
[31:30] comportements similaires que nous voulons reproduire.
[31:33] voulons reproduire.
[31:33] voulons reproduire. Cela utiliserait une technique appelée
[31:36] Cela utiliserait une technique appelée
[31:36] Cela utiliserait une technique appelée vérification, où l'application Android
[31:36] Cela vous permettra d'utiliser la technique
[31:36] Cela vous permettra d'utiliser la technique vérifie où l'application Android pourra
[31:38] vérifie où l'application Android pourra
[31:38] vérifie où l'application Android pourra voir : « Hé, c'est ce à quoi je m'attendais, mais… »
[31:38] vérification, où l'application Android
[31:38] vérification, où l'application Android pourrait voir : hé, c'est ce qui était
[31:40] voir : « Hé, c'est ce à quoi je m'attendais, mais… »
[31:40] voir : « Hé, c'est ce à quoi je m'attendais, mais… » Comparons cela à quoi
[31:41] pourrait voir : hé, c'est ce qui était
[31:41] pourrait voir : hé, c'est ce qui était attendu, comparons avec ce qui se passe
[31:42] Comparons cela à quoi
[31:42] Comparons cela à quoi Cela se produit réellement sous iOS.
[31:44] attendu, comparons avec ce qui se passe
[31:44] attendu, comparons avec ce qui se passe sur iOS.
[31:45] sur iOS.
[31:45] sur iOS. Cela nous aide à identifier les
[31:46] Cela se produit réellement sous iOS.
[31:46] Cela se produit réellement sous iOS. Cela permet de comprendre ce que
[31:47] Cela nous aide à identifier les
[31:47] Cela nous aide à identifier les différences et à savoir comment procéder
[31:48] Cela permet de comprendre ce que
[31:48] Cela permet de comprendre ce que les différences et la manière dont nous devrions procéder.
[31:50] différences et à savoir comment procéder
[31:50] différences et à savoir comment procéder .
[31:51] les différences et la manière dont nous devrions procéder.
[31:51] les différences et la manière dont nous devrions procéder. Cette vérification est une étape importante.
[31:51] .
[31:51] . Cette vérification est une étape
[31:53] Cette vérification est une étape
[31:53] Cette vérification est une étape importante.
[31:54] importante.
[31:54] importante. Et si vous travaillez avec ces modèles,
[31:55] Cette vérification est une étape importante.
[31:55] Cette vérification est une étape importante. Et si vous travaillez avec ces modèles, vous
[31:57] Et si vous travaillez avec ces modèles,
[31:57] Et si vous travaillez avec ces modèles, vous devez comprendre cela.
[31:57] Et si vous travaillez avec ces modèles, vous
[31:57] Et si vous travaillez avec ces modèles, vous Il faut comprendre cela.
[31:59] vous devez comprendre cela.
[31:59] vous devez comprendre cela. La vérification vous donne un signal.
[32:00] Il faut comprendre cela.
[32:00] Il faut comprendre cela. La vérification vous donne un signal. Tu toujours
[32:02] La vérification vous donne un signal.
[32:02] La vérification vous donne un signal. Vous devriez toujours penser à des
[32:02] La vérification vous donne un signal. Tu toujours
[32:02] La vérification vous donne un signal. Tu toujours devrait réfléchir aux tâches qui peuvent être
[32:04] Vous devriez toujours penser à des
[32:04] Vous devriez toujours penser à des tâches vérifiables lorsque vous
[32:05] devrait réfléchir aux tâches qui peuvent être
[32:05] devrait réfléchir aux tâches qui peuvent être Vérifiez lorsque vous effectuez le travail. Ici
[32:06] tâches vérifiables lorsque vous
[32:06] tâches vérifiables lorsque vous travaillez. C'est pourquoi nous sommes
[32:07] Vérifiez lorsque vous effectuez le travail. Ici
[32:07] Vérifiez lorsque vous effectuez le travail. Ici Pourquoi sommes-nous si doués en programmation ? Parce que
[32:08] travaillez. C'est pourquoi nous sommes
[32:08] travaillez. C'est pourquoi nous sommes si performants en codage, car le codage
[32:09] Pourquoi sommes-nous si doués en programmation ? Parce que
[32:09] Pourquoi sommes-nous si doués en programmation ? Parce que Le codage est vérifiable. Tu peux
[32:10] si performants en codage, car le codage
[32:10] si performants en codage, car le codage est vérifiable. Vous pouvez voir :
[32:11] Le codage est vérifiable. Tu peux
[32:11] Le codage est vérifiable. Tu peux Voir : le code a-t-il compilé ? Ou
[32:12] est vérifiable. Vous pouvez voir :
[32:12] est vérifiable. Vous pouvez voir : est-ce que ça a compilé ? Est-ce que ça
[32:13] Voir : le code a-t-il compilé ? Ou
[32:13] Voir : le code a-t-il compilé ? Ou Est-ce que cela fonctionne correctement ? A-t-il réussi le test ?
[32:13] est-ce que ça a compilé ? Est-ce que ça
[32:13] est-ce que ça a compilé ? Est-ce que ça a fonctionné correctement ? Est-ce que
[32:15] a fonctionné correctement ? Est-ce que
[32:15] a fonctionné correctement ? Est-ce que ça a passé les tests ? Tout cela
[32:16] Est-ce que cela fonctionne correctement ? A-t-il réussi le test ?
[32:16] Est-ce que cela fonctionne correctement ? A-t-il réussi le test ? -cas ? Tout cela contribue à vérifier
[32:17] ça a passé les tests ? Tout cela
[32:17] ça a passé les tests ? Tout cela contribue à la vérifiabilité.
[32:18] -cas ? Tout cela contribue à vérifier
[32:18] -cas ? Tout cela contribue à vérifier résultats.
[32:20] contribue à la vérifiabilité.
[32:20] contribue à la vérifiabilité. De la même manière, ces modèles
[32:22] De la même manière, ces modèles
[32:22] De la même manière, ces modèles surpassent désormais d'autres domaines
[32:23] De même, ces modèles conquièrent désormais d'autres
[32:23] De même, ces modèles conquièrent désormais d'autres des domaines comme les mathématiques, parce que
[32:24] surpassent désormais d'autres domaines
[32:24] surpassent désormais d'autres domaines comme les mathématiques, grâce à des
[32:25] des domaines comme les mathématiques, parce que
[32:25] des domaines comme les mathématiques, parce que utiliser les techniques Lean pour
[32:26] comme les mathématiques, grâce à des
[32:26] comme les mathématiques, grâce à des techniques comme Lean pour construire
[32:27] utiliser les techniques Lean pour
[32:27] utiliser les techniques Lean pour Création de vérificateurs.
[32:28] techniques comme Lean pour construire
[32:28] techniques comme Lean pour construire des vérificateurs.
[32:30] Création de vérificateurs.
[32:30] Création de vérificateurs. Et lorsque ces modèles ont des vérificateurs, oh,
[32:30] des vérificateurs.
[32:30] des vérificateurs. Et quand ces modèles ont des
[32:32] Et quand ces modèles ont des
[32:32] Et quand ces modèles ont des vérificateurs, ils peuvent accomplir
[32:32] Et lorsque ces modèles ont des vérificateurs, oh,
[32:32] Et lorsque ces modèles ont des vérificateurs, oh, Ils peuvent faire tellement de choses.
[32:33] vérificateurs, ils peuvent accomplir
[32:33] vérificateurs, ils peuvent accomplir tellement de choses.
[32:35] Ils peuvent faire tellement de choses.
[32:35] Ils peuvent faire tellement de choses. Et c'est là que la présence d'un tel élément extérieur se fait sentir.
[32:36] tellement de choses.
[32:36] tellement de choses. C'est là qu'avoir cet objectif externe
[32:38] Et c'est là que la présence d'un tel élément extérieur se fait sentir.
[32:38] Et c'est là que la présence d'un tel élément extérieur se fait sentir. objectifs
[32:39] objectifs
[32:39] objectifs peut aider le modèle à comprendre : « Oh, je
[32:42] peut aider le modèle à comprendre : « Oh, je
[32:42] peut aider le modèle à comprendre : « Oh, je «Je sais ce que je veux accomplir.» Maintenant je peux
[32:42] peut aider le modèle à se dire : oh, je
[32:42] peut aider le modèle à se dire : oh, je sais où je veux arriver.
[32:44] sais où je veux arriver.
[32:44] sais où je veux arriver. Maintenant je peux passer un peu de
[32:44] «Je sais ce que je veux accomplir.» Maintenant je peux
[32:44] «Je sais ce que je veux accomplir.» Maintenant je peux Prenez le temps de réfléchir à
[32:45] Maintenant je peux passer un peu de
[32:45] Maintenant je peux passer un peu de temps à réfléchir à la meilleure façon
[32:46] Prenez le temps de réfléchir à
[32:46] Prenez le temps de réfléchir à la meilleure façon de le faire parce que maintenant je
[32:47] temps à réfléchir à la meilleure façon
[32:47] temps à réfléchir à la meilleure façon de faire, car je peux vérifier si j'ai
[32:48] la meilleure façon de le faire parce que maintenant je
[32:48] la meilleure façon de le faire parce que maintenant je Puis-je vérifier si j'ai terminé ?
[32:49] de faire, car je peux vérifier si j'ai
[32:49] de faire, car je peux vérifier si j'ai atteint l'objectif ou non.
[32:50] Puis-je vérifier si j'ai terminé ?
[32:50] Puis-je vérifier si j'ai terminé ? tâche ou pas ?
[32:51] atteint l'objectif ou non.
[32:51] atteint l'objectif ou non. C'est là que vous devez vous assurer
[32:52] tâche ou pas ?
[32:52] tâche ou pas ? Voici où vous devez vous assurer que
[32:53] C'est là que vous devez vous assurer
[32:53] C'est là que vous devez vous assurer d'utiliser des fonctionnalités comme les
[32:54] Voici où vous devez vous assurer que
[32:54] Voici où vous devez vous assurer que Utilisez les éléments suivants dans votre système
[32:55] d'utiliser des fonctionnalités comme les
[32:56] d'utiliser des fonctionnalités comme les objectifs dans votre environnement de
[32:56] Utilisez les éléments suivants dans votre système
[32:56] Utilisez les éléments suivants dans votre système fonctions comme objectifs.
[32:58] objectifs dans votre environnement de
[32:58] objectifs dans votre environnement de test.
[32:59] fonctions comme objectifs.
[32:59] fonctions comme objectifs. Vous n'êtes pas obligé de le signaler au programme à chaque fois.
[32:59] test.
[32:59] test. Vous ne devriez pas avoir à dicter
[33:01] Vous ne devriez pas avoir à dicter
[33:01] Vous ne devriez pas avoir à dicter chaque étape à suivre.
[33:01] Vous n'êtes pas obligé de le signaler au programme à chaque fois.
[33:01] Vous n'êtes pas obligé de le signaler au programme à chaque fois. étape de son travail. C'était l'année dernière.
[33:03] chaque étape à suivre.
[33:03] chaque étape à suivre. Ça, c'était l'année dernière.
[33:04] étape de son travail. C'était l'année dernière.
[33:04] étape de son travail. C'était l'année dernière. Voici le codage pour 2025. Aujourd'hui, vous
[33:04] Ça, c'était l'année dernière.
[33:04] Ça, c'était l'année dernière. C'était la programmation de 2025.
[33:07] C'était la programmation de 2025.
[33:07] C'était la programmation de 2025. Aujourd'hui, vous travaillez avec des
[33:08] Voici le codage pour 2025. Aujourd'hui, vous
[33:08] Voici le codage pour 2025. Aujourd'hui, vous Concentrez-vous sur les résultats. Vous pariez
[33:09] Aujourd'hui, vous travaillez avec des
[33:09] Aujourd'hui, vous travaillez avec des résultats.
[33:10] résultats.
[33:10] résultats. Vous lui donnez un objectif. Vous lui
[33:10] Concentrez-vous sur les résultats. Vous pariez
[33:10] Concentrez-vous sur les résultats. Vous pariez l'objectif devant elle. Vous lui montrez où
[33:11] Vous lui donnez un objectif. Vous lui
[33:11] Vous lui donnez un objectif. Vous lui indiquez la direction que vous voulez
[33:12] l'objectif devant elle. Vous lui montrez où
[33:12] l'objectif devant elle. Vous lui montrez où Je souhaite diriger votre modèle.
[33:13] indiquez la direction que vous voulez
[33:13] indiquez la direction que vous voulez donner à votre modèle.
[33:14] Je souhaite diriger votre modèle.
[33:14] Je souhaite diriger votre modèle. Et voilà le truc. Ces objectifs, la manière, dans
[33:15] donner à votre modèle.
[33:15] donner à votre modèle. Et voici le point important.
[33:16] Et voici le point important.
[33:16] Et voici le point important. Ces objectifs, et la façon dont nous
[33:17] Et voilà le truc. Ces objectifs, la manière, dans
[33:17] Et voilà le truc. Ces objectifs, la manière, dans ce que nous faisons, peut être mis en œuvre sur
[33:18] Ces objectifs, et la façon dont nous
[33:18] Ces objectifs, et la façon dont nous procédons, peuvent être gérés à
[33:19] procédons, peuvent être gérés à
[33:19] procédons, peuvent être gérés à différents niveaux.
[33:19] ce que nous faisons, peut être mis en œuvre sur
[33:19] ce que nous faisons, peut être mis en œuvre sur différents niveaux.
[33:20] différents niveaux.
[33:21] différents niveaux. Par exemple, vous avez des points
[33:21] différents niveaux.
[33:21] différents niveaux. Par exemple, vous avez des points d'accroche dans votre système.
[33:22] Par exemple, vous avez des points
[33:22] Par exemple, vous avez des points d'ancrage dans votre système pour
[33:23] Par exemple, vous avez des points d'accroche dans votre système.
[33:23] Par exemple, vous avez des points d'accroche dans votre système. où vous pouvez exécuter ceci
[33:24] d'ancrage dans votre système pour
[33:24] d'ancrage dans votre système pour exécuter cette logique déterministe à
[33:25] où vous pouvez exécuter ceci
[33:25] où vous pouvez exécuter ceci logique déterministe en diverses définitions
[33:27] exécuter cette logique déterministe à
[33:27] exécuter cette logique déterministe à des moments précis.
[33:27] logique déterministe en diverses définitions
[33:27] logique déterministe en diverses définitions moments.
[33:29] moments.
[33:29] moments. Vous pouvez donc exécuter ceci, par exemple, à
[33:29] des moments précis.
[33:29] des moments précis. Vous pouvez donc déclencher cela avant
[33:31] Vous pouvez donc exécuter ceci, par exemple, à
[33:31] Vous pouvez donc exécuter ceci, par exemple, à opération de l'outil, après celle-ci ou
[33:31] Vous pouvez donc déclencher cela avant
[33:31] Vous pouvez donc déclencher cela avant l'outil, après l'outil, ou après la
[33:33] l'outil, après l'outil, ou après la
[33:33] l'outil, après l'outil, ou après la vérification.
[33:33] opération de l'outil, après celle-ci ou
[33:33] opération de l'outil, après celle-ci ou après inspection.
[33:35] après inspection.
[33:35] après inspection. L'objectif est de tirer profit de
[33:36] vérification.
[33:36] vérification. L'objectif est de tirer profit de tout
[33:38] L'objectif est de tirer profit de tout
[33:38] L'objectif est de tirer profit de tout cela.
[33:38] L'objectif est de tirer profit de
[33:38] L'objectif est de tirer profit de Tout cela.
[33:39] Tout cela.
[33:39] Tout cela. Et puis, une dernière chose pour commencer
[33:39] cela.
[33:39] cela. En cours de route, une autre chose à
[33:41] En cours de route, une autre chose à
[33:41] En cours de route, une autre chose à mettre en place est la conservation de
[33:41] Et puis, une dernière chose pour commencer
[33:41] Et puis, une dernière chose pour commencer Il s'agit de rassembler des preuves.
[33:43] mettre en place est la conservation de
[33:43] mettre en place est la conservation de preuves.
[33:44] Il s'agit de rassembler des preuves.
[33:44] Il s'agit de rassembler des preuves. Vous devez vous assurer que vos agents
[33:44] preuves.
[33:44] preuves. Vous voulez vous assurer que vos agents
[33:46] Vous devez vous assurer que vos agents
[33:46] Vous devez vous assurer que vos agents Le codage vous indique exactement quoi
[33:46] Vous voulez vous assurer que vos agents
[33:46] Vous voulez vous assurer que vos agents de codage vous indiquent précisément ce
[33:48] Le codage vous indique exactement quoi
[33:48] Le codage vous indique exactement quoi Ils vont le faire. Une merveilleuse façon
[33:48] de codage vous indiquent précisément ce
[33:48] de codage vous indiquent précisément ce qu'ils comptent faire. Un excellent
[33:49] qu'ils comptent faire. Un excellent
[33:49] qu'ils comptent faire. Un excellent moyen d'y parvenir, car nous, humains,
[33:50] Ils vont le faire. Une merveilleuse façon
[33:50] Ils vont le faire. Une merveilleuse façon pour le faire parce que nous, le peuple,
[33:51] moyen d'y parvenir, car nous, humains,
[33:51] moyen d'y parvenir, car nous, humains, percevons visuellement les choses, ce
[33:51] pour le faire parce que nous, le peuple,
[33:51] pour le faire parce que nous, le peuple, Nous percevons le monde visuellement — ce sont des instantanés vivants.
[33:52] percevons visuellement les choses, ce
[33:52] percevons visuellement les choses, ce sont les captures d'écran en direct.
[33:53] Nous percevons le monde visuellement — ce sont des instantanés vivants.
[33:53] Nous percevons le monde visuellement — ce sont des instantanés vivants. interface. Utilisez des choses comme
[33:54] sont les captures d'écran en direct.
[33:54] sont les captures d'écran en direct. Utilisez des outils comme Playwright.
[33:56] interface. Utilisez des choses comme
[33:56] interface. Utilisez des choses comme Dramaturge. Laissez-le vous montrer la vidéo.
[33:56] Utilisez des outils comme Playwright.
[33:56] Utilisez des outils comme Playwright. Demandez-lui de vous montrer la vidéo de
[33:58] Dramaturge. Laissez-le vous montrer la vidéo.
[33:58] Dramaturge. Laissez-le vous montrer la vidéo. comment il a fait. Quelqu'un peut
[33:58] Demandez-lui de vous montrer la vidéo de
[33:58] Demandez-lui de vous montrer la vidéo de sa procédure.
[33:59] sa procédure.
[33:59] sa procédure. Quelqu'un pourrait se demander : «
[34:00] comment il a fait. Quelqu'un peut
[34:00] comment il a fait. Quelqu'un peut Demander : eh bien, pourquoi ferais-je cela ? ET
[34:01] Quelqu'un pourrait se demander : «
[34:01] Quelqu'un pourrait se demander : « Pourquoi devrais-je faire ça ? » Voici
[34:03] Demander : eh bien, pourquoi ferais-je cela ? ET
[34:03] Demander : eh bien, pourquoi ferais-je cela ? ET Voici la réponse courte. Les mannequins sont des menteuses.
[34:03] Pourquoi devrais-je faire ça ? » Voici
[34:03] Pourquoi devrais-je faire ça ? » Voici la réponse courte. Les modèles sont des
[34:05] la réponse courte. Les modèles sont des
[34:05] la réponse courte. Les modèles sont des menteurs.
[34:05] Voici la réponse courte. Les mannequins sont des menteuses.
[34:05] Voici la réponse courte. Les mannequins sont des menteuses. Ils vous diront que les tests unitaires
[34:06] menteurs.
[34:06] menteurs. Ils vous diront que les tests unitaires
[34:07] Ils vous diront que les tests unitaires
[34:07] Ils vous diront que les tests unitaires sont passés. Ils modifieront les tests
[34:08] Ils vous diront que les tests unitaires
[34:08] Ils vous diront que les tests unitaires passé. Ils vont modifier les tests unitaires
[34:09] sont passés. Ils modifieront les tests
[34:09] sont passés. Ils modifieront les tests unitaires pour qu'ils soient validés.
[34:10] passé. Ils vont modifier les tests unitaires
[34:10] passé. Ils vont modifier les tests unitaires pour qu'ils passent. Disponibilité
[34:12] pour qu'ils passent. Disponibilité
[34:12] pour qu'ils passent. Disponibilité un outil externe, tel qu'une interface
[34:12] unitaires pour qu'ils soient validés.
[34:12] unitaires pour qu'ils soient validés. Avoir un élément externe comme une
[34:14] Avoir un élément externe comme une
[34:14] Avoir un élément externe comme une interface utilisateur est le meilleur
[34:14] un outil externe, tel qu'une interface
[34:14] un outil externe, tel qu'une interface l'utilisateur, c'est la meilleure façon
[34:15] interface utilisateur est le meilleur
[34:15] interface utilisateur est le meilleur moyen de vérifier qu'il a réellement
[34:15] l'utilisateur, c'est la meilleure façon
[34:16] l'utilisateur, c'est la meilleure façon assurez-vous qu'ils l'ont réellement fait.
[34:17] moyen de vérifier qu'il a réellement
[34:17] moyen de vérifier qu'il a réellement accompli la tâche sans tricher.
[34:17] assurez-vous qu'ils l'ont réellement fait.
[34:17] assurez-vous qu'ils l'ont réellement fait. des tâches, pas seulement de la triche.
[34:19] des tâches, pas seulement de la triche.
[34:19] des tâches, pas seulement de la triche. Je suis désolé de vous l'annoncer.
[34:19] accompli la tâche sans tricher.
[34:19] accompli la tâche sans tricher. Désolé de vous apprendre ça.
[34:21] Je suis désolé de vous l'annoncer.
[34:21] Je suis désolé de vous l'annoncer. Nous en arrivons donc au cinquième point.
[34:22] Désolé de vous apprendre ça.
[34:22] Désolé de vous apprendre ça. Cela nous amène à l'atelier cinq, qui
[34:23] Nous en arrivons donc au cinquième point.
[34:23] Nous en arrivons donc au cinquième point. séminaire où nous utilisons
[34:24] Cela nous amène à l'atelier cinq, qui
[34:24] Cela nous amène à l'atelier cinq, qui utilise une vérification pour passer de
[34:25] séminaire où nous utilisons
[34:25] séminaire où nous utilisons vérification lors du passage de Pydantic
[34:26] utilise une vérification pour passer de
[34:26] utilise une vérification pour passer de Pydantic 1 à Pydantic 2.
[34:28] vérification lors du passage de Pydantic
[34:28] vérification lors du passage de Pydantic un à Pydantic deux.
[34:31] un à Pydantic deux.
[34:31] un à Pydantic deux. Nous voyons comment le vérificateur aide à
[34:33] Nous voyons comment le vérificateur aide à
[34:33] Nous voyons comment le vérificateur aide à le processus lorsque les tests unitaires sont réussis,
[34:33] On voit comment un vérificateur aide à
[34:33] On voit comment un vérificateur aide à progresser : les tests passent, mais le
[34:35] le processus lorsque les tests unitaires sont réussis,
[34:35] le processus lorsque les tests unitaires sont réussis, mais cela permet de révéler ce que nous
[34:36] progresser : les tests passent, mais le
[34:36] progresser : les tests passent, mais le vérificateur détecte ce qu'on a manqué,
[34:38] mais cela permet de révéler ce que nous
[34:38] mais cela permet de révéler ce que nous «&nbsp;raté&nbsp;», demande l’agent. «&nbsp;Quoi exactement&nbsp;?&nbsp;»
[34:39] vérificateur détecte ce qu'on a manqué,
[34:39] vérificateur détecte ce qu'on a manqué, indique à l'agent quoi changer et permet
[34:40] «&nbsp;raté&nbsp;», demande l’agent. «&nbsp;Quoi exactement&nbsp;?&nbsp;»
[34:40] «&nbsp;raté&nbsp;», demande l’agent. «&nbsp;Quoi exactement&nbsp;?&nbsp;» changement, et contribue à améliorer le résultat
[34:42] indique à l'agent quoi changer et permet
[34:42] indique à l'agent quoi changer et permet l'amélioration.
[34:42] changement, et contribue à améliorer le résultat
[34:42] changement, et contribue à améliorer le résultat .
[34:44] .
[34:44] . Pour vous fournir des preuves supplémentaires et
[34:45] l'amélioration.
[34:45] l'amélioration. Pour vous donner une preuve
[34:46] Pour vous donner une preuve
[34:46] Pour vous donner une preuve supplémentaire et nourrir votre
[34:46] Pour vous fournir des preuves supplémentaires et
[34:46] Pour vous fournir des preuves supplémentaires et aider à comprendre cette vérification,
[34:47] supplémentaire et nourrir votre
[34:47] supplémentaire et nourrir votre réflexion sur cette vérification,
[34:48] aider à comprendre cette vérification,
[34:48] aider à comprendre cette vérification, Regardez ce qu'a fait Karpaty.
[34:48] réflexion sur cette vérification,
[34:48] réflexion sur cette vérification, regardez ce qu'a fait Karpathy.
[34:50] Regardez ce qu'a fait Karpaty.
[34:50] Regardez ce qu'a fait Karpaty. Karpatiy a créé sa propre recherche automobile.
[34:50] regardez ce qu'a fait Karpathy.
[34:50] regardez ce qu'a fait Karpathy. Karpathy a créé sa recherche automatique
[34:52] Karpathy a créé sa recherche automatique
[34:52] Karpathy a créé sa recherche automatique .
[34:53] .
[34:53] . L'idée de la recherche automatique était
[34:53] Karpatiy a créé sa propre recherche automobile.
[34:53] Karpatiy a créé sa propre recherche automobile. L'idée d'auto-recherche était cyclique,
[34:55] L'idée de la recherche automatique était
[34:55] L'idée de la recherche automatique était une boucle où le modèle ne cessait de
[34:55] L'idée d'auto-recherche était cyclique,
[34:55] L'idée d'auto-recherche était cyclique, où le modèle s'améliorait constamment. Il
[34:57] une boucle où le modèle ne cessait de
[34:57] une boucle où le modèle ne cessait de s'améliorer. Il s'agissait de construire
[34:58] où le modèle s'améliorait constamment. Il
[34:58] où le modèle s'améliorait constamment. Il La tâche consistait à créer le plus rapide
[34:59] s'améliorer. Il s'agissait de construire
[34:59] s'améliorer. Il s'agissait de construire le modèle de type BERT GPT le plus
[35:00] La tâche consistait à créer le plus rapide
[35:00] La tâche consistait à créer le plus rapide des modèles comme BERT ou GPT. Mais
[35:01] le modèle de type BERT GPT le plus
[35:01] le modèle de type BERT GPT le plus rapide possible.
[35:03] des modèles comme BERT ou GPT. Mais
[35:03] des modèles comme BERT ou GPT. Mais parce qu'elle pouvait vérifier
[35:03] rapide possible.
[35:03] rapide possible. Mais comme il était capable de vérifier
[35:05] parce qu'elle pouvait vérifier
[35:05] parce qu'elle pouvait vérifier Elle-même, ayant cela comme critère, elle pouvait
[35:05] Mais comme il était capable de vérifier
[35:05] Mais comme il était capable de vérifier ses résultats et d'utiliser cela comme
[35:07] ses résultats et d'utiliser cela comme
[35:07] ses résultats et d'utiliser cela comme critère, il a pu essayer en continu des
[35:07] Elle-même, ayant cela comme critère, elle pouvait
[35:07] Elle-même, ayant cela comme critère, elle pouvait menant constamment des expériences,
[35:08] menant constamment des expériences,
[35:08] menant constamment des expériences, appliquer de nouvelles techniques et devenir
[35:08] critère, il a pu essayer en continu des
[35:08] critère, il a pu essayer en continu des expériences et des techniques pour
[35:10] expériences et des techniques pour
[35:10] expériences et des techniques pour s'améliorer sans cesse.
[35:10] appliquer de nouvelles techniques et devenir
[35:10] appliquer de nouvelles techniques et devenir de mieux en mieux. Si tu veux
[35:12] s'améliorer sans cesse.
[35:12] s'améliorer sans cesse. Si vous voulez tracer un graphique comme
[35:12] de mieux en mieux. Si tu veux
[35:12] de mieux en mieux. Si tu veux construire un tel graphique, et nous le faisons tous
[35:13] Si vous voulez tracer un graphique comme
[35:13] Si vous voulez tracer un graphique comme celui-ci, et nous le voulons tous,
[35:14] construire un tel graphique, et nous le faisons tous
[35:14] construire un tel graphique, et nous le faisons tous Nous le voulons, n'est-ce pas ? Quand tu t'en vas tout simplement
[35:14] celui-ci, et nous le voulons tous,
[35:14] celui-ci, et nous le voulons tous, n'est-ce pas ? Où vous pouvez simplement
[35:16] Nous le voulons, n'est-ce pas ? Quand tu t'en vas tout simplement
[35:16] Nous le voulons, n'est-ce pas ? Quand tu t'en vas tout simplement Va-t'en, mêle-toi de tes affaires, dors.
[35:16] n'est-ce pas ? Où vous pouvez simplement
[35:16] n'est-ce pas ? Où vous pouvez simplement partir, sortir, dormir la nuit pendant
[35:17] partir, sortir, dormir la nuit pendant
[35:17] partir, sortir, dormir la nuit pendant que les agents travaillent et
[35:18] Va-t'en, mêle-toi de tes affaires, dors.
[35:18] Va-t'en, mêle-toi de tes affaires, dors. la nuit, pendant que les agents travaillent et deviennent
[35:19] que les agents travaillent et
[35:19] que les agents travaillent et s'améliorent, vous devez avoir quelque
[35:19] la nuit, pendant que les agents travaillent et deviennent
[35:19] la nuit, pendant que les agents travaillent et deviennent De mieux en mieux, vous devez avoir quelque chose
[35:21] s'améliorent, vous devez avoir quelque
[35:21] s'améliorent, vous devez avoir quelque chose de vérifiable. Il vous faut du
[35:21] De mieux en mieux, vous devez avoir quelque chose
[35:21] De mieux en mieux, vous devez avoir quelque chose Sous réserve de vérification. Vous avez besoin de quelque chose.
[35:23] chose de vérifiable. Il vous faut du
[35:23] chose de vérifiable. Il vous faut du concret, comme la latence, la durée,
[35:23] Sous réserve de vérification. Vous avez besoin de quelque chose.
[35:23] Sous réserve de vérification. Vous avez besoin de quelque chose. spécifique, par exemple, un délai ou
[35:25] concret, comme la latence, la durée,
[35:25] concret, comme la latence, la durée, quelque chose que les modèles peuvent
[35:25] spécifique, par exemple, un délai ou
[35:25] spécifique, par exemple, un délai ou temps passé pour que les modèles puissent
[35:27] temps passé pour que les modèles puissent
[35:27] temps passé pour que les modèles puissent Allez en profondeur et utilisez-le comme ceci
[35:28] quelque chose que les modèles peuvent
[35:28] quelque chose que les modèles peuvent exploiter pour pouvoir l'utiliser ainsi
[35:30] Allez en profondeur et utilisez-le comme ceci
[35:30] Allez en profondeur et utilisez-le comme ceci . Donc,
[35:30] exploiter pour pouvoir l'utiliser ainsi
[35:30] exploiter pour pouvoir l'utiliser ainsi . Maintenant,
[35:32] . Donc,
[35:32] . Donc, Ce rapport contient suffisamment d'informations,
[35:34] Ce rapport contient suffisamment d'informations,
[35:34] Ce rapport contient suffisamment d'informations, Je ne peux donc pas tout couvrir, mais
[35:35] cet exposé contient assez d'informations
[35:35] cet exposé contient assez d'informations pour que je ne puisse pas tout couvrir,
[35:36] Je ne peux donc pas tout couvrir, mais
[35:36] Je ne peux donc pas tout couvrir, mais N'oubliez pas, lorsque vous faites cela, d'être
[35:36] pour que je ne puisse pas tout couvrir,
[35:36] pour que je ne puisse pas tout couvrir, mais n'oubliez pas, quand vous faites
[35:38] N'oubliez pas, lorsque vous faites cela, d'être
[35:38] N'oubliez pas, lorsque vous faites cela, d'être Veuillez fixer des limites. Ces agents
[35:38] mais n'oubliez pas, quand vous faites
[35:38] mais n'oubliez pas, quand vous faites cela, fixez des limites, bon sang. Ces
[35:40] Veuillez fixer des limites. Ces agents
[35:40] Veuillez fixer des limites. Ces agents peuvent devenir incontrôlables, ils
[35:40] cela, fixez des limites, bon sang. Ces
[35:40] cela, fixez des limites, bon sang. Ces agents vont se déchaîner, ils vont
[35:41] peuvent devenir incontrôlables, ils
[35:41] peuvent devenir incontrôlables, ils deviendra ingérable. Assurez-vous que
[35:41] agents vont se déchaîner, ils vont
[35:41] agents vont se déchaîner, ils vont devenir fous. Assurez-vous de bien
[35:43] devenir fous. Assurez-vous de bien
[35:43] devenir fous. Assurez-vous de bien cadrer les choses, utilisez des bacs à
[35:43] deviendra ingérable. Assurez-vous que
[35:43] deviendra ingérable. Assurez-vous que vous avez tracé des limites, utilisez
[35:44] vous avez tracé des limites, utilisez
[35:44] vous avez tracé des limites, utilisez environnements de test, serveurs proxy, et bien d'autres choses encore.
[35:45] cadrer les choses, utilisez des bacs à
[35:45] cadrer les choses, utilisez des bacs à sable, des proxys, plein de choses dans
[35:46] environnements de test, serveurs proxy, et bien d'autres choses encore.
[35:46] environnements de test, serveurs proxy, et bien d'autres choses encore. un autre dans cet esprit. Et maintenant, l'histoire
[35:47] sable, des proxys, plein de choses dans
[35:47] sable, des proxys, plein de choses dans ce genre.
[35:48] ce genre.
[35:48] ce genre. L'histoire de l'application Android, je
[35:48] un autre dans cet esprit. Et maintenant, l'histoire
[35:48] un autre dans cet esprit. Et maintenant, l'histoire à propos de l'application Android que j'ai empruntée à
[35:49] L'histoire de l'application Android, je
[35:49] L'histoire de l'application Android, je l'ai piquée à Cursor, ils en ont parlé
[35:49] à propos de l'application Android que j'ai empruntée à
[35:49] à propos de l'application Android que j'ai empruntée à Cursor, ils en ont parlé dans leur
[35:50] l'ai piquée à Cursor, ils en ont parlé
[35:50] l'ai piquée à Cursor, ils en ont parlé dans leur récente intervention.
[35:51] Cursor, ils en ont parlé dans leur
[35:51] Cursor, ils en ont parlé dans leur performances récentes. Voilà comment ils sont
[35:53] dans leur récente intervention.
[35:53] dans leur récente intervention. C'est comme ça qu'ils ont construit leur
[35:53] performances récentes. Voilà comment ils sont
[35:53] performances récentes. Voilà comment ils sont Nous avons créé votre application Android. Il
[35:54] C'est comme ça qu'ils ont construit leur
[35:54] C'est comme ça qu'ils ont construit leur application Android. Ça a pris 44 jours
[35:55] Nous avons créé votre application Android. Il
[35:55] Nous avons créé votre application Android. Il Ça a pris 44 jours, n'est-ce pas ? Tu peux
[35:55] application Android. Ça a pris 44 jours
[35:55] application Android. Ça a pris 44 jours , n'est-ce pas ? Vous pouvez voir un
[35:57] Ça a pris 44 jours, n'est-ce pas ? Tu peux
[35:57] , n'est-ce pas ? Vous pouvez voir un
[35:57] Ça a pris 44 jours, n'est-ce pas ? Tu peux voir un millier de demandes de fusion, mais
[35:57] , n'est-ce pas ? Vous pouvez voir un millier de pull requests, mais c'est
[35:59] millier de pull requests, mais c'est
[35:59] millier de pull requests, mais c'est cette vérification qui leur a permis de
[35:59] voir un millier de demandes de fusion, mais
[35:59] voir un millier de demandes de fusion, mais C'est ce type de vérification qui leur a permis de faire cela.
[36:01] cette vérification qui leur a permis de
[36:01] cette vérification qui leur a permis de faire ça. J'aime vraiment cette histoire
[36:01] C'est ce type de vérification qui leur a permis de faire cela.
[36:01] C'est ce type de vérification qui leur a permis de faire cela. faire. Et j'aime beaucoup celui-ci.
[36:03] faire ça. J'aime vraiment cette histoire
[36:03] faire ça. J'aime vraiment cette histoire car c'est l'approche moderne aujourd'hui
[36:03] faire. Et j'aime beaucoup celui-ci.
[36:03] faire. Et j'aime beaucoup celui-ci. l'histoire, car c'est une approche moderne.
[36:06] car c'est l'approche moderne aujourd'hui
[36:06] car c'est l'approche moderne aujourd'hui .
[36:06] l'histoire, car c'est une approche moderne.
[36:06] l'histoire, car c'est une approche moderne. Nous leur donnons les résultats souhaités, disons-nous,
[36:06] .
[36:06] . On donne des résultats, on définit ce
[36:08] Nous leur donnons les résultats souhaités, disons-nous,
[36:08] Nous leur donnons les résultats souhaités, disons-nous, Que devrait-il se passer ? Nous fixons des objectifs, nous sommes plus
[36:09] On donne des résultats, on définit ce
[36:09] On donne des résultats, on définit ce qui doit arriver, on fixe des objectifs
[36:10] Que devrait-il se passer ? Nous fixons des objectifs, nous sommes plus
[36:10] Que devrait-il se passer ? Nous fixons des objectifs, nous sommes plus Nous ne leur fournissons pas de procédure étape par étape. Ces agents
[36:11] qui doit arriver, on fixe des objectifs
[36:11] qui doit arriver, on fixe des objectifs , on ne donne plus le processus. Ces
[36:12] , on ne donne plus le processus. Ces
[36:12] , on ne donne plus le processus. Ces agents sont de bien meilleurs codeurs
[36:13] Nous ne leur fournissons pas de procédure étape par étape. Ces agents
[36:13] Nous ne leur fournissons pas de procédure étape par étape. Ces agents —des programmeurs bien meilleurs que vous.
[36:14] agents sont de bien meilleurs codeurs
[36:14] agents sont de bien meilleurs codeurs que vous.
[36:15] —des programmeurs bien meilleurs que vous.
[36:15] —des programmeurs bien meilleurs que vous. Dites-leur simplement où vous voulez aller.
[36:15] que vous.
[36:15] que vous. Dites-leur simplement où vous voulez
[36:17] Dites-leur simplement où vous voulez
[36:17] Dites-leur simplement où vous voulez aller comme ça.
[36:17] Dites-leur simplement où vous voulez aller.
[36:17] Dites-leur simplement où vous voulez aller. .
[36:22] Très bien.
[36:22] Très bien. La prochaine étape que nous allons
[36:23] D'ACCORD.
[36:23] D'ACCORD. La prochaine chose que nous allons examiner est
[36:24] La prochaine étape que nous allons
[36:24] La prochaine étape que nous allons aborder, ce sont les multi-agents.
[36:25] La prochaine chose que nous allons examiner est
[36:25] La prochaine chose que nous allons examiner est multiagents.
[36:28] multiagents.
[36:28] aborder, ce sont les multi-agents.
[36:28] multiagents. Le terme « multi-agences » peut avoir plusieurs significations.
[36:28] aborder, ce sont les multi-agents. Maintenant, les multi-agents peuvent
[36:29] Maintenant, les multi-agents peuvent
[36:29] Maintenant, les multi-agents peuvent signifier beaucoup de choses.
[36:30] Le terme « multi-agences » peut avoir plusieurs significations.
[36:30] Le terme « multi-agences » peut avoir plusieurs significations. des choses.
[36:31] des choses.
[36:31] des choses. Je pense qu'il existe deux manières générales.
[36:32] signifier beaucoup de choses.
[36:32] signifier beaucoup de choses. Je pense qu'il y a deux manières
[36:33] Je pense qu'il existe deux manières générales.
[36:33] Je pense qu'il existe deux manières générales. pensée multi-agents : le premier est
[36:33] Je pense qu'il y a deux manières
[36:33] Je pense qu'il y a deux manières courantes d'envisager les multi-agents,
[36:34] courantes d'envisager les multi-agents,
[36:34] courantes d'envisager les multi-agents, la première est que j'ai une grosse
[36:35] pensée multi-agents : le premier est
[36:35] pensée multi-agents : le premier est quand j'ai une tâche importante. Disons,
[36:36] la première est que j'ai une grosse
[36:36] la première est que j'ai une grosse tâche.
[36:37] tâche.
[36:37] tâche. Disons que je dois déblayer un stade, si
[36:38] quand j'ai une tâche importante. Disons,
[36:38] quand j'ai une tâche importante. Disons, Je dois vider le stade, et si
[36:40] Disons que je dois déblayer un stade, si
[36:40] Disons que je dois déblayer un stade, si j'ajoute plus de monde, je peux
[36:40] Je dois vider le stade, et si
[36:40] Je dois vider le stade, et si Je vais simplement impliquer davantage de personnes, je peux le faire.
[36:41] j'ajoute plus de monde, je peux
[36:41] j'ajoute plus de monde, je peux essentiellement paralléliser tout ça,
[36:43] Je vais simplement impliquer davantage de personnes, je peux le faire.
[36:43] Je vais simplement impliquer davantage de personnes, je peux le faire. paralléliser, n'est-ce pas ? Si j'augmente
[36:44] essentiellement paralléliser tout ça,
[36:44] essentiellement paralléliser tout ça, non ? Si je passe de 10 à 100 personnes
[36:45] paralléliser, n'est-ce pas ? Si j'augmente
[36:45] paralléliser, n'est-ce pas ? Si j'augmente nombre de personnes de 10 à 100 pour
[36:46] non ? Si je passe de 10 à 100 personnes
[36:46] non ? Si je passe de 10 à 100 personnes pour déblayer le stade, j'irai 10 fois
[36:46] nombre de personnes de 10 à 100 pour
[36:46] nombre de personnes de 10 à 100 pour Vidange du stade, je le ferai à 10h
[36:48] pour déblayer le stade, j'irai 10 fois
[36:48] pour déblayer le stade, j'irai 10 fois plus vite.
[36:48] Vidange du stade, je le ferai à 10h
[36:48] Vidange du stade, je le ferai à 10h fois plus rapide. C'est l'une des façons dont nous
[36:49] plus vite.
[36:49] plus vite. C'est une façon dont on pense souvent
[36:50] fois plus rapide. C'est l'une des façons dont nous
[36:50] fois plus rapide. C'est l'une des façons dont nous nous pensons souvent aux multi-agents et autres.
[36:51] C'est une façon dont on pense souvent
[36:51] C'est une façon dont on pense souvent aux multi-agents et au type de travail
[36:52] aux multi-agents et au type de travail
[36:52] aux multi-agents et au type de travail associé.
[36:53] nous pensons souvent aux multi-agents et autres.
[36:53] nous pensons souvent aux multi-agents et autres. type de travail.
[36:54] associé.
[36:54] associé. L'autre façon dont je vois les choses,
[36:54] type de travail.
[36:54] type de travail. Une autre façon consiste à ce que les experts, lorsqu'ils sont
[36:56] L'autre façon dont je vois les choses,
[36:56] L'autre façon dont je vois les choses, c'est comme des experts, où j'ai
[36:57] Une autre façon consiste à ce que les experts, lorsqu'ils sont
[36:57] Une autre façon consiste à ce que les experts, lorsqu'ils sont J'ai plusieurs spécialistes.
[36:58] c'est comme des experts, où j'ai
[36:58] c'est comme des experts, où j'ai plusieurs experts.
[36:59] J'ai plusieurs spécialistes.
[36:59] J'ai plusieurs spécialistes. Et si je confie le travail à chacun d'eux
[37:00] plusieurs experts.
[37:00] plusieurs experts. Et si je délègue le travail à chacun de
[37:01] Et si je confie le travail à chacun d'eux
[37:01] Et si je confie le travail à chacun d'eux experts, je peux utiliser leurs
[37:01] Et si je délègue le travail à chacun de
[37:02] Et si je délègue le travail à chacun de ces experts, je peux tirer profit de
[37:03] ces experts, je peux tirer profit de
[37:03] ces experts, je peux tirer profit de leur compétence.
[37:03] experts, je peux utiliser leurs
[37:03] experts, je peux utiliser leurs hautement qualifié. Donc, pour moi, c'est
[37:05] leur compétence.
[37:05] leur compétence. C'est donc typiquement pour moi les deux
[37:06] hautement qualifié. Donc, pour moi, c'est
[37:06] hautement qualifié. Donc, pour moi, c'est généralement deux approches différentes
[37:06] C'est donc typiquement pour moi les deux
[37:06] C'est donc typiquement pour moi les deux manières différentes d'envisager le
[37:07] généralement deux approches différentes
[37:07] généralement deux approches différentes multi-agences. Si nous regardons
[37:08] manières différentes d'envisager le
[37:08] manières différentes d'envisager le multi-agent. Maintenant, si nous
[37:09] multi-agences. Si nous regardons
[37:09] multi-agences. Si nous regardons Dans ce secteur, vous verrez que de telles entreprises
[37:10] multi-agent. Maintenant, si nous
[37:10] multi-agent. Maintenant, si nous regardons l'industrie, vous verrez que
[37:11] regardons l'industrie, vous verrez que
[37:11] regardons l'industrie, vous verrez que des gens comme Anthropic adorent ça. Ils
[37:12] Dans ce secteur, vous verrez que de telles entreprises
[37:12] Dans ce secteur, vous verrez que de telles entreprises J'adore Anthropic, tout simplement.
[37:13] J'adore Anthropic, tout simplement.
[37:13] J'adore Anthropic, tout simplement. Ils parlent sans cesse de
[37:14] des gens comme Anthropic adorent ça. Ils
[37:14] des gens comme Anthropic adorent ça. Ils parleront sans fin de l'utilisation des
[37:15] Ils parlent sans cesse de
[37:15] Ils parlent sans cesse de l'utilisation d'approches multi-agents et
[37:15] parleront sans fin de l'utilisation des
[37:15] parleront sans fin de l'utilisation des approches multi-agents pour vous pousser
[37:16] l'utilisation d'approches multi-agents et
[37:16] l'utilisation d'approches multi-agents et vous inciter à le faire. Il s'agit d'une publication dans
[37:17] approches multi-agents pour vous pousser
[37:17] approches multi-agents pour vous pousser dans cette voie. C'est un article de
[37:18] vous inciter à le faire. Il s'agit d'une publication dans
[37:18] vous inciter à le faire. Il s'agit d'une publication dans blog, probablement vieux d'un an, et dans
[37:18] dans cette voie. C'est un article de
[37:18] dans cette voie. C'est un article de blog qui date probablement d'il y a un
[37:20] blog qui date probablement d'il y a un
[37:20] blog qui date probablement d'il y a un an, et dans ce cas, c'était très logique
[37:20] blog, probablement vieux d'un an, et dans
[37:20] blog, probablement vieux d'un an, et dans Dans ce cas précis, cela paraissait tout à fait logique. Toi
[37:21] an, et dans ce cas, c'était très logique
[37:22] an, et dans ce cas, c'était très logique . Vous faites de la recherche.
[37:22] Dans ce cas précis, cela paraissait tout à fait logique. Toi
[37:22] Dans ce cas précis, cela paraissait tout à fait logique. Toi Vous effectuez des recherches.
[37:24] . Vous faites de la recherche.
[37:24] . Vous faites de la recherche. Disons qu'un agent recherche les
[37:24] Vous effectuez des recherches.
[37:24] Vous effectuez des recherches. Laissez un agent rechercher des entreprises parmi
[37:26] Disons qu'un agent recherche les
[37:26] Disons qu'un agent recherche les entreprises de A à B, et qu'un autre
[37:27] Laissez un agent rechercher des entreprises parmi
[37:27] Laissez un agent rechercher des entreprises parmi De A à B, et l'autre à l'entreprise, disons,
[37:29] entreprises de A à B, et qu'un autre
[37:29] entreprises de A à B, et qu'un autre recherche de Z à Y. Il est logique de
[37:29] De A à B, et l'autre à l'entreprise, disons,
[37:29] De A à B, et l'autre à l'entreprise, disons, de Z à Y. La répartition de la tâche doit
[37:31] recherche de Z à Y. Il est logique de
[37:31] recherche de Z à Y. Il est logique de diviser la tâche.
[37:32] de Z à Y. La répartition de la tâche doit
[37:32] de Z à Y. La répartition de la tâche doit sens.
[37:33] sens.
[37:33] sens. Vous obtiendrez ainsi de meilleures performances.
[37:33] diviser la tâche.
[37:33] diviser la tâche. On obtient de meilleures performances
[37:35] On obtient de meilleures performances
[37:35] On obtient de meilleures performances ainsi.
[37:37] ainsi.
[37:37] ainsi. Alors, essayons cela. Faisons une
[37:37] Vous obtiendrez ainsi de meilleures performances.
[37:37] Vous obtiendrez ainsi de meilleures performances. Alors, essayons ceci. Dépensons
[37:40] Alors, essayons ceci. Dépensons
[37:40] Alors, essayons ceci. Dépensons expérience. Voici ce que fait ce dernier.
[37:40] Alors, essayons cela. Faisons une
[37:40] Alors, essayons cela. Faisons une expérience. C'est ce que fait le dernier
[37:43] expérience. Voici ce que fait ce dernier.
[37:43] expérience. Voici ce que fait ce dernier. séminaire — il compare les résultats pour
[37:43] expérience. C'est ce que fait le dernier
[37:43] expérience. C'est ce que fait le dernier atelier : il compare une tâche donnée.
[37:45] séminaire — il compare les résultats pour
[37:45] séminaire — il compare les résultats pour une tâche spécifique.
[37:47] une tâche spécifique.
[37:47] une tâche spécifique. Une seule personne doit s'occuper de la tâche.
[37:47] atelier : il compare une tâche donnée.
[37:47] atelier : il compare une tâche donnée. Utilisons un seul agent pour accomplir
[37:49] Une seule personne doit s'occuper de la tâche.
[37:49] Une seule personne doit s'occuper de la tâche. agent, par rapport à l'utilisation de trois
[37:49] Utilisons un seul agent pour accomplir
[37:49] Utilisons un seul agent pour accomplir la tâche, plutôt que trois experts
[37:51] agent, par rapport à l'utilisation de trois
[37:51] agent, par rapport à l'utilisation de trois différents experts se répartissant le travail
[37:51] la tâche, plutôt que trois experts
[37:51] la tâche, plutôt que trois experts différents pour la diviser.
[37:53] différents experts se répartissant le travail
[37:53] différents experts se répartissant le travail .
[37:54] .
[37:54] . Et nous écrivons du code pour cela. Nous sommes en train de régler le problème
[37:55] différents pour la diviser.
[37:55] différents pour la diviser. Nous codons donc cela. Nous parcourons
[37:57] Nous codons donc cela. Nous parcourons
[37:57] Nous codons donc cela. Nous parcourons une tâche assez simple.
[37:57] Et nous écrivons du code pour cela. Nous sommes en train de régler le problème
[37:57] Et nous écrivons du code pour cela. Nous sommes en train de régler le problème une tâche relativement simple. Nous partageons
[37:59] une tâche assez simple.
[37:59] une tâche assez simple. Nous divisons cela en faisant appel à un
[37:59] une tâche relativement simple. Nous partageons
[37:59] une tâche relativement simple. Nous partageons lui : d'une part, un agent accomplit
[38:01] Nous divisons cela en faisant appel à un
[38:01] Nous divisons cela en faisant appel à un seul agent pour résoudre le problème,
[38:02] lui : d'une part, un agent accomplit
[38:02] lui : d'une part, un agent accomplit tout le travail, et d'autre part, nous utilisons
[38:03] seul agent pour résoudre le problème,
[38:03] seul agent pour résoudre le problème, par rapport à l'approche par délégation
[38:04] tout le travail, et d'autre part, nous utilisons
[38:04] tout le travail, et d'autre part, nous utilisons approche avec délégation à des sous-agents.
[38:06] par rapport à l'approche par délégation
[38:06] par rapport à l'approche par délégation à des sous-agents.
[38:08] approche avec délégation à des sous-agents.
[38:08] approche avec délégation à des sous-agents. Je suis sûr que la plupart d'entre vous le pensent.
[38:08] à des sous-agents.
[38:08] à des sous-agents. Je suis sûr que la plupart d'entre vous
[38:10] Je suis sûr que la plupart d'entre vous le pensent.
[38:10] Je suis sûr que la plupart d'entre vous le pensent. sous-agents et systèmes multi-agents — c'est
[38:10] Je suis sûr que la plupart d'entre vous
[38:10] Je suis sûr que la plupart d'entre vous pensent que les sous-agents et les
[38:11] pensent que les sous-agents et les
[38:11] pensent que les sous-agents et les multi-agents sont toujours la meilleure
[38:12] sous-agents et systèmes multi-agents — c'est
[38:12] sous-agents et systèmes multi-agents — c'est C'est toujours le meilleur choix, n'est-ce pas ? Il
[38:13] multi-agents sont toujours la meilleure
[38:13] multi-agents sont toujours la meilleure solution, n'est-ce pas ? C'est ce qu'il
[38:14] C'est toujours le meilleur choix, n'est-ce pas ? Il
[38:14] C'est toujours le meilleur choix, n'est-ce pas ? Il Le truc le plus cool. Cela semble être le plus difficile
[38:14] solution, n'est-ce pas ? C'est ce qu'il
[38:14] solution, n'est-ce pas ? C'est ce qu'il y a de plus génial. Ça a l'air très
[38:16] y a de plus génial. Ça a l'air très
[38:16] y a de plus génial. Ça a l'air très sophistiqué. Mais vous savez quoi ?
[38:16] Le truc le plus cool. Cela semble être le plus difficile
[38:16] Le truc le plus cool. Cela semble être le plus difficile et élégant. Mais vous savez quoi ? Surtout
[38:19] sophistiqué. Mais vous savez quoi ?
[38:19] sophistiqué. Mais vous savez quoi ? Dans la plupart des cas, cet agent
[38:19] et élégant. Mais vous savez quoi ? Surtout
[38:19] et élégant. Mais vous savez quoi ? Surtout Un agent unique fonctionne beaucoup mieux. Toi
[38:20] Dans la plupart des cas, cet agent
[38:20] Dans la plupart des cas, cet agent unique fonctionne bien mieux.
[38:22] Un agent unique fonctionne beaucoup mieux. Toi
[38:22] Un agent unique fonctionne beaucoup mieux. Toi vous voyez que pour ce cas particulier
[38:22] unique fonctionne bien mieux.
[38:22] unique fonctionne bien mieux. Vous pouvez voir ici que pour cette
[38:24] Vous pouvez voir ici que pour cette
[38:24] Vous pouvez voir ici que pour cette tâche particulière, c'était plus rapide
[38:24] vous voyez que pour ce cas particulier
[38:24] vous voyez que pour ce cas particulier Il était plus rapide pour accomplir cette tâche et utilisait
[38:25] tâche particulière, c'était plus rapide
[38:25] tâche particulière, c'était plus rapide et ça utilisait moins de jetons.
[38:26] Il était plus rapide pour accomplir cette tâche et utilisait
[38:26] Il était plus rapide pour accomplir cette tâche et utilisait moins de jetons.
[38:28] moins de jetons.
[38:28] moins de jetons. Et vous pourriez penser : « D'accord, Rod, tu
[38:28] et ça utilisait moins de jetons.
[38:28] et ça utilisait moins de jetons. Et vous pourriez vous dire, okay Rod, tu
[38:30] Et vous pourriez penser : « D'accord, Rod, tu
[38:30] Et vous pourriez penser : « D'accord, Rod, tu « Je viens d'inventer cet exemple. » « Tu viens de
[38:30] Et vous pourriez vous dire, okay Rod, tu
[38:30] Et vous pourriez vous dire, okay Rod, tu as inventé cet exemple. Tu détestes
[38:32] « Je viens d'inventer cet exemple. » « Tu viens de
[38:32] « Je viens d'inventer cet exemple. » « Tu viens de «Vous détestez les laboratoires.» Eh bien, si vous
[38:33] as inventé cet exemple. Tu détestes
[38:33] as inventé cet exemple. Tu détestes juste les labs.
[38:34] juste les labs.
[38:34] juste les labs. Eh bien, si vous regardez d'autres
[38:35] «Vous détestez les laboratoires.» Eh bien, si vous
[38:35] «Vous détestez les laboratoires.» Eh bien, si vous Consultez d'autres études, puis
[38:36] Eh bien, si vous regardez d'autres
[38:36] Eh bien, si vous regardez d'autres recherches, vous commencez à voir que
[38:37] Consultez d'autres études, puis
[38:37] Consultez d'autres études, puis vous verrez que les systèmes multi-agents
[38:38] recherches, vous commencez à voir que
[38:38] recherches, vous commencez à voir que les systèmes multi-agents ne
[38:39] vous verrez que les systèmes multi-agents
[38:39] vous verrez que les systèmes multi-agents ne fonctionnent pas toujours. Regardez ici
[38:39] les systèmes multi-agents ne
[38:39] les systèmes multi-agents ne fonctionnent pas toujours. Regardez le
[38:41] fonctionnent pas toujours. Regardez le
[38:41] fonctionnent pas toujours. Regardez le graphique ici. Vous verrez que parfois
[38:41] ne fonctionnent pas toujours. Regardez ici
[38:41] ne fonctionnent pas toujours. Regardez ici cet horaire. Vous verrez que parfois ils
[38:42] graphique ici. Vous verrez que parfois
[38:42] graphique ici. Vous verrez que parfois ils sont meilleurs, mais parfois
[38:43] cet horaire. Vous verrez que parfois ils
[38:43] cet horaire. Vous verrez que parfois ils mieux, mais parfois en utiliser un
[38:44] ils sont meilleurs, mais parfois
[38:44] ils sont meilleurs, mais parfois l'utilisation d'un seul agent fonctionne
[38:45] mieux, mais parfois en utiliser un
[38:45] mieux, mais parfois en utiliser un L'agent est plus efficace.
[38:45] l'utilisation d'un seul agent fonctionne
[38:45] l'utilisation d'un seul agent fonctionne mieux.
[38:48] L'agent est plus efficace.
[38:48] L'agent est plus efficace. D'accord, mais pourquoi ?
[38:51] D'accord, mais pourquoi ?
[38:51] D'accord, mais pourquoi ? Nous commençons à comprendre cela lorsque nous regardons
[38:51] D'accord, mais pourquoi cela ?
[38:51] D'accord, mais pourquoi cela ? Nous avons quelques pistes en examinant
[38:53] Nous avons quelques pistes en examinant
[38:53] Nous avons quelques pistes en examinant ce genre de chose, où l'on voit que pour
[38:53] Nous commençons à comprendre cela lorsque nous regardons
[38:53] Nous commençons à comprendre cela lorsque nous regardons sur des choses comme ça, où il est clair que pour
[38:55] sur des choses comme ça, où il est clair que pour
[38:55] sur des choses comme ça, où il est clair que pour approche multi-agents pour les agents financiers
[38:56] ce genre de chose, où l'on voit que pour
[38:56] ce genre de chose, où l'on voit que pour l'agent financier, l'approche
[38:57] l'agent financier, l'approche
[38:57] l'agent financier, l'approche multi-agents a mieux fonctionné. Il a pu
[38:58] approche multi-agents pour les agents financiers
[38:58] approche multi-agents pour les agents financiers Cela a mieux fonctionné. Il a pu prendre
[39:00] Cela a mieux fonctionné. Il a pu prendre
[39:00] Cela a mieux fonctionné. Il a pu prendre tâche financière, répartir entre
[39:00] multi-agents a mieux fonctionné. Il a pu
[39:00] multi-agents a mieux fonctionné. Il a pu prendre la tâche financière, la répartir
[39:01] prendre la tâche financière, la répartir
[39:01] prendre la tâche financière, la répartir entre différents agents et obtenir de
[39:02] tâche financière, répartir entre
[39:02] tâche financière, répartir entre Contactez différents agents et obtenez le meilleur
[39:03] entre différents agents et obtenir de
[39:03] entre différents agents et obtenir de meilleures performances.
[39:03] Contactez différents agents et obtenez le meilleur
[39:03] Contactez différents agents et obtenez le meilleur productivité.
[39:05] meilleures performances.
[39:05] meilleures performances. Mais celle sur la planification ici
[39:05] productivité.
[39:05] productivité. Mais la planification a été catastrophique.
[39:07] Mais celle sur la planification ici
[39:07] Mais celle sur la planification ici était médiocre.
[39:07] Mais la planification a été catastrophique.
[39:07] Mais la planification a été catastrophique. L'utilisation d'un seul agent était beaucoup plus courante
[39:08] était médiocre.
[39:08] était médiocre. Avoir un seul agent était bien meilleur
[39:10] Avoir un seul agent était bien meilleur
[39:10] L'utilisation d'un seul agent était beaucoup plus courante
[39:10] Avoir un seul agent était bien meilleur pour ça.
[39:10] L'utilisation d'un seul agent était beaucoup plus courante Idéal pour cela.
[39:12] pour ça.
[39:12] pour ça. J'espère que cela vous éclaire sur ce
[39:12] Idéal pour cela.
[39:12] Idéal pour cela. J'espère que cela vous a aidé à comprendre&nbsp;:
[39:14] J'espère que cela vous éclaire sur ce
[39:14] J'espère que cela vous éclaire sur ce qui peut être facilement divisé,
[39:15] J'espère que cela vous a aidé à comprendre&nbsp;:
[39:15] J'espère que cela vous a aidé à comprendre&nbsp;: Il y a des choses qui peuvent être facilement divisées
[39:16] qui peut être facilement divisé,
[39:16] qui peut être facilement divisé, contrairement à ce qui doit rester
[39:17] Il y a des choses qui peuvent être facilement divisées
[39:17] Il y a des choses qui peuvent être facilement divisées et des choses qu'il vaut mieux garder ensemble parce que
[39:18] contrairement à ce qui doit rester
[39:18] contrairement à ce qui doit rester unifié en raison de la complexité de la
[39:20] et des choses qu'il vaut mieux garder ensemble parce que
[39:20] et des choses qu'il vaut mieux garder ensemble parce que La tâche est difficile.
[39:21] unifié en raison de la complexité de la
[39:21] unifié en raison de la complexité de la tâche. Si vous avez déjà travaillé en
[39:22] La tâche est difficile.
[39:22] La tâche est difficile. Si vous avez déjà travaillé en groupe,
[39:23] tâche. Si vous avez déjà travaillé en
[39:23] tâche. Si vous avez déjà travaillé en groupe, vous savez qu'il y a des coûts
[39:24] Si vous avez déjà travaillé en groupe,
[39:24] Si vous avez déjà travaillé en groupe, vous êtes donc au courant des coûts de coordination,
[39:25] groupe, vous savez qu'il y a des coûts
[39:25] groupe, vous savez qu'il y a des coûts de coordination pour les tâches, surtout
[39:26] vous êtes donc au courant des coûts de coordination,
[39:26] vous êtes donc au courant des coûts de coordination, notamment pour les tâches complexes. Toi
[39:28] de coordination pour les tâches, surtout
[39:28] de coordination pour les tâches, surtout complexes. Vous devez vous assurer que
[39:28] notamment pour les tâches complexes. Toi
[39:28] notamment pour les tâches complexes. Toi vous devez vous assurer que toutes les informations
[39:30] complexes. Vous devez vous assurer que
[39:30] complexes. Vous devez vous assurer que toute l'information circule et vous
[39:30] vous devez vous assurer que toutes les informations
[39:30] vous devez vous assurer que toutes les informations est transmis et vous est renvoyé.
[39:31] toute l'information circule et vous
[39:31] toute l'information circule et vous revient.
[39:33] revient.
[39:33] revient. Et ce que nous voyons sans cesse, c'est
[39:34] est transmis et vous est renvoyé.
[39:34] est transmis et vous est renvoyé. Et nous constatons sans cesse que oui, c'est possible.
[39:35] Et ce que nous voyons sans cesse, c'est
[39:35] Et ce que nous voyons sans cesse, c'est que oui, vous pouvez utiliser des
[39:36] Et nous constatons sans cesse que oui, c'est possible.
[39:36] Et nous constatons sans cesse que oui, c'est possible. utiliser des systèmes multi-agents
[39:37] que oui, vous pouvez utiliser des
[39:37] que oui, vous pouvez utiliser des multi-agents pour effectuer des tâches
[39:38] utiliser des systèmes multi-agents
[39:38] utiliser des systèmes multi-agents pour des tâches et parfois obtenir un peu
[39:39] multi-agents pour effectuer des tâches
[39:39] multi-agents pour effectuer des tâches et obtenir parfois une légère
[39:40] pour des tâches et parfois obtenir un peu
[39:40] pour des tâches et parfois obtenir un peu de meilleurs résultats, mais à vos frais
[39:41] et obtenir parfois une légère
[39:41] et obtenir parfois une légère amélioration, mais vos coûts vont
[39:42] de meilleurs résultats, mais à vos frais
[39:42] de meilleurs résultats, mais à vos frais augmentera considérablement, car maintenant vous
[39:43] amélioration, mais vos coûts vont
[39:43] amélioration, mais vos coûts vont exploser car vous devez maintenant
[39:44] augmentera considérablement, car maintenant vous
[39:44] augmentera considérablement, car maintenant vous il faudra coordonner tout cela
[39:45] exploser car vous devez maintenant
[39:45] exploser car vous devez maintenant coordonner toute cette communication
[39:46] il faudra coordonner tout cela
[39:46] il faudra coordonner tout cela communication entre les agents.
[39:48] coordonner toute cette communication
[39:48] coordonner toute cette communication entre les agents.
[39:49] communication entre les agents.
[39:49] communication entre les agents. Donc, en général, je ne recommande pas souvent.
[39:50] entre les agents.
[39:50] entre les agents. C'est pourquoi, dans la plupart des cas
[39:51] C'est pourquoi, dans la plupart des cas
[39:51] C'est pourquoi, dans la plupart des cas , je recommande souvent de ne pas
[39:52] Donc, en général, je ne recommande pas souvent.
[39:52] Donc, en général, je ne recommande pas souvent. les gens utilisent le multi-agent
[39:53] , je recommande souvent de ne pas
[39:53] , je recommande souvent de ne pas utiliser d'approches multi-agents.
[39:54] les gens utilisent le multi-agent
[39:54] les gens utilisent le multi-agent approches. Commencez par une approche individuelle
[39:54] utiliser d'approches multi-agents.
[39:54] utiliser d'approches multi-agents. Commencez par une approche à agent
[39:56] approches. Commencez par une approche individuelle
[39:56] approches. Commencez par une approche individuelle agent, car cela vous permettra d'obtenir un meilleur
[39:56] Commencez par une approche à agent
[39:56] Commencez par une approche à agent unique, car cela vous donnera un
[39:57] unique, car cela vous donnera un
[39:57] unique, car cela vous donnera un meilleur résultat.
[39:58] agent, car cela vous permettra d'obtenir un meilleur
[39:58] agent, car cela vous permettra d'obtenir un meilleur résultat.
[39:59] résultat.
[39:59] résultat. Donc si nous regardons nos amis
[40:00] meilleur résultat.
[40:00] meilleur résultat. Si l'on regarde du côté de nos amis chez
[40:02] Si l'on regarde du côté de nos amis chez
[40:02] Si l'on regarde du côté de nos amis chez Factory, par exemple, ils suggèrent, et
[40:02] Donc si nous regardons nos amis
[40:02] Donc si nous regardons nos amis Par exemple, ils conseillent, et dans
[40:03] Factory, par exemple, ils suggèrent, et
[40:03] Factory, par exemple, ils suggèrent, et ont même déclaré dans l'une de leurs
[40:04] Par exemple, ils conseillent, et dans
[40:04] Par exemple, ils conseillent, et dans Dans l'un de leurs rapports, ils ont même
[40:05] ont même déclaré dans l'une de leurs
[40:05] ont même déclaré dans l'une de leurs conférences, de ne pas utiliser
[40:06] Dans l'un de leurs rapports, ils ont même
[40:06] Dans l'un de leurs rapports, ils ont même Ils ont dit de ne pas utiliser d'essaims. En retour
[40:07] conférences, de ne pas utiliser
[40:07] conférences, de ne pas utiliser d'essaims.
[40:08] d'essaims.
[40:08] d'essaims. Ils préfèrent plutôt se transmettre les
[40:08] Ils ont dit de ne pas utiliser d'essaims. En retour
[40:08] Ils ont dit de ne pas utiliser d'essaims. En retour ils préfèrent une approche étape par étape
[40:10] Ils préfèrent plutôt se transmettre les
[40:10] Ils préfèrent plutôt se transmettre les tâches les uns aux autres, une par une.
[40:10] ils préfèrent une approche étape par étape
[40:10] ils préfèrent une approche étape par étape se transmettre les tâches. Pour leur
[40:12] tâches les uns aux autres, une par une.
[40:12] tâches les uns aux autres, une par une. Cela fonctionne beaucoup mieux pour eux
[40:13] se transmettre les tâches. Pour leur
[40:13] se transmettre les tâches. Pour leur Cela fonctionne de manière significative pour les tâches de codage
[40:14] Cela fonctionne beaucoup mieux pour eux
[40:14] Cela fonctionne beaucoup mieux pour eux dans leurs tâches de codage.
[40:15] Cela fonctionne de manière significative pour les tâches de codage
[40:15] Cela fonctionne de manière significative pour les tâches de codage mieux.
[40:17] mieux.
[40:17] mieux. Et je sais que nous avons vu des choses impressionnantes
[40:17] dans leurs tâches de codage.
[40:17] dans leurs tâches de codage. Et je sais que nous avons vu des
[40:19] Et je sais que nous avons vu des
[40:19] Et je sais que nous avons vu des résultats étonnants.
[40:19] Et je sais que nous avons vu des choses impressionnantes
[40:19] Et je sais que nous avons vu des choses impressionnantes résultats.
[40:21] résultats.
[40:21] résultats. Eh bien, si vous interrogez les experts d'OpenAI, ils
[40:21] résultats étonnants.
[40:21] résultats étonnants. Eh bien, si vous demandez aux gens
[40:23] Eh bien, si vous demandez aux gens
[40:23] Eh bien, si vous demandez aux gens d'OpenAI, ils diront : « Oui, nous avons
[40:23] Eh bien, si vous interrogez les experts d'OpenAI, ils
[40:23] Eh bien, si vous interrogez les experts d'OpenAI, ils Ils diront : oui, nous avons des essaims. Nous sommes à leur sujet
[40:24] d'OpenAI, ils diront : « Oui, nous avons
[40:24] d'OpenAI, ils diront : « Oui, nous avons les essaims ». Nous en parlons. Ils
[40:26] Ils diront : oui, nous avons des essaims. Nous sommes à leur sujet
[40:26] Ils diront : oui, nous avons des essaims. Nous sommes à leur sujet Nous sommes en train de parler. Ils sont dans Hugging Face et dans
[40:26] les essaims ». Nous en parlons. Ils
[40:26] les essaims ». Nous en parlons. Ils interviennent chez Hugging Face et chez
[40:28] interviennent chez Hugging Face et chez
[40:28] interviennent chez Hugging Face et chez d'autres.
[40:28] Nous sommes en train de parler. Ils sont dans Hugging Face et dans
[40:28] Nous sommes en train de parler. Ils sont dans Hugging Face et dans autres. Mais en réalité, les réalisations que nous
[40:29] d'autres.
[40:29] d'autres. Mais en réalité, les gains et les choses
[40:30] autres. Mais en réalité, les réalisations que nous
[40:30] autres. Mais en réalité, les réalisations que nous nous voyons, ces choses étonnantes, ce n'est pas
[40:31] Mais en réalité, les gains et les choses
[40:31] Mais en réalité, les gains et les choses incroyables que nous observons ne sont
[40:32] nous voyons, ces choses étonnantes, ce n'est pas
[40:32] nous voyons, ces choses étonnantes, ce n'est pas grâce à l'approche utilisant de nombreux
[40:33] incroyables que nous observons ne sont
[40:33] incroyables que nous observons ne sont pas dus à l'approche multi-agents.
[40:35] grâce à l'approche utilisant de nombreux
[40:35] grâce à l'approche utilisant de nombreux agents.
[40:36] agents.
[40:36] agents. Et récemment, nous avons constaté que les laboratoires
[40:36] pas dus à l'approche multi-agents.
[40:36] pas dus à l'approche multi-agents. Dernièrement, nous avons vu les
[40:38] Dernièrement, nous avons vu les
[40:38] Dernièrement, nous avons vu les laboratoires revenir un peu en arrière :
[40:38] Et récemment, nous avons constaté que les laboratoires
[40:38] Et récemment, nous avons constaté que les laboratoires je me suis un peu éloigné de cela quand avant
[40:40] laboratoires revenir un peu en arrière :
[40:40] laboratoires revenir un peu en arrière : juste avant que je prépare cette
[40:41] je me suis un peu éloigné de cela quand avant
[40:41] je me suis un peu éloigné de cela quand avant la façon dont j'ai préparé ce rapport,
[40:42] juste avant que je prépare cette
[40:42] juste avant que je prépare cette intervention, Anthropic a partagé un
[40:43] la façon dont j'ai préparé ce rapport,
[40:43] la façon dont j'ai préparé ce rapport, Anthropic a publié un article où
[40:44] intervention, Anthropic a partagé un
[40:44] intervention, Anthropic a partagé un article disant : « Hé, vous savez quoi ?
[40:45] Anthropic a publié un article où
[40:45] Anthropic a publié un article où a-t-il dit : « Hé, tu sais quoi ? » Nous avons discuté.
[40:46] article disant : « Hé, vous savez quoi ?
[40:46] article disant : « Hé, vous savez quoi ? » « Nous avons parlé de ces approches
[40:47] a-t-il dit : « Hé, tu sais quoi ? » Nous avons discuté.
[40:47] a-t-il dit : « Hé, tu sais quoi ? » Nous avons discuté. à propos de ces approches complexes, où
[40:48] » « Nous avons parlé de ces approches
[40:48] » « Nous avons parlé de ces approches complexes utilisant tous ces outils. » «
[40:49] à propos de ces approches complexes, où
[40:49] à propos de ces approches complexes, où Nous utilisons tout cela. Vous savez quoi?
[40:50] complexes utilisant tous ces outils. » «
[40:50] complexes utilisant tous ces outils. » « Vous savez quoi ? » « Je pense qu'en
[40:52] Nous utilisons tout cela. Vous savez quoi?
[40:52] Nous utilisons tout cela. Vous savez quoi? Je pense qu'on devrait en fait…
[40:52] Vous savez quoi ? » « Je pense qu'en
[40:52] Vous savez quoi ? » « Je pense qu'en fait, nous devrions simplement utiliser
[40:54] Je pense qu'on devrait en fait…
[40:54] Je pense qu'on devrait en fait… utiliser un agent et certains
[40:55] fait, nous devrions simplement utiliser
[40:55] fait, nous devrions simplement utiliser un agent unique avec des compétences, ce
[40:57] utiliser un agent et certains
[40:57] utiliser un agent et certains des compétences, et cela vous permettra d'obtenir de meilleurs résultats.
[40:57] un agent unique avec des compétences, ce
[40:57] un agent unique avec des compétences, ce qui vous donnera de meilleures
[40:58] des compétences, et cela vous permettra d'obtenir de meilleurs résultats.
[40:58] des compétences, et cela vous permettra d'obtenir de meilleurs résultats. productivité. Voici mon conseil général.
[40:59] qui vous donnera de meilleures
[40:59] qui vous donnera de meilleures performances. » C'est mon conseil
[41:00] performances. » C'est mon conseil
[41:00] performances. » C'est mon conseil général pour vous.
[41:01] productivité. Voici mon conseil général.
[41:01] productivité. Voici mon conseil général. pour toi. Je m'attends à ce que le multi-agent
[41:02] général pour vous.
[41:02] général pour vous. À présent, je m'attends à ce que les
[41:03] pour toi. Je m'attends à ce que le multi-agent
[41:03] pour toi. Je m'attends à ce que le multi-agent Les systèmes s'amélioreront, nous apprendrons.
[41:03] À présent, je m'attends à ce que les
[41:03] À présent, je m'attends à ce que les multi-agents s'améliorent, que l'on
[41:05] multi-agents s'améliorent, que l'on
[41:05] multi-agents s'améliorent, que l'on sache mieux entraîner ces modèles et
[41:05] Les systèmes s'amélioreront, nous apprendrons.
[41:05] Les systèmes s'amélioreront, nous apprendrons. entraîner et optimiser ces modèles
[41:07] sache mieux entraîner ces modèles et
[41:07] sache mieux entraîner ces modèles et réduire les coûts de coordination
[41:08] entraîner et optimiser ces modèles
[41:08] entraîner et optimiser ces modèles les coûts de leur coordination. Mais sur
[41:08] réduire les coûts de coordination
[41:08] réduire les coûts de coordination associés.
[41:10] associés.
[41:10] associés. Mais pour aujourd'hui, je dirais que
[41:10] les coûts de leur coordination. Mais sur
[41:10] les coûts de leur coordination. Mais sur Aujourd'hui, je dirais que pour la plupart
[41:12] Mais pour aujourd'hui, je dirais que
[41:12] Mais pour aujourd'hui, je dirais que pour la plupart de vos tâches, commencez
[41:12] Aujourd'hui, je dirais que pour la plupart
[41:12] Aujourd'hui, je dirais que pour la plupart Vos tâches devraient commencer par une
[41:14] pour la plupart de vos tâches, commencez
[41:14] pour la plupart de vos tâches, commencez par cet agent unique.
[41:14] Vos tâches devraient commencer par une
[41:14] Vos tâches devraient commencer par une agent.
[41:15] agent.
[41:15] agent. D'ACCORD. Nous nous portons bien. Allons-y
[41:16] par cet agent unique.
[41:16] par cet agent unique. Très bien.
[41:17] Très bien.
[41:17] Très bien. Nous nous en sortons bien. Synthétisons
[41:18] D'ACCORD. Nous nous portons bien. Allons-y
[41:18] D'ACCORD. Nous nous portons bien. Allons-y Résumons tout cela. Je veux terminer.
[41:19] Nous nous en sortons bien. Synthétisons
[41:19] Nous nous en sortons bien. Synthétisons tout cela. Je voudrais conclure avec
[41:21] Résumons tout cela. Je veux terminer.
[41:21] Résumons tout cela. Je veux terminer. Quelques réflexions sur notre avenir
[41:21] tout cela. Je voudrais conclure avec
[41:21] tout cela. Je voudrais conclure avec quelques réflexions pour la suite.
[41:23] Quelques réflexions sur notre avenir
[41:23] Quelques réflexions sur notre avenir Nous déménageons.
[41:24] quelques réflexions pour la suite.
[41:24] quelques réflexions pour la suite. D'abord, je pense qu'avec les harnais,
[41:25] Nous déménageons.
[41:25] Nous déménageons. Premièrement, je pense que l'un des grands
[41:26] D'abord, je pense qu'avec les harnais,
[41:26] D'abord, je pense qu'avec les harnais, l'un des meilleurs domaines où nous
[41:27] Premièrement, je pense que l'un des grands
[41:27] Premièrement, je pense que l'un des grands Il y a des points à améliorer.
[41:29] l'un des meilleurs domaines où nous
[41:29] l'un des meilleurs domaines où nous pouvons progresser concerne les
[41:29] Il y a des points à améliorer.
[41:29] Il y a des points à améliorer. interfaces utilisateur.
[41:31] pouvons progresser concerne les
[41:31] pouvons progresser concerne les interfaces utilisateur.
[41:32] interfaces utilisateur.
[41:32] interfaces utilisateur. Nous pouvons utiliser des choses comme
[41:33] interfaces utilisateur.
[41:33] interfaces utilisateur. Nous pouvons utiliser des éléments comme
[41:34] Nous pouvons utiliser des éléments comme
[41:34] Nous pouvons utiliser des éléments comme des modèles de décision. C'était un
[41:34] Nous pouvons utiliser des choses comme
[41:34] Nous pouvons utiliser des choses comme modèles de prise de décision. C'était merveilleux.
[41:36] des modèles de décision. C'était un
[41:36] des modèles de décision. C'était un excellent exemple : j'ai vu comment
[41:37] modèles de prise de décision. C'était merveilleux.
[41:37] modèles de prise de décision. C'était merveilleux. Exemple d'utilisation
[41:38] excellent exemple : j'ai vu comment
[41:38] excellent exemple : j'ai vu comment utiliser un modèle de décision pour
[41:39] Exemple d'utilisation
[41:39] Exemple d'utilisation modèle de prise de décision pour faciliter
[41:40] utiliser un modèle de décision pour
[41:40] utiliser un modèle de décision pour intégrer facilement des informations
[41:41] modèle de prise de décision pour faciliter
[41:41] modèle de prise de décision pour faciliter ajouter des informations plus détaillées à la demande,
[41:42] intégrer facilement des informations
[41:42] intégrer facilement des informations plus granulaires dans un prompt ; sinon
[41:44] ajouter des informations plus détaillées à la demande,
[41:44] ajouter des informations plus détaillées à la demande, parce que sinon vous n'auriez pas envie de taper tout ça
[41:44] plus granulaires dans un prompt ; sinon
[41:44] plus granulaires dans un prompt ; sinon , vous ne voudriez pas tout taper
[41:45] , vous ne voudriez pas tout taper
[41:45] , vous ne voudriez pas tout taper manuellement, mais si nous facilitons la
[41:46] parce que sinon vous n'auriez pas envie de taper tout ça
[41:46] parce que sinon vous n'auriez pas envie de taper tout ça manuellement, mais si nous pouvions le simplifier,
[41:48] manuellement, mais si nous facilitons la
[41:48] manuellement, mais si nous facilitons la tâche, nous pouvons améliorer ces
[41:48] manuellement, mais si nous pouvions le simplifier,
[41:48] manuellement, mais si nous pouvions le simplifier, nous améliorerions les interfaces, et nous tous
[41:49] tâche, nous pouvons améliorer ces
[41:49] tâche, nous pouvons améliorer ces interfaces. Nous avons tous vu le
[41:50] nous améliorerions les interfaces, et nous tous
[41:50] nous améliorerions les interfaces, et nous tous a vu la transition, par exemple, de Claude
[41:51] interfaces. Nous avons tous vu le
[41:51] interfaces. Nous avons tous vu le passage, par exemple, de Claude Code. Du
[41:52] a vu la transition, par exemple, de Claude
[41:52] a vu la transition, par exemple, de Claude Code. Le terminal, où se trouvent aujourd'hui de nombreuses personnes.
[41:53] passage, par exemple, de Claude Code. Du
[41:53] passage, par exemple, de Claude Code. Du terminal vers les applications basées
[41:54] Code. Le terminal, où se trouvent aujourd'hui de nombreuses personnes.
[41:54] Code. Le terminal, où se trouvent aujourd'hui de nombreuses personnes. utiliser des applications basées sur
[41:55] terminal vers les applications basées
[41:55] terminal vers les applications basées sur une interface graphique que beaucoup
[41:56] sur une interface graphique que beaucoup
[41:56] sur une interface graphique que beaucoup utilisent désormais.
[41:56] utiliser des applications basées sur
[41:56] utiliser des applications basées sur interface graphique.
[41:58] utilisent désormais.
[41:58] utilisent désormais. Je crois donc qu'une expérience
[41:59] interface graphique.
[41:59] interface graphique. Je crois donc que le développement d'une société plus riche
[42:00] Je crois donc qu'une expérience
[42:00] Je crois donc qu'une expérience utilisateur plus riche va continuer à se
[42:00] Je crois donc que le développement d'une société plus riche
[42:00] Je crois donc que le développement d'une société plus riche L'interface restera opérationnelle, et cela nous sera utile.
[42:02] utilisateur plus riche va continuer à se
[42:02] utilisateur plus riche va continuer à se développer, ce qui nous aidera à tirer
[42:03] L'interface restera opérationnelle, et cela nous sera utile.
[42:03] L'interface restera opérationnelle, et cela nous sera utile. utiliser plus efficacement ces modèles dans
[42:04] développer, ce qui nous aidera à tirer
[42:04] développer, ce qui nous aidera à tirer le meilleur parti de ces modèles
[42:05] utiliser plus efficacement ces modèles dans
[42:05] utiliser plus efficacement ces modèles dans notre travail commun.
[42:05] le meilleur parti de ces modèles
[42:05] le meilleur parti de ces modèles lorsqu'ils travaillent avec nous.
[42:12] Autre nouveauté : j'ai créé cette vidéo à propos de
[42:12] Autre nouveauté : j'ai créé cette vidéo à propos de L'IA pour expliquer comment nous sommes passés de
[42:12] Autre évolution : j'ai créé cette vidéo
[42:12] Autre évolution : j'ai créé cette vidéo IA pour expliquer comment nous sommes
[42:14] L'IA pour expliquer comment nous sommes passés de
[42:14] L'IA pour expliquer comment nous sommes passés de fournir aux modèles des outils et
[42:14] IA pour expliquer comment nous sommes
[42:14] IA pour expliquer comment nous sommes passés de l'offre d'outils spécifiques
[42:16] fournir aux modèles des outils et
[42:16] fournir aux modèles des outils et des méthodes spécifiques pour accomplir des tâches
[42:17] passés de l'offre d'outils spécifiques
[42:17] passés de l'offre d'outils spécifiques aux modèles, à des modèles capables
[42:18] des méthodes spécifiques pour accomplir des tâches
[42:18] des méthodes spécifiques pour accomplir des tâches que les modèles peuvent évoluer.
[42:19] aux modèles, à des modèles capables
[42:19] aux modèles, à des modèles capables d'évoluer aujourd'hui.
[42:21] que les modèles peuvent évoluer.
[42:21] que les modèles peuvent évoluer. Ils peuvent créer leurs propres outils
[42:21] d'évoluer aujourd'hui.
[42:21] d'évoluer aujourd'hui. Ils peuvent créer leurs propres outils
[42:24] Ils peuvent créer leurs propres outils
[42:24] Ils peuvent créer leurs propres outils pour leurs tâches.
[42:24] Ils peuvent créer leurs propres outils
[42:24] Ils peuvent créer leurs propres outils pour vos tâches.
[42:26] pour leurs tâches.
[42:26] pour leurs tâches. C'est à cela que ressemblera l'avenir.
[42:31] Voici à quoi ressemblera l'avenir.
[42:31] Voici à quoi ressemblera l'avenir. Voici un exemple de la manière dont cela évoluera.
[42:31] C'est à cela que ressemblera l'avenir.
[42:31] C'est à cela que ressemblera l'avenir. Un exemple de la façon dont ces modèles
[42:33] Un exemple de la façon dont ces modèles
[42:33] Un exemple de la façon dont ces modèles vont évoluer était cette présentation
[42:33] Voici un exemple de la manière dont cela évoluera.
[42:33] Voici un exemple de la manière dont cela évoluera. d'après un rapport que nous avons vu&nbsp;:
[42:35] vont évoluer était cette présentation
[42:35] vont évoluer était cette présentation que nous avons vue : l'agent « harness »
[42:36] d'après un rapport que nous avons vu&nbsp;:
[42:36] d'après un rapport que nous avons vu&nbsp;: L'agent de sécurité est-il mort ? Très provocateur
[42:37] que nous avons vue : l'agent « harness »
[42:37] que nous avons vue : l'agent « harness » est-il mort ? Titre très provocateur.
[42:38] L'agent de sécurité est-il mort ? Très provocateur
[42:38] L'agent de sécurité est-il mort ? Très provocateur nom. Comme indiqué également dans le rapport
[42:39] est-il mort ? Titre très provocateur.
[42:39] est-il mort ? Titre très provocateur. Comme l'indique aussi la présentation,
[42:41] nom. Comme indiqué également dans le rapport
[42:41] nom. Comme indiqué également dans le rapport , il est loin d'être mort. Il y a de nombreuses raisons.
[42:41] Comme l'indique aussi la présentation,
[42:41] Comme l'indique aussi la présentation, il est loin d'être mort. Il y a plein de
[42:42] il est loin d'être mort. Il y a plein de
[42:42] il est loin d'être mort. Il y a plein de raisons pour lesquelles nous avons
[42:43] , il est loin d'être mort. Il y a de nombreuses raisons.
[42:43] , il est loin d'être mort. Il y a de nombreuses raisons. , pourquoi avons-nous besoin de sangles, même
[42:44] raisons pour lesquelles nous avons
[42:44] raisons pour lesquelles nous avons besoin de « harnesses » , même si nous
[42:45] , pourquoi avons-nous besoin de sangles, même
[42:45] , pourquoi avons-nous besoin de sangles, même si nous parlons de la façon dont ils
[42:45] besoin de « harnesses » , même si nous
[42:45] besoin de « harnesses » , même si nous parlerons de leur évolution.
[42:46] si nous parlons de la façon dont ils
[42:46] si nous parlons de la façon dont ils sont en développement.
[42:48] sont en développement.
[42:48] sont en développement. Vous devez comprendre s'il y a eu quelque chose
[42:48] parlerons de leur évolution.
[42:48] parlerons de leur évolution. Vous avez besoin de savoir si quelque
[42:49] Vous avez besoin de savoir si quelque
[42:49] Vous avez besoin de savoir si quelque chose a été fait ou non, n'est-ce pas ?
[42:50] Vous devez comprendre s'il y a eu quelque chose
[42:50] Vous devez comprendre s'il y a eu quelque chose Fait ou pas ? Vous avez besoin d'un moyen
[42:51] chose a été fait ou non, n'est-ce pas ?
[42:51] chose a été fait ou non, n'est-ce pas ? Vous avez besoin d'un moyen de
[42:52] Fait ou pas ? Vous avez besoin d'un moyen
[42:52] Fait ou pas ? Vous avez besoin d'un moyen structurer ces modèles pour
[42:52] Vous avez besoin d'un moyen de
[42:52] Vous avez besoin d'un moyen de structurer ces modèles pour vous assurer
[42:53] structurer ces modèles pour
[42:53] structurer ces modèles pour assurez-vous qu'ils ne jouent que des rôles
[42:54] structurer ces modèles pour vous assurer
[42:54] structurer ces modèles pour vous assurer qu'ils n'effectuent que des tâches
[42:55] assurez-vous qu'ils ne jouent que des rôles
[42:55] assurez-vous qu'ils ne jouent que des rôles travaux autorisés, limitant ces éléments
[42:55] qu'ils n'effectuent que des tâches
[42:55] qu'ils n'effectuent que des tâches autorisées, en limitant leurs actions.
[42:57] travaux autorisés, limitant ces éléments
[42:57] travaux autorisés, limitant ces éléments .
[42:58] autorisées, en limitant leurs actions.
[42:58] autorisées, en limitant leurs actions. Mais je veux revenir sur cette idée de «
[42:58] .
[42:58] . Mais je veux revenir à l'idée des sangles.
[43:00] Mais je veux revenir sur cette idée de «
[43:00] Mais je veux revenir sur cette idée de « harnesses » capables de se modifier
[43:00] Mais je veux revenir à l'idée des sangles.
[43:01] Mais je veux revenir à l'idée des sangles. , qui peuvent changer indépendamment.
[43:02] harnesses » capables de se modifier
[43:02] harnesses » capables de se modifier eux-mêmes.
[43:04] , qui peuvent changer indépendamment.
[43:04] , qui peuvent changer indépendamment. Nous avons vu récemment un article intitulé
[43:04] eux-mêmes.
[43:04] eux-mêmes. Nous avons vu un article récent intitulé
[43:06] Nous avons vu un article récent intitulé
[43:06] Nous avons vu un article récent intitulé Meta Harness où, selon son expérience,
[43:06] Nous avons vu récemment un article intitulé
[43:06] Nous avons vu récemment un article intitulé Meta Harness, où, d'après l'expérience,
[43:08] Meta Harness où, selon son expérience,
[43:08] Meta Harness où, selon son expérience, le modèle se dit : « Oh, vous savez quoi
[43:09] Meta Harness, où, d'après l'expérience,
[43:09] Meta Harness, où, d'après l'expérience, L'agent pourrait penser : « Oh, vous savez quoi ? »
[43:11] le modèle se dit : « Oh, vous savez quoi
[43:11] le modèle se dit : « Oh, vous savez quoi ? » « Générons et écrivons du code ici
[43:11] L'agent pourrait penser : « Oh, vous savez quoi ? »
[43:11] L'agent pourrait penser : « Oh, vous savez quoi ? » Générons et écrivons quelques
[43:13] ? » « Générons et écrivons du code ici
[43:13] ? » « Générons et écrivons du code ici pour résoudre une tâche particulière. »
[43:13] Générons et écrivons quelques
[43:13] Générons et écrivons quelques code pour résoudre un problème spécifique
[43:15] code pour résoudre un problème spécifique
[43:15] code pour résoudre un problème spécifique ". Et il est clair ici que cela n'a donné qu'un résultat insignifiant
[43:16] pour résoudre une tâche particulière. »
[43:16] pour résoudre une tâche particulière. » Et vous pouvez voir ici qu'il y a eu une
[43:17] Et vous pouvez voir ici qu'il y a eu une
[43:17] Et vous pouvez voir ici qu'il y a eu une légère amélioration en faisant cela.
[43:18] ". Et il est clair ici que cela n'a donné qu'un résultat insignifiant
[43:18] ". Et il est clair ici que cela n'a donné qu'un résultat insignifiant amélioration.
[43:20] amélioration.
[43:20] amélioration. Nos amis de Hugging Face ont créé
[43:21] Nos amis de Hugging Face ont créé
[43:21] Nos amis de Hugging Face ont créé un exemple simple que vous pouvez
[43:22] Nos amis de chez Hugging Face ont créé
[43:22] Nos amis de chez Hugging Face ont créé un exemple simple que vous pouvez
[43:23] un exemple simple que vous pouvez
[43:23] un exemple simple que vous pouvez Essayez : vous avez un harnais de base, mais
[43:24] un exemple simple que vous pouvez
[43:24] un exemple simple que vous pouvez essayer, où vous avez un « harness » de
[43:26] essayer, où vous avez un « harness » de
[43:26] essayer, où vous avez un « harness » de base, mais qui possède lui-même
[43:26] Essayez : vous avez un harnais de base, mais
[43:26] Essayez : vous avez un harnais de base, mais elle-même compte un certain nombre de sous-agents qui
[43:27] base, mais qui possède lui-même
[43:27] base, mais qui possède lui-même plusieurs sous-agents capables d'écrire
[43:28] elle-même compte un certain nombre de sous-agents qui
[43:28] elle-même compte un certain nombre de sous-agents qui peut rédiger diverses tâches à la demande,
[43:29] plusieurs sous-agents capables d'écrire
[43:29] plusieurs sous-agents capables d'écrire ces différentes tâches à la demande.
[43:30] peut rédiger diverses tâches à la demande,
[43:30] peut rédiger diverses tâches à la demande, en cas de besoin. Ainsi, elle peut
[43:32] ces différentes tâches à la demande.
[43:32] ces différentes tâches à la demande. Il peut donc en quelque sorte se
[43:33] en cas de besoin. Ainsi, elle peut
[43:33] en cas de besoin. Ainsi, elle peut s'adapter d'une certaine manière et
[43:34] Il peut donc en quelque sorte se
[43:34] Il peut donc en quelque sorte se configurer et repenser lui-même sa
[43:35] s'adapter d'une certaine manière et
[43:35] s'adapter d'une certaine manière et Repensez vous-même le harnais. ET
[43:35] configurer et repenser lui-même sa
[43:35] configurer et repenser lui-même sa propre structure. Quand ils l'ont fait,
[43:37] Repensez vous-même le harnais. ET
[43:37] Repensez vous-même le harnais. ET quand ils l'ont fait, vous voyez
[43:38] propre structure. Quand ils l'ont fait,
[43:38] propre structure. Quand ils l'ont fait, vous voyez que la performance a été
[43:38] quand ils l'ont fait, vous voyez
[43:38] quand ils l'ont fait, vous voyez productivité : à certains égards, cela a aidé, dans
[43:39] vous voyez que la performance a été
[43:39] vous voyez que la performance a été aidée par certains aspects, pénalisée
[43:41] productivité : à certains égards, cela a aidé, dans
[43:41] productivité : à certains égards, cela a aidé, dans D'une certaine manière, ça faisait mal, mais je pense que dans
[43:41] aidée par certains aspects, pénalisée
[43:41] aidée par certains aspects, pénalisée par d'autres, mais je pense qu'il y a
[43:43] D'une certaine manière, ça faisait mal, mais je pense que dans
[43:43] D'une certaine manière, ça faisait mal, mais je pense que dans Il y a du vrai là-dedans, et c'est la direction que nous prenons.
[43:43] par d'autres, mais je pense qu'il y a
[43:43] par d'autres, mais je pense qu'il y a quelque chose ici et que c'est vers cela
[43:45] quelque chose ici et que c'est vers cela
[43:45] quelque chose ici et que c'est vers cela que nous allons.
[43:45] Il y a du vrai là-dedans, et c'est la direction que nous prenons.
[43:45] Il y a du vrai là-dedans, et c'est la direction que nous prenons. Allons-y. Nous en avons vu d'autres aussi.
[43:46] que nous allons.
[43:46] que nous allons. Nous avons vu d'autres approches. Par
[43:47] Allons-y. Nous en avons vu d'autres aussi.
[43:47] Allons-y. Nous en avons vu d'autres aussi. approches.
[43:48] Nous avons vu d'autres approches. Par
[43:48] Nous avons vu d'autres approches. Par exemple, Harness Squared apprend des
[43:48] approches.
[43:48] approches. Par exemple, Harness Squared apprend sur
[43:50] exemple, Harness Squared apprend des
[43:50] exemple, Harness Squared apprend des leçons sur ce qui a fonctionné et
[43:51] Par exemple, Harness Squared apprend sur
[43:51] Par exemple, Harness Squared apprend sur des leçons sur le fonctionnement des choses, et
[43:53] des leçons sur le fonctionnement des choses, et
[43:53] des leçons sur le fonctionnement des choses, et utilise ces informations pour
[43:53] leçons sur ce qui a fonctionné et
[43:53] leçons sur ce qui a fonctionné et utilise ces informations pour améliorer
[43:55] utilise ces informations pour
[43:55] utilise ces informations pour améliorer le sanglage.
[43:56] utilise ces informations pour améliorer
[43:56] utilise ces informations pour améliorer le « harness ». Et il y en a d'autres,
[43:57] améliorer le sanglage.
[43:57] améliorer le sanglage. Et il y en a d'autres, comme Harness R1, qui
[43:58] le « harness ». Et il y en a d'autres,
[43:58] le « harness ». Et il y en a d'autres, comme Harness R1 ici, qui apprend des
[43:59] Et il y en a d'autres, comme Harness R1, qui
[43:59] Et il y en a d'autres, comme Harness R1, qui apprend de ses erreurs, de la meilleure façon
[44:01] comme Harness R1 ici, qui apprend des
[44:01] comme Harness R1 ici, qui apprend des échecs pour mieux améliorer le « harness
[44:02] apprend de ses erreurs, de la meilleure façon
[44:02] apprend de ses erreurs, de la meilleure façon améliorer le harnais. Il y a donc beaucoup de choses à dire.
[44:03] échecs pour mieux améliorer le « harness
[44:03] échecs pour mieux améliorer le « harness ». Il y a donc beaucoup à faire ici. Je
[44:05] améliorer le harnais. Il y a donc beaucoup de choses à dire.
[44:05] améliorer le harnais. Il y a donc beaucoup de choses à dire. intéressant. Je pense que c'est une de ces choses-là,
[44:06] ». Il y a donc beaucoup à faire ici. Je
[44:06] ». Il y a donc beaucoup à faire ici. Je pense que c'est l'un des domaines où
[44:07] intéressant. Je pense que c'est une de ces choses-là,
[44:07] intéressant. Je pense que c'est une de ces choses-là, dans lesquels les modèles continueront
[44:07] pense que c'est l'un des domaines où
[44:07] pense que c'est l'un des domaines où nous verrons les modèles continuer à
[44:09] dans lesquels les modèles continueront
[44:09] dans lesquels les modèles continueront s'améliorer. Bien. Merci à tous ceux qui
[44:09] nous verrons les modèles continuer à
[44:09] nous verrons les modèles continuer à s'améliorer. Très bien.
[44:11] s'améliorer. Très bien.
[44:11] s'améliorer. Très bien. Merci à tous de m'avoir accompagné. Nous
[44:12] s'améliorer. Bien. Merci à tous ceux qui
[44:12] s'améliorer. Bien. Merci à tous ceux qui étaient avec moi. Nous avons couvert beaucoup de choses
[44:13] Merci à tous de m'avoir accompagné. Nous
[44:13] Merci à tous de m'avoir accompagné. Nous avons couvert beaucoup de choses.
[44:14] étaient avec moi. Nous avons couvert beaucoup de choses
[44:14] étaient avec moi. Nous avons couvert beaucoup de choses matériel.
[44:15] avons couvert beaucoup de choses.
[44:15] avons couvert beaucoup de choses. J'espère que vous avez aujourd'hui une
[44:16] matériel.
[44:16] matériel. J'espère que vous comprendrez mieux aujourd'hui.
[44:17] J'espère que vous avez aujourd'hui une
[44:17] J'espère que vous avez aujourd'hui une meilleure compréhension du fait qu'il
[44:19] J'espère que vous comprendrez mieux aujourd'hui.
[44:19] J'espère que vous comprendrez mieux aujourd'hui. qu'il existe différents types de sangles.
[44:19] meilleure compréhension du fait qu'il
[44:19] meilleure compréhension du fait qu'il existe différents types de « harnesses »
[44:21] existe différents types de « harnesses »
[44:21] existe différents types de « harnesses » . Ils diffèrent dans leur fonctionnement
[44:22] qu'il existe différents types de sangles.
[44:22] qu'il existe différents types de sangles. Ils diffèrent par leur principe de fonctionnement. Entre
[44:24] . Ils diffèrent dans leur fonctionnement
[44:24] . Ils diffèrent dans leur fonctionnement .
[44:24] Ils diffèrent par leur principe de fonctionnement. Entre
[44:24] Ils diffèrent par leur principe de fonctionnement. Entre Ce sont des différences significatives. Mais dans
[44:24] .
[44:24] . Ils présentent des variations entre eux
[44:26] Ils présentent des variations entre eux
[44:26] Ils présentent des variations entre eux .
[44:26] Ce sont des différences significatives. Mais dans
[44:26] Ce sont des différences significatives. Mais dans processus que nous devrons choisir
[44:26] .
[44:26] . Mais en cours de route, nous devrons
[44:28] processus que nous devrons choisir
[44:28] processus que nous devrons choisir outils. Nous pouvons utiliser
[44:28] Mais en cours de route, nous devrons
[44:28] Mais en cours de route, nous devrons choisir nos outils.
[44:29] choisir nos outils.
[44:29] choisir nos outils. Nous pouvons opter pour des outils très
[44:30] outils. Nous pouvons utiliser
[44:30] outils. Nous pouvons utiliser Des outils très simples. Nous pouvons
[44:30] Nous pouvons opter pour des outils très
[44:30] Nous pouvons opter pour des outils très simples. Nous pouvons construire des
[44:31] Des outils très simples. Nous pouvons
[44:31] Des outils très simples. Nous pouvons Créez vos propres outils. Pour nous
[44:31] simples. Nous pouvons construire des
[44:32] simples. Nous pouvons construire des outils personnalisés. Nous devrons
[44:33] outils personnalisés. Nous devrons
[44:33] outils personnalisés. Nous devrons décider ce qui est le mieux.
[44:33] Créez vos propres outils. Pour nous
[44:33] Créez vos propres outils. Pour nous Vous devrez décider ce qui est le mieux. Nous
[44:35] Vous devrez décider ce qui est le mieux. Nous
[44:35] Vous devrez décider ce qui est le mieux. Nous nous devons également gérer tout ce contexte
[44:35] décider ce qui est le mieux.
[44:35] décider ce qui est le mieux. Nous devons également gérer tout ce
[44:37] Nous devons également gérer tout ce
[44:37] Nous devons également gérer tout ce contexte et cette mémoire, que ce soit
[44:37] nous devons également gérer tout ce contexte
[44:37] nous devons également gérer tout ce contexte et la mémoire, qu'il s'agisse de compression ou
[44:38] contexte et cette mémoire, que ce soit
[44:38] contexte et cette mémoire, que ce soit par la compression ou en utilisant des
[44:39] et la mémoire, qu'il s'agisse de compression ou
[44:39] et la mémoire, qu'il s'agisse de compression ou utilisation de ressources externes.
[44:40] par la compression ou en utilisant des
[44:40] par la compression ou en utilisant des espaces externes.
[44:41] utilisation de ressources externes.
[44:41] utilisation de ressources externes. Pensez aux modèles. Est-ce que ça vaut le coup ?
[44:42] espaces externes.
[44:42] espaces externes. Réfléchissez aux modèles. Devrions-nous
[44:43] Pensez aux modèles. Est-ce que ça vaut le coup ?
[44:43] Pensez aux modèles. Est-ce que ça vaut le coup ? utiliser un modèle bon marché ? Est-ce que ça vaut le coup ?
[44:43] Réfléchissez aux modèles. Devrions-nous
[44:43] Réfléchissez aux modèles. Devrions-nous utiliser un modèle bon marché ?
[44:44] utiliser un modèle bon marché ?
[44:44] utiliser un modèle bon marché ? Devrions-nous utiliser le modèle coûteux
[44:45] utiliser un modèle bon marché ? Est-ce que ça vaut le coup ?
[44:45] utiliser un modèle bon marché ? Est-ce que ça vaut le coup ? utiliser un modèle coûteux ? Comment allons-nous ?
[44:46] Devrions-nous utiliser le modèle coûteux
[44:46] Devrions-nous utiliser le modèle coûteux ? Comment allons-nous passer de l'un à
[44:47] utiliser un modèle coûteux ? Comment allons-nous ?
[44:47] utiliser un modèle coûteux ? Comment allons-nous ? On alterne entre eux ? Nous savons
[44:47] ? Comment allons-nous passer de l'un à
[44:47] ? Comment allons-nous passer de l'un à l'autre ?
[44:49] l'autre ?
[44:49] l'autre ? Maintenant, nous savons que lorsque nous
[44:49] On alterne entre eux ? Nous savons
[44:49] On alterne entre eux ? Nous savons que lorsque nous utilisons des liaisons, nous
[44:50] Maintenant, nous savons que lorsque nous
[44:50] Maintenant, nous savons que lorsque nous utilisons des « harnesses » , nous
[44:51] que lorsque nous utilisons des liaisons, nous
[44:51] que lorsque nous utilisons des liaisons, nous nous voulons que les modèles fonctionnent sans interruption
[44:52] utilisons des « harnesses » , nous
[44:52] utilisons des « harnesses » , nous voulons que les modèles continuent à
[44:53] voulons que les modèles continuent à
[44:53] voulons que les modèles continuent à avancer sans s'arrêter.
[44:54] nous voulons que les modèles fonctionnent sans interruption
[44:54] nous voulons que les modèles fonctionnent sans interruption . Alors, comment allons-nous fixer des objectifs pour eux ? Comme
[44:55] avancer sans s'arrêter.
[44:55] avancer sans s'arrêter. Alors, comment allons-nous leur fixer
[44:56] Alors, comment allons-nous leur fixer
[44:56] Alors, comment allons-nous leur fixer des objectifs ? Comment allons-nous leur
[44:56] . Alors, comment allons-nous fixer des objectifs pour eux ? Comme
[44:56] . Alors, comment allons-nous fixer des objectifs pour eux ? Comme nous allons leur fournir des résultats
[44:57] des objectifs ? Comment allons-nous leur
[44:57] des objectifs ? Comment allons-nous leur fournir des résultats ? Comment
[44:58] fournir des résultats ? Comment
[44:58] fournir des résultats ? Comment allons-nous vérifier ce qu'ils ont fait
[44:58] nous allons leur fournir des résultats
[44:58] nous allons leur fournir des résultats ? Comment allons-nous vérifier cela ?
[45:00] allons-nous vérifier ce qu'ils ont fait
[45:00] allons-nous vérifier ce qu'ils ont fait en chemin ?
[45:00] ? Comment allons-nous vérifier cela ?
[45:00] ? Comment allons-nous vérifier cela ? Ont-ils fait ça ? Et enfin, devrais-je
[45:01] en chemin ?
[45:01] en chemin ? Et enfin, devrais-je utiliser un seul
[45:02] Ont-ils fait ça ? Et enfin, devrais-je
[45:02] Ont-ils fait ça ? Et enfin, devrais-je utiliser un seul agent ? Est-ce que ça vaut le coup ?
[45:04] Et enfin, devrais-je utiliser un seul
[45:04] Et enfin, devrais-je utiliser un seul agent ? Devrais-je utiliser une équipe
[45:05] utiliser un seul agent ? Est-ce que ça vaut le coup ?
[45:05] utiliser un seul agent ? Est-ce que ça vaut le coup ? Devrais-je faire appel à une équipe d'agents ?
[45:06] agent ? Devrais-je utiliser une équipe
[45:06] agent ? Devrais-je utiliser une équipe d'agents ?
[45:07] Devrais-je faire appel à une équipe d'agents ?
[45:07] Devrais-je faire appel à une équipe d'agents ? De nombreux éléments contribuent à façonner ces
[45:07] d'agents ?
[45:07] d'agents ? Beaucoup de choses aident à façonner ces
[45:09] Beaucoup de choses aident à façonner ces
[45:09] Beaucoup de choses aident à façonner ces éléments. J'espère que vous avez
[45:09] De nombreux éléments contribuent à façonner ces
[45:09] De nombreux éléments contribuent à façonner ces éléments. J'espère que vous avez apprécié.
[45:10] éléments. J'espère que vous avez
[45:10] éléments. J'espère que vous avez apprécié cette présentation. Encore une
[45:11] éléments. J'espère que vous avez apprécié.
[45:11] éléments. J'espère que vous avez apprécié. . Encore une fois, j'anime des séminaires,
[45:12] apprécié cette présentation. Encore une
[45:12] apprécié cette présentation. Encore une fois, je propose des ateliers si vous
[45:14] . Encore une fois, j'anime des séminaires,
[45:14] . Encore une fois, j'anime des séminaires, si vous voulez passer du temps sur
[45:14] fois, je propose des ateliers si vous
[45:14] fois, je propose des ateliers si vous souhaitez consacrer un peu de temps à
[45:16] si vous voulez passer du temps sur
[45:16] si vous voulez passer du temps sur la maîtrise pratique de tout cela. Merci
[45:16] souhaitez consacrer un peu de temps à
[45:16] souhaitez consacrer un peu de temps à pratiquer ces outils.
[45:18] pratiquer ces outils.
[45:18] pratiquer ces outils. Merci à tous pour cette plongée
[45:18] la maîtrise pratique de tout cela. Merci
[45:18] la maîtrise pratique de tout cela. Merci Merci à tous d'avoir plongé avec moi
[45:19] Merci à tous pour cette plongée
[45:19] Merci à tous pour cette plongée approfondie dans l'ingénierie des agents
[45:20] Merci à tous d'avoir plongé avec moi
[45:20] Merci à tous d'avoir plongé avec moi Conception de systèmes.
[45:21] approfondie dans l'ingénierie des agents
[45:21] approfondie dans l'ingénierie des agents .
