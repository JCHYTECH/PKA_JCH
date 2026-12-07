# Audit Impeccable — Thème WildLens/ARTEON

- **Auditeur** : Dobby 🦉 (démarche Impeccable v4.12.1 appliquée manuellement)
- **Date** : 2026-12-01
- **Cible** : `JCH_Inbox/03_PROJECTS/02_PHOTO/edition/wildlens/theme/wildlens-arteon/`
- **Méthode** : installation réelle du skill (`npx skills add pbakaus/impeccable`), lecture de `SKILL.md` + `reference/craft-floor.md` + `reference/audit.md`, puis application de la grille au thème (5 `.hbs`, `assets/css/style.css`, `package.json`). Contrastes mesurés (WCAG).

---

## Health Score : 11/20 — « Fair / needs work »

| Dimension | Score | Constat |
|---|---|---|
| Accessibility | 2/4 | Contraste texte secondaire < 4.5:1, touch targets < 44px, pas de `prefers-reduced-motion`, pas de skip-link |
| Performance | 3/4 | CSS léger, pas d'animations coûteuses ; images sans `loading="lazy"`, Google Fonts render-blocking |
| Theming | 2/4 | Tokens existants mais incohérents avec la spec (`--ivoire`, `--sans`/`--mono`), `#fff` en dur, token mort |
| Responsive | 2/4 | `max-width` fluide + 1 breakpoint 640px ; touch targets nav/tags < 44px |
| Implementation Integrity | 2/4 | CSS mort, `package.json` `custom_fonts` ≠ Google Fonts en dur, spec typo non livrée |

---

## Findings par sévérité

### P1 — À corriger avant publication

1. **Contraste du texte secondaire < 4.5:1**
   - Localisation : `--gris: #6B6560` sur `--ivoire: #DAD6CC` — ratio mesuré **3.96:1** (WCAG AA exige ≥ 4.5:1 pour le texte normal).
   - Impact : tout le texte secondaire (dates, extraits, nav, footer, abonnement, erreur) est difficile à lire pour les malvoyants et inconfortable pour tous.
   - Cause racine : le token `--ivoire` vaut `#DAD6CC`, mais la spec (commentaire d'en-tête) annonce `#F8F5F0`. Avec `#F8F5F0`, le même `--gris` passe à **5.28:1** → OK.
   - Correction : trancher la valeur de `--ivoire` (recommander `#F8F5F0`), puis ré-étalonner `--sable` (bordures) en conséquence.

2. **Police : la direction typographique annoncée n'est pas livrée**
   - Localisation : en-tête CSS « Titres : Space Grotesk · Corps : Lora · Meta : IBM Plex Mono » vs `:root` (`--sans: Aptos/Inter`, `--mono: SFMono/Consolas`) vs `default.hbs` (charge **Inter** uniquement).
   - Impact : la DA « naturaliste » (Lora en corps, Space Grotesk en titres) n'existe pas en rendu — le site sort en Inter système partout, soit le look générique que la vidéo critiquait.
   - Correction : charger Space Grotesk + Lora + IBM Plex Mono (ou trancher la spec) et aligner `--gh-font-heading` / `--gh-font-body` / `--mono`.

### P2 — Corriger au prochain passage

3. **Touch targets < 44px** (WCAG 2.5.8) : `.site-nav a` (0.78rem sans padding), `.tag` (padding 4×10), `.post-card-link`, `.pagination a`. Sur mobile, cibles trop petites.
4. **Images sans lazy-load** : aucun `loading="lazy"` sur les `<img>` (cartes + feature). Le flux de la home charge toutes les images.
5. **`custom_fonts: true`** dans `package.json` mais polices chargées en dur via Google Fonts — incohérence (le réglage Ghost est inerte).

### P3 — Polish

6. **CSS mort** : token `--ocre` déclaré et jamais utilisé ; bloc `.subscribe form` / `.subscribe input[type="email"]` (le template utilise un `<button data-portal="signup">`, pas un form).
7. **Google Fonts render-blocking** : `<link>` classique ; préférer `preload`/`media="print" onload`.
8. **Flèches Unicode « → »** utilisées comme affordance de lien (pas une vraie icône) — acceptable, mais un SVG dessiné serait plus cohérent avec le craft-floor.

---

## Positifs (à conserver)

- **Parti pris fort et cohérent** : angles nets (`border-radius: 0`), palette naturaliste (ivoire/noir/vert), « la photo porte la couleur ». C'est exactement ce que le craft-floor récompense — un « monde » engagé, pas un assemblage.
- **Tracking maîtrisé** : `letter-spacing` entre -0.02em et -0.03em sur les titres — respecte le plancher -0.04em.
- **Typographie de texte** : `line-height: 1.7`, mesure 760px (~65-70ch) — dans la fourchette du craft-floor.
- **Pas de « AI slop » structurel** : ni kicker/eyebrow, ni gradient text, ni glassmorphism, ni cartes-icônes génériques, ni shadow néobrutaliste.
- **Sémantique correcte** : `header/main/footer/nav/article`, hiérarchie h1→h2→h3 propre.

---

## Actions recommandées (ordre)

1. **[P1]** Restaurer `--ivoire: #F8F5F0` + ré-étalonner `--sable` → règle le contraste d'un coup.
2. **[P1]** Aligner les polices sur la spec (Space Grotesk / Lora / IBM Plex Mono) dans `default.hbs` + `:root`.
3. **[P2]** `loading="lazy"` sur les images non-héro + padding des touch targets (nav, tags, pagination).
4. **[P3]** Nettoyer CSS mort (`--ocre`, `.subscribe form`) + préload des fonts.

---

## Note sécurité (installation du skill)

Le gestionnaire `skills` a installé Impeccable avec un avis **Snyk « Critical Risk »** (1 alerte) sur les scripts (`scripts/impeccable`, scripts live-browser). Le skill exécute un binaire téléchargé et des scripts avec les permissions complètes de l'agent. Pour ce test, **aucun binaire n'a été exécuté** — j'ai appliqué la démarche manuellement (lecture des références). Si JC veut l'utiliser en profondeur avec Claude Code : lire le code des scripts avant, et tester isolé.
