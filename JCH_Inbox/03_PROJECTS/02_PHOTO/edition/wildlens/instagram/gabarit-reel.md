# Gabarit — Reel WildLens (v1 · figé 2026-11-28)

> Gabarit proposé systématiquement à la création d'un nouveau reel WildLens.
> Issu des décisions figées sur le reel « Stillness » (28/11). Référence rendue : `reels/wl-reel_20261128_stillness_fr_v1.mp4`.

## 0. Champs à remplir (avant rendu)

| Champ | Exemple (Stillness) |
|---|---|
| slug | `stillness` |
| date | `2026-11-28` |
| image source | `tmp/wildlens-instagram-opening/robin.jpg` |
| musique | `Hiver des Souffles Sauvages` (bibliothèque JC) |
| segment musique | `10–25 s` |

## 1. Texte (5 blocs)

| Bloc | Timing | Texte |
|---|---|---|
| Hook | 0,5 → 4,7 s | « … » |
| DÉV a | 4,5 → 11,2 s | « … » |
| DÉV b | 4,5 → 11,2 s | « … » |
| Payoff | 11,0 → 14,0 s | « … » |
| CTA | 13,8 → 15,0 s | « S'abonner — lien en bio » *(fixe)* |

Règles d'écriture :
- **Hook** = l'image la plus forte + 1 seule ligne (≤ 8 mots). Il nomme, il ne promet pas d'astuce.
- **DÉV a/b** = le fait naturaliste, au présent, sans l'expliquer.
- **Payoff** = le pic, la thèse du reel.
- **CTA** = fixe, ne change pas.

## 2. Spécifications figées

- **Format** : 9:16 · 1080×1920 · 30 fps · ~15 s (15–22 s accepté).
- **Police** : Space Grotesk — **Bold partout**.
- **Couleurs** : gris foncé `#262421` (texte **et** CTA, plus d'orange) · halo clair ivoire derrière le texte (v2, retours 03/12).
- **Bandeaux (fond flouté)** : assombris ×0,5 (`ImageEnhance.Brightness`) — v2, retours 03/12.
- **Tailles** : Hook 46 · DÉV 30 · Payoff 42 · CTA 42.
- **Positions (centre Y)** : Hook juste au-dessus du bord photo (~525 pour 1440×1018) · DÉV a 1250 · DÉV b 1300 · Payoff 1280 · CTA 1280.
- **Zones sûres** : rien sous y=1500 (420 px bas masqués par Instagram) · rien au-dessus de y=250.
- **Largeur max** d'une ligne : 1060 px (sinon réduire la taille ou couper).

## 3. Son

- **Source** : bibliothèque JC (`~/Music/.../hifisoundtechnician703/`) ou son de terrain.
- **Niveau** : ~ −38 dB moyen (fond discret).
- **Fondu** : entrée 1,5 s · sortie 3 s (démarre ~12 s).
- **Traçabilité** : noter la source (titre + licence).

## 4. Pipeline de rendu

1. Adapter `make_stillness_v2.py` (texte, timings, image, OUT) → rend `*-silent.mp4`.
2. Mixer :
   ```
   ffmpeg -y -i <slug>-silent.mp4 -ss <seg> -t 15 -i "<musique>" \
     -map 0:v -map 1:a -af "volume=<gain>,afade=t=in:st=0:d=1.5,afade=t=out:st=12:d=3" \
     -c:v copy -c:a aac -b:a 160k -t 15 <slug>.mp4
   ```
3. Vérifier : `ffprobe` (1080×1920 · 30 fps · 15 s) + `volumedetect` (~−38 dB).

## 5. Nommage & rangement

- `wl-reel_AAAAMMJJ_<slug>_fr_v<N>.mp4` → `wildlens/instagram/reels/`.
- Ne jamais écraser une version ; le fichier publié porte le suffixe `_MASTER`.

## 6. Checklist avant publication

- [ ] Format 9:16 · 1080×1920 · 15–22 s · H.264.
- [ ] Hook en première frame, image forte + 1 ligne.
- [ ] Texte dans les zones sûres (positions §2), tout en Bold ivoire, CTA rouge-orange.
- [ ] Son ~−38 dB, fondu entrée/sortie, source tracée.
- [ ] Nommage `wl-reel_…_fr_vN.mp4`, rangé dans `reels/`.
- [ ] Validation JC avant publication (aucune publication sans accord explicite).

---
## 7. Version multilingue (règle figée 28/11)

- **FR = langue de publication** (pivot 19/11).
- **EN produite en parallèle** de chaque reel : même image/structure, texte traduit par Jade, nommée `wl-reel_AAAAMMJJ_<slug>_en_vN.mp4`, stockée en réserve.
- **Publication EN gelée** jusqu'à traction FR (engagement / abonnés qualifiés). À ce moment-là : EN publiée **une semaine après** la FR, sur le même compte ou un compte EN dédié (à trancher alors).
- **IT** : après l'EN, même logique.

---

*Gabarit maintenu par Dobby 🦉 — à mettre à jour quand une décision de format change.*
