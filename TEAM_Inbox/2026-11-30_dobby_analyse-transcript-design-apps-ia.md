# Analyse transcript — « Vos apps IA ont l'air cheap ? Voici la solution »

- **Analyste** : Dobby 🦉
- **Date** : 2026-11-30
- **Source** : Shubham SHARMA — https://www.youtube.com/watch?v=LZjwk2rRbK0
- **Durée** : 15:23 · Français · sous-titres YouTube (1064 segments, dédupliqués)
- **Transcript brut** : `JCH_Inbox/03_PROJECTS/01_AI_IT_TOOLS/99_REFERENCES/design-apps-ia-anti-slop_2026-11-30/2026-11-30_transcript-vos-apps-ia-ont-l-air-cheap-voici-la-solution.md`

---

## 1. Comprendre

**Nature** : vidéo tutorielle YouTube (créateur de contenu IA / Claude Code, chaîne Shubham Sharma, FR). Positionnement « builder » : montre aux non-designers comment faire des apps IA qui n'ont pas le look générique.

**Thèse** : les apps générées par IA ont toutes le même rendu médiocre (« AI slop » : fond crème, police bizarre, cartes arrondies) parce que l'agent reconstruit chaque bouton/carte/animation de zéro — il produit donc la *moyenne* d'internet. La solution n'est pas d'être designer, mais de donner à l'agent **un vocabulaire de designer (skills)** + **des composants déjà faits (bibliothèques UI)** au lieu de le laisser tout réinventer.

**Points clés** (outils listés dans l'ordre) :

Skills (« recettes ») :
1. **Taste** — skill qui donne du « goût » à l'agent : direction artistique, choix d'images, tests navigateur, itération jusqu'à un rendu non-IA. Claim : 118 k étoiles GitHub.
2. **Impeccable** — méta-skill (utilisé 1,5 an par l'auteur). Vocabulaire designer complet : police, espacements, accessibilité, détecteur d'« AI slop », cycle d'itération. Sous-commandes citées : Shape, Evaluate, Distill, Clarify, Polish. Fichier standard `design.md` pour la cohérence long terme. Install : `npx impeccable install`.
3. **UI Skills** — bibliothèque de skills de design (dont un skill installé par défaut dans Claude Code).

Bibliothèques UI (« ingrédients ») :
4. **Shadcn** (shadcn/ui) — la base, la plus utilisée (Lovable, Bolt, Replit, Claude Code, Codex), mais rend tout homogène. À connaître, pas à copier pour se différencier.
5. **Fluid Functionalism** — designer Mika Tuoyar, ~1200 étoiles, « plus fluide » que Shadcn (subtilités de micro-interactions).
6. **Madi UI** — plus « funky », beaucoup d'animations. À utiliser avec parcimonie.
7. **Aceternity UI** — composants + blocs/pages entières déjà faits, spectaculaires.
8. **React Bits** (reactbits.dev) — React uniquement, composants « shiny » open source (carrousels circulaires, textes animés).
9. **UI Universe** — petits éléments (boutons…), contributions communautaires.
10. **[nom non capté]** — composants « originaux/décalés » (folder Mac, voice note animée).

Bibliothèques d'animation (« épices », SVG, pas des vidéos) :
11. **[nom non capté]** — scroll-triggered (effets texte/interaction au scroll, ex. site de whisky).
12. **Motion** (ex-Framer Motion) — pur player de l'animation, le « concurrent ».

Marché de composants :
13. **[nom non capté]** — marketplace de composants (backgrounds, pages feature, pages pricing), gratuit + payant.

**Clarification** : l'auteur parle de **web apps** (navigateur), pas d'apps mobiles natives.

**Conseil final** : rester sobre — base Shadcn/Fluid Function, ajouter des éléments « shiny » un à un, pas partout.

---

## 2. Confirmer (fact-check)

- ✅ **Établi** (corroboré par sources externes) :
  - **Impeccable** — skill design open source Apache 2.0 par **Paul Bakaus** (créateur de jQuery UI), publié `pbakaus/impeccable`. ~24 commandes réelles : shape, critique, audit, polish, bolder, quieter, distill, harden, onboard, animate, colorize, typeset, layout, delight, overdrive, clarify, adapt, optimize, live, init, document, extract (+ craft déprécié). S'appuie sur `PRODUCT.md` / `DESIGN.md`. Détecteur anti-slop (`impeccable detect`). La vidéo est fidèle sur la substance.
  - **Shadcn, Aceternity UI, React Bits, Motion (Framer Motion)** — bibliothèques réelles et actives.
  - **Marché de composants** → très probablement **21st.dev** (marketplace React/shadcn, freemium, « pages feature/pricing », Pro ~16–20 $/mois). Correspond exactement à la description « marché, gratuit + payant ».

- ⚠️ **Affirmé par l'auteur** (plausible, non re-vérifié) :
  - **Taste** — « 118 k étoiles GitHub » non confirmé.
  - **Fluid Functionalism** — nom exact et « 1200 étoiles » non re-vérifiés (projet jeune, peu connu).
  - **Madi UI**, **UI Universe** — peu documentés.
  - Le skill « installé par défaut » dans Claude Code (transcrit « Entropic ») — nom incertain.

- ❓ **Non capté / incertain** — 3 noms affichés à l'écran, absents des sous-titres :
  - Bibliothèque « composants décalés » (folder Mac, voice note) — candidats : **UI Verse** (uiverse.io) / Cult UI / Magic UI.
  - Bibliothèque d'animation scroll — candidat probable : **Animata** (MIT, scroll patterns, s'appuie sur Motion) ; alternatif Lenis.
  - Le marché de composants = **21st.dev** (confiance haute, voir ✅).

  → À compléter en lisant la description YouTube (les liens sont listés sous la vidéo).

---

## 3. Conseiller

**Routing** : `JCH_Inbox/03_PROJECTS/01_AI_IT_TOOLS/99_REFERENCES/design-apps-ia-anti-slop_2026-11-30/`

**Impact croisé** :
- 🔴 **02_ARTEON + WildLens** — JC construit `wildlens.arteon.be` (Ghost). Ce contenu est directement actionnable pour sortir du look « template » : Impeccable + base Shadcn/Fluid + éléments Aceternity/React Bits. Priorité la plus forte.
- 🟡 **01_AI_IT_TOOLS** — veille outils IA (routing principal, à indexer dans outils-index).
- 🟢 **05_PHOTO_AI_JURY / 06_PHOTO_NATURE** — les dashboards HTML existants (`keyword_gallery.html`) gagneraient au même traitement.
- ⚪ Autres projets — non touchés.

**Captures de connaissance** (idées atomiques, candidats table `knowledge`) :
1. L'« AI slop » vient de ce que l'agent reconstruit chaque composant de zéro → il produit la moyenne d'internet.
2. Le levier anti-slop = donner un vocabulaire de designer (skills) + des composants existants (bibliothèques UI) au lieu de laisser réinventer.
3. Principe de sobriété : base neutre (Shadcn/Fluid) + éléments « shiny » parcimonieux.
4. Impeccable = méta-skill design avec `design.md` (cohérence long terme) + détecteur anti-slop automatisable.

**Actions proposées** :
- **P1** — Dobby : tester `npx impeccable install` sur le site WildLens/Arteon pour lever le look « template Ghost » (en dry-run d'abord).
- **P2** — Dobby/Forge : référencer Impeccable, Aceternity, React Bits, Motion, 21st.dev dans `docs/system/outils-index.md` (catégorie design/dev IA).
- **P2** — Dobby : compléter les 3 noms manquants depuis la description YouTube de la vidéo.
