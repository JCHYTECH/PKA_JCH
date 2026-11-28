# WildLens — Mini-workflow de montage des reels sur CapCut

> Miel 🐝 — 2026-11-28. Livrable exécutable par JC (non-monteur), du premier import à l'export.
> Cible : CapCut **version gratuite** sur macOS. Aucune option payante n'est une dépendance obligatoire : les rares cas où une option peut être réservée au plan Pro sont signalés, avec la solution de repli gratuite.
> Objectif de temps : **10 minutes** montre en main.
> Base : `wildlens/instagram/reel-scripts-v1.md` (scripts), `formats-viraux.md` (structures), `calendrier-naturaliste.md` (déclencheurs), plan de conversion du 26/11 (CTA), charte `pka-brand-identity`.

---

## 0. La règle avant tout

Un reel WildLens n'est **pas** un montage. C'est **une image forte + une phrase juste + une invitation**. Si tu hésites entre ajouter un effet et retirer un mot, retire le mot.

Le montage ne doit jamais se voir. Ce qui doit s'entendre : le vent, un pas, un silence.

---

## 1. Format cible

| Paramètre | Valeur | Où le régler dans CapCut |
|---|---|---|
| Ratio | **9:16** | bouton **Ratio** sous l'aperçu → 9:16 — **avant** de monter |
| Résolution | **1080 × 1920** | automatique dès que le ratio est 9:16 |
| Durée cible | **15 à 22 s** (viser 18 s) | 12–25 s acceptable, jamais > 30 s |
| Cadence de coupe | **1 coupe toutes les 2 à 4 s** → 6 à 9 plans pour 18 s | outil **Split** (Cmd+B) |
| Première coupe | **pas avant 2,5 s** (le hook doit pouvoir se lire) | — |
| Dernière image | **tenir 1,5 s minimum** (lecture du CTA) | — |
| Cadence du projet | **30 fps** — ou 25 fps si TOUS tes rushes sont en 25 (ne jamais mélanger) | réglages du projet, à la création |
| Transitions | **0 à 1 maximum**, en coupe franche si possible | onglet **Transitions** |

**Trois interdits de cadence :**

1. Pas de zoom / punch-in artificiel pour « dynamiser » : l'image animalière porte déjà le mouvement.
2. Pas de transition « flash / glitch / whoosh » : hors charte.
3. Pas de coupe pendant le CTA.

> Référence maison : le reel « Stillness » déjà produit (`tmp/wildlens-instagram/stillness-reel.mp4`) est en 1080×1920, 15 s, 30 fps — bon gabarit technique. Voir le correctif de position de texte en §3.2.

---

## 2. Structure d'un reel en 4 blocs (+ 1 option)

Durée de référence : **18 s**.

### Bloc 1 — HOOK · 0 → 3 s

- **L'image la plus forte du rush**, plein cadre. Aucun logo, aucun générique, aucune intro.
- **1 seule ligne de texte** à l'écran (≤ 6 mots), posée dès la première frame (ou fondu de 0,3 s max).
- Le hook ne pose pas de question rhétorique et ne promet pas d'astuce. Il **nomme**.
- Exemples validés (voix du manifeste) :
  - `Le drift, nommé : l'immobilité.`
  - `Ce cliché a demandé trois jours. Et six secondes.`
  - `Un papillon au soleil ne se repose pas. Il se recharge.`

### Bloc 2 — DÉVELOPPEMENT · 3 → 9 s

- **2 ou 3 plans**, 2 à 3 s chacun : le plan large, puis un détail (œil, plume, écorce, lumière rasante).
- 1 ligne de texte maximum, sur l'axe des sous-titres (§4).
- C'est ici que se dit le contexte de la prise ou le fait naturaliste — **sans l'expliquer**. L'audience apprend par l'observation, pas par la leçon.

### Bloc 3 — PAYOFF · 9 → 15 s

- Le pic : le sujet se tourne, il décolle, la lumière bascule, l'action se produit.
- **Le plan le plus long du reel** (3 à 4 s), presque immobile — c'est le contraste qui fait l'effet.
- 1 ligne de texte : la phrase la plus forte du script (`Seule l'intention peut le dire.`).

### Bloc 4 — CTA · 15 → 18 s

- Écran final : la phrase de clôture **puis** l'invitation.
- CTA texte, une seule ligne, jamais en premier :
  - FR : `S'abonner → lien en bio`
  - EN : `Subscribe — link in bio`
  - Variante site : `wildlens.arteon.be`
- CTA parlé (si voix-off) : **à la toute fin**, jamais au début.
- Tenir l'écran **1,5 s** après l'apparition du CTA.

### Bloc 5 (optionnel) — LA BOUCLE (gratuit, efficace)

Termine sur un cadre **proche du premier** (même lumière, même cadrage). Instagram rejoue le reel automatiquement : la boucle allonge la durée de visionnage sans une seconde de travail en plus. Coût : 0 s, juste le bon choix de plan à l'import.

**Ce qui n'entre pas dans un reel WildLens** : logo animé en intro, texte qui explique ce qu'on voit, emoji dans le hook, musique qui « pompe », deux langues dans le même reel.

---

## 3. Gabarit de texte

### 3.1 Polices (charte `pka-brand-identity`)

| Usage | Police | Graisse | Note |
|---|---|---|---|
| Hook / payoff / CTA | **Space Grotesk** | Bold ou SemiBold | la seule police titre autorisée |
| Citation, accent, italique | **Lora** | Italic | pour une ligne de développement qui doit « respirer » |
| Chiffres / données (rare) | **IBM Plex Mono** | Regular | ex. `3 jours · 6 secondes` |

**Installation (une fois, 2 minutes) :**

1. Télécharge Space Grotesk et Lora sur `fonts.google.com` (licence OFL : gratuite, usage commercial autorisé) → **Download family** → dézippe.
2. Double-clique le fichier `.ttf` → **Font Book** s'ouvre → **Installer**.
3. **Quitte CapCut (Cmd+Q) puis relance-le** : CapCut reprend la bibliothèque de polices du Mac. La police apparaît dans le sélecteur de police du texte, dans la section des **polices système** (souvent en fin de liste : fais défiler jusqu'en bas).

**Repli si la police n'apparaît pas** : prends une grotesque géométrique intégrée à CapCut — sans empattement, ni script, ni condensée « influenceur ». Interdits explicites : Playfair, script manuscrite, condensé ultra-étroit type affiche de film.

### 3.2 Tailles et positions (canvas 1080 × 1920)

Zones sûres Instagram, mesures de référence sur 1080 × 1920 :

| Bande | Pixels à éviter | Ce qui s'y trouve |
|---|---|---|
| Haut | **0 → 250** | nom du compte, audio, bouton Suivre |
| Bas | **1500 → 1920** | légende, profil, audio |
| Droite | **130 px** | colonne like / commentaire / partage |
| Gauche | **60 px** | bord de l'écran |

→ **Bande utile : y = 250 → 1500.** Largeur de texte max : **880 px** (≈ 100 px de marge de chaque côté).

Positionnement dans CapCut : panneau **Basic** du texte → champ **Position**. Le zéro de l'axe vertical est le **centre** de l'image (y = 960). D'où :

| Élément | Position Y (CapCut) | Centre réel | Taille relative |
|---|---|---|---|
| Hook | **−480** | y ≈ 480 px | la ligne occupe **60 à 85 %** de la largeur, **une seule ligne** |
| Développement / sous-titres | **+320** | y ≈ 1280 px | ≈ 60 % de la taille du hook |
| Payoff | **+320** (même axe) | y ≈ 1280 px | même taille que le hook |
| CTA final | **+340** | y ≈ 1300 px | taille du sous-titre, **jamais plus gros que le hook** |

**Repère de calibrage** : si ta ligne dépasse **28 caractères**, elle est trop longue ou trop grosse — coupe la phrase plutôt que de réduire la police jusqu'à l'illisible sur un téléphone.

### 3.3 Couleurs (charte)

- Sur image sombre : texte **Ivoire `#F8F5F0`**. Jamais de blanc pur `#FFFFFF`.
- Sur image claire (neige, ciel, brume) : **Noir Terrain `#0D0B09`** avec un fond `#0D0B09` à **65 %** d'opacité, **coins droits** (rayon 0 — Arteon est net, jamais arrondi).
- Accent, avec parcimonie, sur **un seul mot** du reel : **Vert Terrain `#3D5A3E`** (WildLens) ou **Ocre Lumière `#C17F3A`**.
- Contour (Stroke) : `0` sur fond uni ; `2 px` Noir Terrain si l'image est chargée.
- Ombre : désactivée, ou 30 % d'opacité maximum.

### 3.4 Ton de voix (à tenir dans chaque texte)

- Phrases **courtes, déclaratives**, sans point d'exclamation.
- On **nomme** (« le drift, nommé ») ; on ne vend pas, on ne donne pas de leçon.
- Une idée par écran. Un écran = une ligne.
- Pas d'emoji dans le hook ; **un seul emoji** dans toute la vidéo, et seulement s'il porte du sens (📩 pour la lettre).
- **Une seule langue par reel** — FR par défaut (newsletter FR), EN en réserve.

---

## 4. Preset de sous-titres (autocaptions)

**Point de vigilance version gratuite** : la fonction **Auto captions** (onglet **Text** → **Auto captions** → langue → *Create*) est, selon les versions et les régions, parfois réservée au plan Pro. Elle n'est donc **pas** une dépendance acceptable.

### Route A — sans autocaptions (gratuite, garantie, recommandée pour WildLens)

Un reel WildLens contient **2 à 4 lignes de texte en tout**. Les taper à la main prend 2 minutes et rend mieux qu'une transcription automatique.

1. Onglet **Text** → **Add text** (texte par défaut).
2. Tape la ligne, applique le style ci-dessous, place-la sur la timeline avec la durée exacte de la phrase.
3. **Duplique le calque** (clic droit → *Duplicate*, ou Cmd+C / Cmd+V) pour chaque ligne suivante : tu conserves police, couleur, taille et position — tu ne changes que le contenu. **C'est ça, le preset.**

### Route B — si Auto captions est disponible gratuitement chez toi

**Text** → **Auto captions** → langue (**Français** / **English**) → *Create* → puis applique le style **à toute la piste d'un coup** (sélectionne le bloc de sous-titres : le style s'applique à l'ensemble). Corrige les 2–3 erreurs de transcription à la main.

### Le preset, dans les deux cas

| Réglage | Valeur |
|---|---|
| Police | **Space Grotesk**, Medium ou SemiBold |
| Couleur du texte | **Ivoire `#F8F5F0`** |
| Fond (Background) | **Noir Terrain `#0D0B09`**, opacité **65 %**, **coins droits** (rayon 0), marge intérieure ≈ 12 px |
| Contour | 0 px (le fond suffit) |
| Position | centré horizontalement, **Position Y = +320** (y ≈ 1280 px) — au-dessus des 420 px masqués du bas |
| Lignes | **2 maximum**, ≈ 28 caractères par ligne |
| Animation | **aucune**, ou un *Fade in* de 0,1 s. Jamais de mot-par-mot type *Bounce*, jamais de sous-titre qui danse |
| Cas difficile | Sur neige ou ciel, c'est le fond à 65 % qui garantit la lisibilité — ne le retire pas |

**Décision de marque** : pas de sous-titres « un mot à la fois » en gros au centre. C'est le code des reels de croissance. WildLens est un journal, pas un compte de growth.

### Correctif à appliquer au reel « Stillness » déjà produit

Son texte est posé à **y ≈ 1580 px** (calcul `H − 340` dans `make_stillness.py`), donc **dans la bande basse masquée par Instagram (1500 → 1920)**, en Arial Bold et gris `#3A3A3A` — hors charte. Deux corrections pour la version suivante : remonter à **y ≈ 1280 (Position Y = +320)** et passer en **Space Grotesk / Ivoire**. En revanche les 15 s, le 1080×1920 et le 30 fps sont bons.

---

## 5. Musique et son

### 5.1 Type conseillé (par ordre de préférence)

1. **Le son du terrain, enregistré par toi.** Vent, feuilles, eau, pas dans la neige, silence d'affût. 30 s au dictaphone de l'iPhone, importé dans CapCut : 100 % libre de droits — et c'est exactement la voix de WildLens.
2. **Nappe ambiante / drone léger** : 60–80 BPM, sans percussion, sans montée.
3. **Instrument feutré** (piano, guitare classique, cordes tenues). Jamais de beat électronique, jamais de drop.

Interdits : trap, « whoosh » de transition, sons d'effet CapCut, musique de tendance TikTok, voix synthétique.

> Le script de référence le dit déjà : *« Son : ambiant (vent, pas, silence) plutôt que musique ; la voix compte plus que le beat. »*

### 5.2 Sourcer sans risque de copyright

| Source | Statut | Règle |
|---|---|---|
| **Tes propres enregistrements** | ✅ sûr | priorité absolue |
| **Pixabay Audio** (`pixabay.com/music`) | ✅ licence large, usage commercial, attribution non exigée | vérifier la mention sur la page du titre |
| **Free Music Archive** | ⚠️ variable | uniquement **CC0** ou **CC BY** ; créditer si CC BY |
| **YouTube Audio Library** | ⚠️ variable | uniquement les titres marqués « Attribution non requise » |
| **Uppbeat (offre gratuite)** | ⚠️ | crédit obligatoire en légende + conserver le code de licence |
| **Bibliothèque « Sons » de CapCut** | ❌ à éviter | licence liée à l'écosystème TikTok/CapCut ; une piste de cette bibliothèque dans un reel Instagram peut déclencher un blocage audio |
| **Audio ajouté dans l'app Instagram** | ✅ couvert par Meta | option B : publier la vidéo montée dans CapCut, puis **ajouter l'audio depuis l'app IG** à la publication (catalogue licencié pour IG). Tu perds le réglage fin du volume, tu gagnes la tranquillité |

**Traçabilité** : note la source de la musique dans le nom du projet CapCut (`terrain`, `pixabay`, `ig`) et garde le lien. Si un reel est contesté, tu dois pouvoir prouver l'origine en 30 secondes.

### 5.3 Volume (réglages CapCut)

| Piste | Volume | Comment |
|---|---|---|
| Voix-off / son du terrain | **100 %** | clip sélectionné → **Volume** |
| Musique | **20 à 35 %** | soit ≈ −14 à −18 dB sous la voix ; sans voix-off, 40 à 50 % |
| Fondus | **Fade in 0,5 s / Fade out 1,0 s** | panneau **Audio** du clip de musique |
| Pic global | **≤ −3 dB** | écoute au casque : jamais de saturation |

**Le test qui compte** : écoute le reel **sur le haut-parleur du téléphone**, pas au casque. C'est ainsi que 90 % de l'audience l'entendra. Si la musique masque le vent ou la voix sur le téléphone, baisse encore la musique.

---

## 6. Export

### 6.1 Réglages (bouton **Export**, en haut à droite)

| Champ CapCut | Valeur | Pourquoi |
|---|---|---|
| Titre / nom | voir convention §6.2 | — |
| Format | **MP4** | le plus compatible |
| Résolution | **1080p** (1080 × 1920) | natif vertical Instagram |
| Codec | **H.264** | lecture universelle ; H.265 plus petit mais plus fragile côté apps |
| Cadence | **30 fps** (ou 25 si le projet est en 25) | ne jamais inventer des images |
| Débit (Bitrate) | **Higher** (~12 Mb/s) — Recommended acceptable si source légère | Instagram recompresse : il faut de la marge |
| Espace colorimétrique | **Rec.709 SDR** | pas de HDR |
| Audio | AAC, 128–192 kb/s | — |

### 6.2 Convention de nommage

```
wl-reel_AAAAMMJJ_<slug>_<fr|en>_v<N>.mp4
```

Exemples :

- `wl-reel_20261129_stillness_fr_v1.mp4`
- `wl-reel_20261206_brame_fr_v2.mp4`

Règles :

- **`v1`, `v2`, `v3`** = versions successives. On n'écrase jamais une version : c'est l'historique.
- Le fichier publié est renommé avec le suffixe **`_MASTER`** et **ne bouge plus** : `wl-reel_20261129_stillness_fr_v2_MASTER.mp4`.
- **Le projet CapCut porte exactement le même nom** que le fichier (même slug, même version) : dans 3 mois, tu retrouveras le projet à partir de la vidéo, et inversement.
- Rangement : `02_ARTEON/wildlens/instagram/reels/` — un dossier par reel si le rush est lourd.

### 6.3 Check avant publication (30 secondes, obligatoire)

1. **Lire le fichier exporté hors de CapCut** (QuickTime), son activé : c'est le seul vrai test.
2. **Chercher un watermark** : regarde les quatre coins à 2 endroits différents. S'il y en a un, c'est qu'un élément marqué **Pro** (police, effet, template, sticker) traîne dans le projet → retire-le et réexporte. Le montage décrit ici n'utilise aucun élément Pro.
3. **Première et dernière image** : rien de noir au début (l'affiche du reel, c'est la première frame), et le CTA reste 1,5 s à la fin.
4. **Vérifier la durée** : le lecteur doit afficher 15–22 s.
5. **Tout le texte est dans la bande 250 → 1500 px** — pas de ligne collée au bord bas.
6. **Orthographe** : les 2 à 4 lignes, relues une fois, à voix haute.

---

## 7. Checklist « avant de publier » (7 points)

- [ ] **1. Format** — 9:16, 1080 × 1920, 15–22 s, export MP4/H.264 1080p « Higher ».
- [ ] **2. Hook** — l'image la plus forte EST en première frame, une seule ligne de texte, aucune intro, aucun logo.
- [ ] **3. Une seule idée** — je peux dire en une phrase ce que ce reel nomme. Si j'en ai deux, je coupe.
- [ ] **4. Texte conforme** — Space Grotesk, Ivoire `#F8F5F0` ou Noir Terrain `#0D0B09`, coins droits, hook en haut, sous-titres à y ≈ 1280, rien dans les 250 px du haut ni les 420 px du bas.
- [ ] **5. Son** — je l'ai écouté sur le haut-parleur du téléphone : le vent/la voix passent devant la musique, pas de saturation, pas de piste de la bibliothèque CapCut.
- [ ] **6. CTA** — `S'abonner → lien en bio` (ou `Subscribe — link in bio`) en dernier écran, tenu 1,5 s ; le lien en bio pointe bien sur `https://wildlens.arteon.be/#/portal/signup`.
- [ ] **7. Nom + validation** — fichier nommé `wl-reel_AAAAMMJJ_<slug>_fr_vN.mp4`, zéro watermark, et **validation JC avant `publish --confirm`** : aucune publication sans accord explicite.

---

## 8. Les 10 minutes, minute par minute

| Temps | Ce que tu fais |
|---|---|
| 0:00 – 1:30 | Nouveau projet → **Ratio 9:16** → import des 4 à 8 plans → pose-les dans l'ordre du script |
| 1:30 – 4:00 | Coupure : **Split (Cmd+B)** toutes les 2 à 4 s. Hook gardé 3 s, payoff 3–4 s, CTA 3 s |
| 4:00 – 6:00 | Texte : **Text → Add text** pour le hook, puis *Duplicate* pour les 3 lignes suivantes (style + Position Y) |
| 6:00 – 7:30 | Son : son du terrain ou musique Pixabay, **Volume** à 25–35 %, **Fade out** 1 s |
| 7:30 – 8:30 | Écoute téléphone, ajustement des volumes |
| 8:30 – 10:00 | **Export** 1080p / H.264 / Higher → vérification des 7 points de la §7 |

---

## 9. Le gabarit à construire une seule fois (5 min, un dimanche)

1. Monte le reel de la semaine normalement.
2. Dans l'accueil CapCut, sur la carte du projet → **Duplicate** (ou clic droit → *Duplicate*) : tu obtiens une copie avec **tous les styles de texte, positions et réglages de volume déjà en place**.
3. Renomme la copie `wl-GABARIT`, vide les plans, garde les calques de texte (remplace juste les mots).
4. Chaque semaine : duplique `wl-GABARIT` → renomme `wl-reel_AAAAMMJJ_<slug>_fr_v1` → remplace les plans et les 4 lignes. Le montage devient une tâche de 10 minutes, sans réglage à refaire.

---

## 10. Ce qui reste hors de ce workflow (et pourquoi)

- **La publication automatique** : `scripts/instagram_post.py` est image-only à ce jour ; un reel publié passe par l'app ou `instagram.com` (upload manuel). À traiter côté Dobby/Forge.
- **Les insights et la boucle d'apprentissage** (ajuster hook/durée/musique après chaque reel) : à activer quand le volume atteindra ~1 reel/semaine tenu sur 4 semaines.
- **La voix-off** : ce workflow ne l'impose pas. Les scripts sont écrits pour fonctionner **en texte seul** — le son du terrain suffit. Si tu ajoutes une voix, enregistre-la dans une pièce sans réverbération, à 15 cm du micro de l'iPhone, et garde le texte à l'écran (l'audience regarde sans le son).

---

*Livrable Miel 🐝 — 2026-11-28. Charte : `pka-brand-identity`. À valider par JC avant usage comme gabarit de référence, puis à faire remonter dans le thread ARTEON par Dobby 🦉.*
