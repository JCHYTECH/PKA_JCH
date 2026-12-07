---
date: 2026-11-29
source: editorial-dobby
domain: arteon/blogging
project: WildLens
status: roughcut_ready_for_jc_review
type: video-pilot
lang: fr
owner: "[[Dobby]]"
---

# WildLens #1 — État du pilote vidéo

> **Deux rough-cuts sont prêts pour le visionnage de JC.** Les contrôles techniques automatiques passent et un contrôle visuel ponctuel a été effectué. Aucune écoute intégrale, validation humaine de diffusion ni publication n'a été réalisée.

## 1. Livrables à visionner

### Récit du numéro — 16:9

`/Users/jchavauxm5/PKA_JCH/JCH_Inbox/03_PROJECTS/02_PHOTO/edition/wildlens/video/edition-01/renders/WildLens-edition-01-regarde-le-en-face-roughcut-FR.mp4`

**197,52 s — 3 min 17,52 s** · 1920×1080 · 25 fps · huit scènes · récit original reliant Le Cadre, Le Constat et l'actualité technique.

### Récit vertical — 9:16

`/Users/jchavauxm5/PKA_JCH/JCH_Inbox/03_PROJECTS/02_PHOTO/edition/wildlens/video/edition-01/renders/WildLens-edition-01-intention-roughcut-vertical-FR.mp4`

**37,20 s** · 1080×1920 · 30 fps · trois scènes · adaptation et composition natives, pas un crop du master.

Les deux versions comportent une voix Brian/ElevenLabs, une ambiance procédurale originale sans échantillon externe et des sous-titres incrustés. Les fichiers SRT sont également fournis :

- `/Users/jchavauxm5/PKA_JCH/JCH_Inbox/03_PROJECTS/02_PHOTO/edition/wildlens/video/edition-01/sous-titres-master-FR.srt`
- `/Users/jchavauxm5/PKA_JCH/JCH_Inbox/03_PROJECTS/02_PHOTO/edition/wildlens/video/edition-01/sous-titres-vertical-FR.srt`

Le marquage `ROUGH-CUT · NON VALIDÉ` est volontairement visible dans les rendus.

## 2. Source et reproductibilité

- Article canonique : `/Users/jchavauxm5/PKA_JCH/JCH_Inbox/03_PROJECTS/02_PHOTO/edition/wildlens/editions/fr/wildlens-edition-1-rouge-gorge.md`
- SHA-256 de l'article : `594551965d6d6cb0c17201e823bdf23c710c25ed99930f4d5f77be95a81d5638`
- Photo réelle : `/Users/jchavauxm5/PKA_JCH/JCH_Inbox/03_PROJECTS/02_PHOTO/edition/wildlens/photos/2026-10-31-rouge-gorge-retouche.jpg`
- Crédit : `© JC Havaux / ARTEON`
- Paquet de production : `/Users/jchavauxm5/PKA_JCH/JCH_Inbox/03_PROJECTS/02_PHOTO/edition/wildlens/video/edition-01/paquet-edition-01.yaml`
- Générateur : `/Users/jchavauxm5/PKA_JCH/JCH_Inbox/03_PROJECTS/02_PHOTO/edition/wildlens/video/edition-01/render_edition.py`
- SHA-256 du générateur du dernier rendu : `b68d55e699bc71fcc5c16176762d9991ceda122f6f461fdc76bea1238894e9e0`
- Rapport machine complet : `/Users/jchavauxm5/PKA_JCH/JCH_Inbox/03_PROJECTS/02_PHOTO/edition/wildlens/video/edition-01/controle-rendu.json`, généré à `2026-11-29T21:54:41.831831+00:00`

Le contrôle confirme la concordance du hash source, la résolution des assets et des musiques, l'existence des chemins, la présence des polices et les empreintes déclarées. L'article original n'a pas été modifié par ce pilote.

## 3. Mesures du dernier rendu

| Contrôle | Master 16:9 | Vertical 9:16 |
|---|---:|---:|
| Durée MP4 | 197,52 s | 37,20 s |
| Dimensions / fps | 1920×1080 / 25 | 1080×1920 / 30 |
| Codecs | H.264 / AAC | H.264 / AAC |
| Audio | stéréo, 48 kHz | stéréo, 48 kHz |
| Sous-titres | 55 cues | 14 cues |
| Plus courte durée d'un cue | 1,073 s | 1,416 s |
| Cues sous le seuil d'alerte de 1 s | 0 | 0 |
| Loudness intégré, EBU R128 | −16,1 LUFS | −16,5 LUFS |
| True peak | −1,4 dBTP | −1,4 dBTP |
| Durée de l'ambiance propre à la variante | 197,501 s | 37,188 s |
| Contrôle technique du rough-cut | Réussi | Réussi |
| Prêt pour publication | **Non** | **Non** |
| SHA-256 du MP4 | `d0070f61f76d83703df67608463310990039be155a5679f0de1677a9bf5b6984` | `063140c0d861034cac249652e46c40b2f78eec54d3039aa3e397538659b9c281` |

Pour les deux fichiers : décodage complet sans erreur, piste audio présente, timecodes monotones, dernier cue dans la vidéo, couverture intégrale du texte de narration, nombre d'incrustations conforme et boîtes de sous-titres dans les zones sûres définies. Le loudness est mesuré ; son confort d'écoute n'est pas encore validé.

La présence effective des sous-titres a été contrôlée dans le MP4 final au premier, au cue médian et au dernier cue, par différence moyenne de pixels RGB avec le montage sans légendes. Les différences sont de **147,610 / 162,305 / 92,289** pour le master et de **104,949 / 163,915 / 14,170** pour le vertical, toutes supérieures au seuil de **2,0**. Ce contrôle détecte leur présence, pas leur exactitude orthographique ou leur synchronisation à l'oreille.

## 4. Contrôle visuel ponctuel effectué

Les planches ont été régénérées depuis les MP4 finaux après le dernier rendu :

- `/Users/jchavauxm5/PKA_JCH/JCH_Inbox/03_PROJECTS/02_PHOTO/edition/wildlens/video/edition-01/work/controle-visuel/planche-master-depuis-mp4.jpg` — 5,5 / 26 / 65,5 / 122 / 146 / 170 / 190 s ;
- `/Users/jchavauxm5/PKA_JCH/JCH_Inbox/03_PROJECTS/02_PHOTO/edition/wildlens/video/edition-01/work/controle-visuel/planche-vertical-depuis-mp4.jpg` — 1 / 16 / 24 / 34 s.

Sur ces **onze frames**, les sous-titres sont visibles, non coupés et ne masquent pas l'information essentielle ; les compositions respectent la palette Ivoire, Noir, Vert et Ocre et la photo réelle est créditée. Ce constat n'est ni un visionnage intégral, ni une validation de chaque transition, ni un test humain sur téléphone ou ordinateur.

## 5. Défauts trouvés et corrections apportées

1. **Sous-titres PNG initialement absents du master.** Le contrôle visuel a révélé que des PNG fournis en une seule frame disparaissaient malgré des SRT valides. Chaque image est désormais bouclée avec `-loop 1`, reçoit la durée de son cue et est positionnée avec `setpts=PTS-STARTPTS+<début>/TB`. Le contrôle de pixels dans le MP4 final a été ajouté pour empêcher un faux succès fondé sur les seuls SRT.
2. **Derniers blocs de sous-titres trop courts.** La répartition dynamique par phrase privilégie les coupures après `,`, `;` et `:`, respecte une longueur maximale et évite les derniers blocs de moins de quatre mots. Aucun cue final n'est sous une seconde.
3. **Nombres et sigles prononcés comme affichés.** `narration` et `speech_narration` sont séparés : dates, `2026`, `C2PA` et `#1` restent compacts à l'écran, tandis que la voix reçoit les formes développées.
4. **Ambiance longue réutilisée dans un court.** Chaque variante possède désormais sa propre durée et ses propres fondus ; la fin du master ne peut plus être reportée dans le vertical.
5. **Contrôle de zones RGB aux dimensions impaires.** Le crop de comparaison utilise `exact=1` pour conserver la boîte réellement contrôlée.

Ces corrections sont intégrées au générateur et au paquet, pas seulement notées dans une conversation.

## 6. Temps, coûts et automatisation : ce qui est réellement mesuré

Le dernier run, **voix déjà en cache**, a enregistré **35,497 s** pour le rendu et la validation dans le rapport ; la commande comprenant compilation et lancement a duré **36,388 s**. Les temps détaillés des variantes sont de **25,741 s** pour le master et de **6,678 s** pour le vertical, le solde correspondant notamment aux contrôles globaux. Le temps de récupération de la voix en cache y est inclus : **0,075 s** et **0,001 s**.

Ces chiffres ne sont ni le temps d'une production complète depuis zéro, ni le temps d'adaptation éditoriale, ni le temps humain de revue. Le coût total du pilote, la facturation ElevenLabs et les minutes humaines n'ont pas été consolidés : **coût réel et temps humain restent inconnus**.

Le rapport enregistre les opérations machine effectuées, mais `actual_automation_percentage` reste `null`. Un nombre d'étapes automatiques ne démontre pas un pourcentage de temps économisé. De même, le **11/12 = 91,7 %** de la stratégie est un **calcul de conception pour la consolidation répétitive du savoir**, pas un taux mesuré sur les captures ou sur la production vidéo.

## 7. Portée du benchmark

Le comparatif avec Remotion, NotebookLM/Gemini Notebook, PowerPoint, CapCut, faster-whisper, Runway et Wan est **documentaire** : capacités, limites, licence, compatibilité avec l'existant et conditions d'un test sont confrontés aux sources officielles. Ce n'est **pas un benchmark pratique multi-outils** de qualité, de vitesse ou de coût.

Le présent pilote exerce uniquement **Python/Pillow/FFmpeg avec ElevenLabs**. CapCut n'a pas servi à ces exports ; aucune migration vers Remotion ou adoption d'un autre outil n'est démontrée. Les références sont dans `/Users/jchavauxm5/PKA_JCH/JCH_Inbox/03_PROJECTS/02_PHOTO/edition/wildlens/video/sources-web.md`.

## 8. Ce qui reste obligatoirement ouvert

- [ ] Écouter les deux versions en entier : voix, prononciation, pauses, ambiance, mix et synchronisation réelle.
- [ ] Relire tous les sous-titres et les comparer à la parole ; les timecodes sont calculés depuis le script et les durées audio, pas validés mot à mot par transcription locale.
- [ ] Vérifier les faits et la formulation de l'adaptation, dont l'identification de l'espèce et la faune réelle.
- [ ] Revoir les droits et les conditions de diffusion de chaque asset, dont la voix catalogue et les polices. Une fiche de droits présente n'est pas une autorisation validée.
- [ ] **Confirmer ou corriger le témoignage « les graines étaient déjà là » avant toute diffusion.** Les deux récits affirment actuellement qu'aucune graine n'a été offerte.
- [ ] Contrôler les vidéos sur téléphone et ordinateur, puis obtenir l'approbation explicite de JC pour chaque version et chaque publication.
- [ ] Examiner les obligations de transparence applicables au moment d'une éventuelle diffusion.

Les sources web de l'incendie, des concours et du C2PA ont été revérifiées ; un RAW y est présenté comme une **trace, pas un certificat**, et les Content Credentials comme une documentation, **pas une garantie**. Lumethic demeure une source secondaire ayant un intérêt commercial. Ces vérifications documentaires ne remplacent pas la revue éditoriale humaine de l'adaptation.

## 9. Retour demandé à JC avant généralisation

1. **Voix Brian, vitesse 0,9** : la voix, le ton et la prononciation conviennent-ils à WildLens ?
2. **Rythme du master de 3 min 17,52 s** : quelles scènes faut-il raccourcir, laisser respirer ou supprimer ?
3. **Trois sections** : le passage du rouge-gorge à Fontainebleau puis à la provenance technique forme-t-il un récit cohérent ?
4. **Vertical de 37,20 s** : l'accroche, la lisibilité et la conclusion donnent-elles envie de lire le numéro ?
5. **Graines** : confirmes-tu le témoignage de terrain tel qu'il est formulé, ou faut-il le corriger ?
6. **Méthode** : que faut-il modifier avant de produire les deux autres extraits possibles, de reprendre l'essai existant ou de tester un autre moteur sur une même scène ?

Après ce retour : consigner les décisions et le temps de revue, modifier une variable à la fois, régénérer les livrables concernés, refaire les contrôles et mettre à jour les empreintes. **Ne pas étendre la production ni publier sur la base du seul succès technique.**

## Voir aussi

- `/Users/jchavauxm5/PKA_JCH/JCH_Inbox/03_PROJECTS/02_PHOTO/edition/wildlens/video/strategie-creation-video.md`
- `/Users/jchavauxm5/PKA_JCH/JCH_Inbox/03_PROJECTS/02_PHOTO/edition/wildlens/video/README.md`
- `/Users/jchavauxm5/PKA_JCH/JCH_Inbox/03_PROJECTS/02_PHOTO/edition/thread-arteon.md`
