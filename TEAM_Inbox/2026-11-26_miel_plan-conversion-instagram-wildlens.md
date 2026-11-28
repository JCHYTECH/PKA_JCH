# WildLens — Plan de conversion Instagram → Newsletter

> Préparé par Dobby 🦉 le 2026-11-26 (synthèse Miel 🐝 — le relayage sous-agent n'a pas remonté, livrable rédigé par Dobby).
> Objectif : rendre l'abonnement à la newsletter WildLens **facile à trouver** depuis Instagram.
> Principe : Instagram = découverte (audience louée) → convertit vers Ghost (audience possédée).

## État vérifié

- Site Ghost **en ligne** : `https://wildlens.arteon.be/` (HTTP 200), bloc « Recevez WildLens — une édition par semaine, chaque samedi. Gratuit. S'abonner → ».
- URL d'abonnement (Ghost Portal) : `https://wildlens.arteon.be/#/portal/signup`
- Compte : `@wildlens_arteon`. Bio actuelle **sans lien** (reporté à l'ouverture, Ghost était en 404). C'est la cause du feedback « on ne trouve pas l'abonnement ».

---

## 1. Bio finale (≤ 150 caractères) + lien

**Lien en bio :** `https://wildlens.arteon.be/#/portal/signup`

Bio retenue (EN, cohérent avec les légendes du compte) :

```
Wildlife photography, for real. Questions, not tips. The drift, named.
📩 Free weekly letter → link in bio
```

Variante FR (si tu veux cibler l'abonné francophone, la newsletter étant en français) :

```
Wildlife photography, for real. Questions, not tips. The drift, named.
📩 Newsletter gratuite, chaque samedi → lien en bio
```

## 2. Lien en bio — stratégie

- **Lien direct vers le portail** (pas de Linktree pour l'instant) : un seul clic → page d'abonnement. C'est le plus court chemin.
- **Bouton d'action du profil** (compte professionnel) : ajouter un bouton « Email » ou lien externe en complément — mais le lien en bio reste le point de conversion principal.
- Si plus tard tu veux plusieurs destinations (édition du moment + abonnement + presets) → passer à Linktree/Bento, avec « Subscribe » en **premier** lien.

## 3. Story à la une « S'abonner »

- Créer une **story à la une épinglée** en haut du profil, nommée `S'abonner` (ou `Newsletter`).
- Contenu : 1 slide visuelle (badge étiquette ci-dessous) + **sticker lien** vers le portail (cliquable, contrairement aux posts).
- Une seconde slide expliquant la promesse en 1 ligne : « Une édition par semaine, chaque samedi. Gratuit. »
- Cette à la une est visible en permanence sur le profil, même quand le dernier post date.

## 4. Cadence des CTA

- **Chaque légende de post** : dernière ligne = CTA court (`S'abonner → lien en bio`). Ne pas le mettre sur les 100 % des posts ; viser ~1 post sur 2 pour ne pas lasser.
- **Stories** : rappel une fois par semaine (ex. le samedi, jour de l'édition) avec **sticker lien**.
- **Reels** : CTA verbal en fin de voix-off + texte à l'écran « Subscribe — link in bio ».
- **Après chaque édition publiée sur Ghost** : un story « L'édition #N est sortie — s'abonner → » avec sticker lien.

## 5. Incrust sur photo (badge discret)

Règle : **nudge discret, jamais watermark permanent criard** (marque premium naturaliste). Instagram ne rend pas l'incrust cliquable — elle renvoie vers la bio.

- **Où** : coin bas-droit, semi-transparent.
- **Quand** : posts « édito » et annonces, pas sur toutes les photos de nature.
- **Textes proposés** :
  - `S'abonner — lien en bio`
  - `Subscribe — link in bio`
  - `Newsletter gratuite · chaque samedi`

**Badges prêts (PNG transparents)** dans `JCH_Inbox/03_PROJECTS/02_ARTEON/wildlens/instagram/badges/` :
- `badge-sabonner-coin.png` (370×64) — pilule noire « S'abonner — lien en bio »
- `badge-subscribe-coin.png` (362×64) — pilule noire « Subscribe — link in bio »
- `badge-newsletter-etiquette.png` (500×108) — étiquette ivoire + barre verte « Newsletter gratuite / wildlens.arteon.be »

## 6. Trois modèles de légende avec CTA (EN, voix du manifeste)

**Modèle A — édition du jour :**
> This robin fed on seeds that were already there. Nothing offered. It looks baited. It isn't.
> The pixels can't tell the difference. Only the intention can.
> WildLens — one edition a week, every Saturday. Free.
> **Subscribe → link in bio.**

**Modèle B — teaser de thème :**
> Sharpness is not meaning. An AI finds the eye; it doesn't tell you which eye, or why.
> We look at the drift, and we name it.
> **The weekly letter is free → link in bio.**

**Modèle C — rappel direct :**
> We send one honest edition on wildlife photography, every Saturday. No tips, no gear list — questions, and the drift, named.
> **Free. Subscribe → link in bio.**

## 7. Indicateurs de succès

- **Taux de clic lien en bio** (via un raccourcisseur avec compteur, ex. bit.ly, pour tracer les clics réels).
- **Abonnements newsletter** (Ghost admin : nouveaux membres) attribuables à la campagne (paramètre UTM `?utm_source=instagram&utm_medium=bio` sur le lien).
- **Vues de la story à la une « S'abonner »** + **taux de clic du sticker lien**.
- **Conversions** : nouveaux abonnés newsletter / semaine, corrélés aux publications IG.

---

## Ordre de mise en œuvre (aujourd'hui)

1. Mettre le **lien en bio** (`#/portal/signup`) + la **bio** ci-dessus.
2. Créer la **story à la une « S'abonner »** avec sticker lien.
3. Ajouter le **CTA** en fin des prochaines légendes.
4. Poser le **badge** (variante EN ou FR) sur les posts d'annonce.

*Livrable Dobby 🦉 — 2026-11-26.*
