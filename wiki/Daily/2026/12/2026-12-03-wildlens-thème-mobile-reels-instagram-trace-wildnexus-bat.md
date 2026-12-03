---
date: 2026-12-03
tags: [daily, PKA, session]
type: daily
status: active
---

# 2026-12-03 — WildLens thème mobile + reels Instagram + trace WILDNEXUS_BAT

## Session — 23:54 — WildLens thème mobile + reels Instagram + trace WILDNEXUS_BAT

### Contexte
- Modèle : deepseek
- Projet : ARTEON

### Résumé
Session WildLens/ARTEON + WILDNEXUS : resserrement du thème Ghost mobile (sommaire remonté de 1101→663 px, visible au 1er écran iPhone), gestion des reels Instagram (v3 retenu, v1+v2 à supprimer manuellement, sous-commandes de gestion ajoutées au script) et création de la trace WILDNEXUS_BAT (référence détecteurs de chauves-souris).

### Actions
- Thème Ghost mobile resserré (style.css) : sommaire remonté de 1101→663 px (visible au 1er écran iPhone) ; doublon excerpt/thème supprimé (index.hbs + post.hbs) ; masthead mobile redondant masqué ; thème v1.1.0 packagé (wildlens-arteon.zip).
- Instagram : visibilité des reels vérifiée (public) ; sous-commandes delete / account-insights / comments / comment-reply ajoutées à scripts/instagram_post.py ; permissions manquantes documentées (instagram_manage_contents, instagram_manage_comments).
- WILDNEXUS_BAT : dossier de trace créé (03_WILDNEXUS/WILDNEXUS_BAT/) + README consolidé (fabrication, broches, coût ~45 €, dimensions, sources, vidéos) + pointeur dans la carte de convergence.
- thread-arteon.md mis à jour (reel v3, TTD permissions Instagram).

### Décisions
- Reel « Stillness » v3 (DgfEdcTBwfa) = keeper ; v1 (Dga8N9Figal) + v2 (Dge7hzdBHsS) à supprimer manuellement (API bloquée : permission instagram_manage_contents manquante).
- Thème mobile : masquer le masthead redondant (l'en-tête sert de masthead).
- WILDNEXUS_BAT = simple référence (pas un sous-projet).

### Prochaines étapes
- Uploader le thème Ghost (wildlens-arteon.zip) via Settings → Design.
- Supprimer manuellement les reels v1 + v2 dans l'app Instagram.
- Débloquer instagram_manage_comments + instagram_manage_contents (Meta Developer Dashboard) → active comment-reply et delete.
