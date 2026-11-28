# Synthèse — Sebastian Hardy : machine à reels + formats viraux → WildLens

> Dobby 🦉 — 2026-11-28.
> Source : reels `@sebastianhardy_` (DfR-gDxitna, DfUU9KpjHHT, DfW5yTkEkzg, DfUsbUmDpui), capturés via `scripts/instagram_reel_ocr.py`.
> Contexte : `@sebastianhardy_` = AI-marketing (140 K followers), méthode auto-déclarée « 10 M vues/mois ». À transposer à WildLens **avec adaptation niche + vérification** (il ne parle pas de photo animalière).

---

## 1. La mécanique de Hardy (4 piliers)

1. **STEAL FORMATS** — un agent tire les reels viraux de la niche, les décompose (hook / rythme / payoff), on copie la *structure*.
2. **NEWS SAME DAY** — un agent de recherche veille l'actu chaque matin, le reel est scripté/voisé/monté le jour même.
3. **AGENTS WRITE / EDIT / POST** — un agent par étape, l'humain **approuve** en dernier ressort.
4. **LEARN EVERY 6H** — lit les stats de chaque reel et ajuste le suivant (hook / durée / musique).

## 2. Ce qu'on a déjà (ne pas refaire)

- **Plan conversion 26/11** (`TEAM_Inbox/2026-11-26_miel_plan-conversion-instagram-wildlens.md`) : lien en bio, story « S'abonner », badges, CTA. → couvre la **conversion**, pas la **production** de contenu. Complémentaire, pas redondant.
- **Règle `publish --confirm`** (`docs/procedure-acces-instagram-wildlens.md`) = pilier 3 déjà en place.
- **Voix du manifeste WildLens** = la base pour « copier la structure, jamais les mots ».

## 3. Ce qui est transposable (adapté à la niche wildlife)

- **« News same day » → « moment same day »** : pas d'actu IA, mais l'événement naturaliste du moment (migration, rut, premier gel, lumière d'hiver). Le déclencheur de contenu = **la saison + la météo**, pas la news.
- **Format library** : une bibliothèque de structures prouvées pour la niche wildlife/photo nature.
- **Learn loop** : `scripts/instagram_post.py insights` après chaque post (à activer quand le volume démarre).

## 4. Méthode « formats viraux » — le playbook (reel DfUU9KpjHHT)

1. Tirer les **20 reels les plus vus** de la niche (30 derniers jours).
2. Les grouper par **FORMAT** (hook, durée, payoff), pas par sujet.
3. Reconstruire le **meilleur format** pour notre audience.
4. **Copier la structure, jamais les mots.**

## 5. Actions concrètes

**P0 — cette semaine**
- **A1 — Lancer la recherche « 20 reels viraux niche wildlife/photo »** : outil `instagram_reel_ocr.py` + `web_search` (Tavily) → livrer une bibliothèque de 3–5 formats avec un hook d'exemple chacun. Sortie : `JCH_Inbox/03_PROJECTS/02_ARTEON/wildlens/instagram/formats-viraux.md`.

**P1 — après A1**
- **A2 — Rédiger 3 scripts de reel WildLens** sur les formats retenus, voix du manifeste, CTA « Subscribe — link in bio ».
- **A3 — Calendrier naturaliste** : mapper les déclencheurs saisonniers → planning « moment same day ».

**P2 — quand volume ≥ 1 post/semaine**
- **A4 — Activer la learn loop** : insights post-post, ajuster hook/durée/musique.

## 6. Garde-fous

- « 10 M vues » = claim auto-déclaré, non vérifiable → **viser la régularité + la structure, pas le chiffre**.
- « Copy structure, never words » = garde contre le plagiat, mais **rester dans notre voix** (manifeste), pas la sienne.
- Fréquence réaliste : WildLens est **hebdo** (newsletter du samedi), pas quotidien. **Un reel/semaine suffit pour tester**, cadencé sur l'édition.
