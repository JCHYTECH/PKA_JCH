# Thread — ARTEON

> Living document — maintenu par Dobby 🦉 en fin de session sur `/save`.
> **Dernière mise à jour** : 2026-12-06 — **insights relevés : 3 reels, ~98 comptes touchés, 1 like, 0 follower, 0 visite profil** ; **reel « Stillness » v3 retenu** (design corrigé : texte gris foncé + halo clair + bandeaux sombres) → `instagram.com/reel/DgfEdcTBwfa/` ; **v1 (`Dga8N9Figal`) + v2 (`Dge7hzdBHsS`) à supprimer manuellement** (suppression API bloquée : permission `instagram_manage_contents` manquante) ; sous-commande `delete` ajoutée à `scripts/instagram_post.py`
> **Statut** : 🟢 actif — site FR en production (4 éditions : #1 publiée 18/11, #3 28/11, #2 05/12, #4 brouillon 22/11)

---

## Vue d'ensemble

Photographie naturaliste éditoriale — marque ARTEON + service WildLens + futur L'Instant Lu. Shopify + Ghost + WhiteWall. Instagram sert de couche de découverte vers Ghost. Restructuration 3 projets photo terminée (02/07). Roadmap : **4 étapes terminées, 8 en attente, 1 rouge**.

---

## État actuel

| Axe | Statut | Détail |
|-----|--------|--------|
| Global | 🟢 | Relance engagée — quatre éditions présentes (dernière : 31/10), publication à vérifier au cas par cas ; launchd hebdo réactivé |
| Roadmap 13 étapes | 🟠 | **4 ✅ · 8 ⏳ · 1 🔴** — étapes 1 à 4 closes ; étape 12 rouge |
| Charte de marque | ✅ | Livrée (étape 4/13) |
| WildLens / Ghost | 🟢 | **Site FR en production** — `https://wildlens.arteon.be` 200, DNS + SSL + Mailgun ✅ ; thème ARTEON **en français** déployé ; **4 éditions FR** : #1 publiée 18/11, #3 programmée 28/11, #2 programmée 05/12, #4 (pigeon ramier) brouillon 22/11 ; template v2 (Cadre/Virage/Objectif/Constat) + procédure `ref/procedure-redaction-edition.md` + double-check Ghost/Markdown ; reste : abonnement |
| Presets Naturaliste | 🟢 | **39 XMP** (36 de base + NB Yarrow Contraste, NB Yarrow Sepia, Vignette radiale-M) + `README-wildlens-presets.md` ; slider proportionnel MCP conservé |
| Vidéo / savoir | 🟠 | **Pilote édition #1 choisi par JC** — `wildlens/video/edition-01/paquet-edition-01.yaml` : récit long en huit scènes + court vertical natif en trois scènes ; photo réelle, faits web revérifiés, voix Brian, ambiance procédurale ; deux rough-cuts techniques prêts pour le visionnage JC, aucune approbation ni publication. Cible >90 % limitée aux opérations répétitives de consolidation, non mesurée. L'essai existant de 8 min 11 s sera repris après ce retour. |
| Instagram | 🟢 | **1ᵉʳ post publié 17/11** (robin.jpg) → `https://www.instagram.com/p/Df2zb1LCDgT/` ; **légende passée en FR** ; **machine à reels prête (A1–A3)** dans `wildlens/instagram/` ; **reel « Stillness » v3 retenu 03/12** → `https://www.instagram.com/reel/DgfEdcTBwfa/` (v1 `Dga8N9Figal` + v2 `Dge7hzdBHsS` à supprimer manuellement) ; **gabarit** `wildlens/instagram/gabarit-reel.md` ; lien en bio ✅ (`wildlens.arteon.be`) + bio FR alignée (« Des questions, des techniques, des constats et débats ») ; insights 06/12 : ~98 comptes touchés, 1 like, 0 follower, 0 visite profil ; suppression v1/v2 manuelle en cours |
| Shopify | ⏳ | V1 non préparée (aucune action depuis 02/07) |
| WhiteWall | 🟠 | **Repositionné** : fournisseur interchangeable (pas marchand de labo) — conseil 17/11 |
| Tirages / Éditions | 🟠 | **GO conditionnel** — « ARTEON Éditions, le tirage documenté » (édition numérotée, corpus propre, provenance anti-IA) ; séquence presets → WildLens → édition #1 → affiliation (label) → B2B |
| L'Instant Lu | 🟠 | Backend Argus diagnostiqué (52 analyses) ; conseil 6 stances → **NO-GO « lancer tel quel », recadrage presets + WildLens**, badge « Vérifié » gelé |

> ⚠️ **Blocage structurel identifié (22/10)** : la matière et la charte existent,
> mais l'exécution éditoriale exige du temps créatif JC, mobilisé sur IOT/VETALYX.
> Les 8 étapes non closes de la roadmap ne doivent pas être présentées comme acquises.

---

## Décisions clés

| Date | Décision | Contexte |
|------|----------|----------|
| 2026-11-28 | **Règle multilingue reels** — EN produite en parallèle de la FR (traduction Jade, réserve) ; publication EN gelée jusqu'à traction FR, puis décalée d'une semaine (même compte ou compte dédié à trancher) ; IT après. JC valide. | Gabarit `wildlens/instagram/gabarit-reel.md` §7 |
| 2026-11-28 | **Machine à reels WildLens (A1–A3)** — outil `scripts/instagram_reel_ocr.py` + bibliothèque 5 formats viraux + 3 scripts EN/FR + calendrier naturaliste. **Publication reel bloquée** : vidéo à produire + `instagram_post.py` image-only. Ghost aval ✅ (signup activé, édition #3 en ligne). | Méthode Sebastian Hardy adaptée à la niche wildlife. Fichiers `02_PHOTO/edition/wildlens/instagram/`. |
| 2026-11-24 | **WildLens 3 sections par numéro** (décision panel lecteurs) — ① Le Cadre ② Le Constat ③ L'actualité technique ; mots-clés en fin ; Le Constat remonte en position ② | Restructuration éditions 1-4 ; anciennes versions (EN final, FR 4 sections, voix-jc) archivées |
| 2026-11-22 | **Le Constat (④) devient systématique** — angle pro-nature / anti-spécisme (plus optionnel). #4 : chasse de la tourterelle des bois, « autorités françaises laxistes », sources non-NGO (Conseil d'État / Légifrance / FACE) | Décision JC en rédaction #4 |
| 2026-11-22 | **Template WildLens réconcilié** — photo en tête = feature image Ghost, sommaire cliquable = TOC thème (hors Markdown). Double-check Ghost/Markdown obligatoire. Rôles : Virage = innovation techno, Objectif = sujet technique | Comparaison rendu Ghost #1 vs source Markdown |
| 2026-11-22 | **Édition #3 assumée telle quelle** — reste sur l'ancienne structure 5 sections (pas de repassage au format v2 4 sections). Le format v2 (Cadre/Virage/Objectif/Constat) s'applique aux éditions suivantes. | Décision JC après réconciliation du nommage des sections |
| 2026-11-19 | **Pivot WildLens « tout en français »** — FR pour le lancement (audience francophone première cible), EN en réserve, IT plus tard ; pas de compte Instagram séparé par langue avant traction. 3 éditions traduites + réimportées, thème FR déployé, locale fr. | Décision stratégique après analyse du funnel et de l'audience cible ; JC valide le pivot |
| 2026-11-17 | **Pilier tirage/galerie repositionné « ARTEON Éditions »** — NO-GO « intermédiaire d'impression » (marge ~22 % net, CAC > marge) ; GO conditionnel « éditeur de tirages documentés » (marge 42–61 %, corpus propre + provenance anti-IA) ; affiliation = label payant, pas marketplace | Conseil 5 stances → `TEAM_Inbox/2026-11-17_dobby_conseil_tirage-galerie.md` ; JC valide le rôle d'éditeur. ⚠️ Lacune : compétences impression photo non disponibles |
| 2026-11-16 | **Différenciateur repositionné sur 3 piliers complets** : le grading (roues ColorGrade) était droppé par le SDK Lightroom — récupéré via les clés legacy `SplitToning*` (substitution dans `looks.mjs`). Courbe paramétrique + grading + TSL désormais tous vérifiés proportionnels en prod. | Proposition 1 + isolation catalogue + confirmation visuelle des roues |
| 2026-11-16 | **Partie C (Amount natif) : la « supériorité sur le Amount » est falsifiée** — le Amount scale la saturation du grading, la TSL, le grain et le base (mesuré ×0,5/×2). Différenciateur recadré sur la courbe paramétrique scalable + l'invariant documenté (pas sur le grading). | `measure-amount.mjs` + read-back `SplitToning*` |
| 2026-11-16 | **P0+P1 presets appliqués** : WB/expo découplées des 36 XMP, 3ᵉ roue grading (midtones) + Luminance + Blending/Balance par look, contrat de look `{forme/ancre/amplitude}` documenté ; brique 3 (masques IA) designée → Forge | 7 transcripts Lightroom analysés + scripts `strip_wb_expo_xmp.py` / `add_midtone_grading_xmp.py` |
| 2026-11-15 | **L'Instant Lu recadré** : NO-GO « lancer tel quel » — retirer badge, prix ≥4-5 €, valider l'espèce, « conseil éditorial » ; presets + WildLens prioritaires | Conseil 6 stances parallèles |
| 2026-11-15 | **Presets Naturaliste 36 + curseur proportionnel** = différenciateur technique (le Amount natif ne scale pas la courbe ni le grading — nous si) ; aucun XMP tiers (licence) ; premium = masques IA | Étude marché + cartographie fonctionnelle |
| 2026-11-14 | **WildLens multilingue** : EN (base) + FR + IT ; changeur de langue + détection géoloc IP (langue par défaut) ; section **Keywords** en tête de chaque édition | Relecture JC de l'édition #4 : section chasse traduite EN ; keywords ajoutés en tête |
| 2026-11-15 | **Self-host Ghost sur VPS Hostinger KVM 1** (datacenter UE) — abandon Ghost(Pro) 18 $/mois ; VPS = brique d'infra réutilisable PKA | Coût annuel ~78-144 $ vs 156-348 $ ; thème custom libre ; souveraineté liste d'abonnés |
| 2026-11-12 | Recréation Ghost sur `wildlens-journal.ghost.io` (option A) | Ancien compte inaccessible (carte inconnue) ; rien de publié à perdre ; JC exécute le signup, Dobby migre URLs + credentials |
| 2026-11-13 | **Compte récupéré — pas de recréation** ; domaine final `wildlens.arteon.be` | Connexion admin `wildlens.ghost.io` réussie (essai 14 j) ; finaliser le site existant ; domaine custom dans un second temps |
| 2026-11-05 | Aucune publication Instagram sans nouvelle demande explicite de JC | Préparation technique validée, mais autorisation de publication non accordée |
| 2026-11-05 | Ghost mis en pause après e-mail au support | Reprendre la destination éditoriale après réponse du support |
| 2026-10-24 | Positionnement éditorial : se démarquer par l'info, les questions soulevées, les solutions (pas les « 5 astuces ») | Différenciation vs blogs/newsletters |
| 2026-10-24 | Réactivation launchd `com.dobby.wildlens-weekly` + édition #5 rédigée | Reprise cadence hebdo |
| 2026-07-02 | WildLens promu service prioritaire | Sans extraction en projet autonome |
| 2026-07-02 | INDEX croisés ARTEON/PHOTO_AI_JURY/PHOTO_NATURE | 3 couches d'un même système unifiées |

---

## TTD — Pending

- [ ] **P1 · — · (JC + Dobby)** Visionner le prototype de l'édition #1, faire évoluer le paquet et les gabarits, puis choisir la suite ; JC confirme le témoignage des graines avant toute diffusion — `wildlens/video/edition-01/`
- [ ] **P1 · — · (JC + Dobby)** Édition #3 : combler la photo Cadre + le Constat (trous signalés) ; vérifier les URLs FAO/UNEP du Constat #2 (fou de Bassan)
- [ ] **P1 · 2026-12-12 · (JC)** Valider l'édition #4 (pigeon ramier) → `draft → scheduled` + poser la photo en feature image Ghost
- [x] **P1 · — · (JC + Miel)** Valider le test voix JC #4 — ✅ validé par JC 23/11 (marqueur comblé + règle de modestie)
- [ ] **P1 · — · (JC)** Valider les réécritures voix-jc #1/#2/#3 (marqueur #1 graines + registre #3 tutoriel) puis basculer statut → published/scheduled et réimporter dans Ghost
- [ ] **P1 · — · (Jade)** Traduire les 3 éditions en italien (FR livré, EN en réserve) — après traction FR
- [ ] **P2 · — · (Dobby)** Recoller le hashtag #photographyethics (coupé au collage Instagram)
- [ ] **P3 · — · (JC)** Renouveler le token Instagram avant le 04/01/2026 (60 j)
- [ ] **P3 · — · (JC)** Débloquer les 2 permissions Instagram manquantes dans Meta Developer Dashboard (app WildLens) : `instagram_manage_comments` (répondre aux commentaires) + `instagram_manage_contents` (supprimer les médias) puis re-auth → active les sous-commandes `comment-reply` et `delete` de `scripts/instagram_post.py`. En attendant : réponse aux commentaires + suppression v1/v2 à la main dans l'app
- [ ] **P4 · — · (JC)** Allouer du temps créatif éditorial — blocage structurel : 8 étapes roadmap non closes
- [ ] **P6 · — · (Forge)** Presets brique 3 : masques IA (sujet/œil/plumage/arrière-plan) — design `strategy/brique-3-masques-ia-design.md`, tâche `task_a60c239c` ; brique 4 : endpoint `/recommend` (EXIF niveau 1 d'abord, Dobby)
- [ ] **P7 · — · (JC)** Nettoyer le doublon de preset LRC (37 importés au lieu de 36) + galerie avant/après définitive (12 paires)
- [ ] **P8 · M1 test aveugle · (JC + Dobby)** Correction manuelle de 16 photos (sélection `strategy/m1-test-aveugle-selection.md`) + jugement en aveugle ~5 photographes — critère « pire+indifférent » ≤ 50 % sinon stop. Préalables : mapping `LrC to-NN` → RAW `~/Pictures/` (JC fournit, ou correction directe dans Lightroom) ; trancher Nocturne (absent du corpus) + Golden hour (partiel). Découle du conseil `TEAM_Inbox/2026-11-16_dobby_conseil_correction-photo.md` (NO-GO service, GO conditionnel).
- [ ] **P9 · — · (JC + Dobby)** Choisir le tireur (compétence impression) — JC : s'associer à un pro du tirage ; Dobby : fournisseur white-label maintenant (coût unitaire + clause défauts), association différée post-édition #1 + apport marché B2B. Gate trafic avant galerie (2 000 visites qualifiées / 60 j)
- [ ] **P10 · — · (Dobby)** Tester l'édition #1 en pré-vente bornée (coût ~300–400 €, kill criteria : ≥ 8 préventes = GO) — uniquement après presets + WildLens
- [x] **P2 · — · (JC)** Valider le workflow montage reels CapCut (Miel) comme gabarit — ✅ validé 28/11 (`gabarit-reel.md` figé)
- [x] **P1 · — · (Forge + Dobby)** Publier le reel « Stillness » — ✅ publié, **v3 retenu 03/12** (`instagram.com/reel/DgfEdcTBwfa/`) ; vidéo hébergée sur VPS + script étendu au format REELS ; lien en bio ✅ vérifié (`wildlens.arteon.be`) ; reste : insights + **suppression manuelle v1 (`Dga8N9Figal`) et v2 (`Dge7hzdBHsS`)** — suppression API bloquée (permission `instagram_manage_contents` manquante)

## TTD — Done (session 2026-11-05)

- [x] 2026-11-05 · Authentification Meta et lectures validées ; procédure Instagram documentée
- [x] 2026-11-05 · Première publication contrôlée sans publier ; diagnostic Ghost et e-mail au support

---

## Historique sessions

| Date | Résumé session | Livrable |
|------|---------------|----------|
| 2026-12-03 | **Reel « Stillness » v3 retenu** — JC désigne v3 (`DgfEdcTBwfa`) comme keeper ; suppression API v1+v2 **bloquée** (`(#10) Insufficient permissions` → permission `instagram_manage_contents` manquante, distincte de `instagram_content_publish`) ; sous-commande `delete` ajoutée à `scripts/instagram_post.py` ; **v1 + v2 à supprimer manuellement** dans l'app | `scripts/instagram_post.py` |
| 2026-12-03 | **Thème Ghost mobile resserré** — espacement vertical harmonisé + doublon excerpt/thème retiré + masthead mobile masqué → sommaire remonté de 1101 px à 663 px (visible au 1ᵉʳ écran iPhone) ; thème v1.1.0 packagé (`wildlens-arteon.zip`) prêt à upload | `wildlens/theme/wildlens-arteon/` |
| 2026-12-01 | **Ghost : édition #1 restructurée repoussée + ordre corrigé** — contenu v3 (3 sections, mots-clés en fin, Constat unifié) poussé via Admin API (`?source=html`) ; **édition #1 passée en featured** ; **édition #3 repassée en draft** (photo Cadre + Constat à combler avant repub) | `wildlens.arteon.be` |
| 2026-12-01 | **Reel « Stillness » publié sur Instagram** — légende « L'affût est un chemin, pas un arrêt. ❄️ », couverture auto, vidéo hébergée sur VPS (`https://wildlens.arteon.be/reels/wl-reel_20261128_stillness_fr_v1.mp4`), `instagram_post.py` étendu (sous-commande `reel`) | `instagram.com/reel/Dga8N9Figal/`, `scripts/instagram_post.py` |
| 2026-12-01 | **Annexe suite — 48 captures inbox restantes analysées** (OCR) : 4 sources nouvelles (`@ai.byarsh`, `@seb.ai`, `@ibraviz.ai`, `@startup.snack`) + bruit growth écarté ; pistes : Instagram Edits sur Mac (à confirmer), trial reels, Filmmaker Prompt Framework | `wildlens/video/analyse-captures-inbox-suite.md` |
| 2026-11-30 | Presets WildLens ajoutés depuis 3 transcripts : NB Yarrow Contraste/Sepia (global) + Vignette radiale-M (+masks.yaml) ; doublon Dramatic-Wildlife retiré (existe en presets-argus) ; convention `-M` d'Argus appliquée | `02_PHOTO/edition/presets-naturaliste/`, `TEAM_Inbox/2026-11-29_dobby_analyse-transcript-*.md` |
| 2026-11-29 | **Pilote vidéo édition #1 rendu et contrôlé techniquement** — master 16:9 de 197,52 s et vertical natif de 37,20 s ; voix Brian, sous-titres incrustés, ambiances distinctes ; contrôle visuel ponctuel sur 11 frames ; écoute intégrale, revue humaine, confirmation des graines et publication toujours ouvertes. Le benchmark des autres outils reste documentaire ; temps humain et taux d'automatisation non mesurés | `wildlens/video/edition-01/etat-pilote.md`, `wildlens/video/edition-01/renders/`, `wildlens/video/edition-01/controle-rendu.json` |
| 2026-11-29 | **Stratégie vidéo sonore proposée** — chaîne numéros/essais/PowerPoint → master → déclinaisons ; 27 captures classées ; contrat YAML ; cible >90 % limitée à la consolidation répétitive et non mesurée ; état des anciens documents vidéo réconcilié ; aucune publication | `wildlens/video/strategie-creation-video.md`, `wildlens/video/analyse-captures-inbox.md`, `wildlens/video/sources-web.md`, `wildlens/video/modele-paquet-video.yaml` |
| 2026-11-28 | **Reel « Stillness » finalisé** (5 blocs, Space Grotesk Bold, CTA rouge-orange, musique « Hiver des Souffles Sauvages ») + gabarit `gabarit-reel.md` + règle multilingue (EN en réserve) | `wildlens/instagram/reels/wl-reel_20261128_stillness_fr_v1.mp4`, `wildlens/instagram/gabarit-reel.md` |
| 2026-11-28 | Workflow de montage des reels WildLens sur CapCut (JC trouve DaVinci Resolve trop lourd) — 9:16, structure 4 blocs, gabarit texte, sous-titres, musique, export, checklist 7 points + plan 10 min + gabarit duplicable | `TEAM_Inbox/2026-11-28_miel_workflow-montage-reels-wildlens.md` |
| 2026-11-24 | Restructuration WildLens 4→3 sections (panel lecteurs) : éditions 1-4 adaptées, mots-clés en fin, anciennes versions archivées ; architecture v3 + procédure + script weekly mis à jour | wildlens/editions/fr/, wildlens/ref/architecture-editoriale-v2.md, scripts/wildlens_weekly.py |
| 2026-11-23 | Skill `voix-jc` créé + validé sur #4 ; réécriture voix JC de #1/#2/#3 (fichiers `-voix-jc.md`) ; 4 PDF générés + imprimés EPSON (recto) | `skills/voix-jc/`, `wildlens/editions/fr/*-voix-jc.md`, `TEAM_Inbox/2026-11-23_dobby_finalisation-voix-jc-editions-123.md` |
| 2026-11-22 | Template v2 réconcilié (4 sections), procédure de rédaction + double-check Ghost/Markdown, #4 rédigée (pigeon ramier + Constat tourterelle), #2 corrigée, #3 assumée, outil `bin/wildlens-ghost-pdf` + 4 PDF + impression | `wildlens/ref/procedure-redaction-edition.md`, `wildlens/editions/fr/wildlens-edition-4-pigeon-ramier.md`, `bin/wildlens-ghost-pdf`, `scripts/wildlens_weekly.py`, `strategy/plan-action-wildlens.md` |
| 2026-11-20 | Renumérotation Ghost résolue (#4→#1) + nettoyage structure 02_PHOTO/edition + **pivot FR** (3 éditions traduites, thème FR, locale fr) + clipper iPad→inbox | `wildlens/editions/final/`, `wildlens/editions/fr/`, `bin/pka-clip-pull`, `_local/launchd-plists/com.dobby.pka-clip-pull.plist` |
| 2026-11-15 | Presets 36 XMP + slider proportionnel MCP + étude L'Instant Lu (conseil NO-GO/recadrage) + recensement marché + cartographie fonctionnelle + VPS Hostinger créé | `presets-naturaliste/`, `_local/lightroom-mcp/scripts/looks.mjs`, `strength_server.mjs`, `strategy/recensement-presets-xmp-animaliere.md`, `strategy/cartographie-fonctionnelle-presets.md`, `strategy/plan-reorientation-instant-lu.md` |
| 2026-11-15 | Renumérotation éditions, décision self-host Hostinger, achat VPS + installation Ghost ; recherche mails Gandi (orban45.be identifiée) | `wildlens/runbook-ghost-selfhost-hostinger.md`, `wildlens/editions/_archive/` |
| 2026-11-05 | Instagram préparé sans publication ; Ghost diagnostiqué puis mis en pause après e-mail au support | `docs/procedure-acces-instagram-wildlens.md`, `wildlens/instagram-launch-kit.md` |
| 2026-10-24 | Positionnement éditorial différencié, launchd réactivé et édition #5 rédigée | `wildlens/instagram-launch-kit.md` |
| 2026-07-02 | Restructuration 3 projets photo, WildLens promu, INDEX croisés | — |

---

## Liens

- INDEX : `03_PROJECTS/02_PHOTO/edition/INDEX.md`
- WildLens INDEX : `03_PROJECTS/02_PHOTO/edition/wildlens/INDEX.md`
- Stratégie vidéo proposée : `03_PROJECTS/02_PHOTO/edition/wildlens/video/strategie-creation-video.md`
- Executive summary interne (chantiers / ordre / gardes-fous) : `strategy/arteon-executive-summary.md`
- Plan « produit fini » WildLens : `strategy/plan-wildlens-produit-fini.md`
- Roadmap : 13 étapes, 4 ✅, 8 ⏳, 1 🔴 (reprise des éditions WildLens)

---

*Fichier maintenu par Dobby 🦉 via le skill `pka-thread-file`.*