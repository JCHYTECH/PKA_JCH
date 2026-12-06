---
date: 2026-12-06
tags: [daily, PKA, session]
type: daily
status: active
---

# 2026-12-06 — Veille IA cout/puissance + purge Honcho + cartographie marche

## Session — 11:59 — Veille IA cout/puissance + purge Honcho + cartographie marche

### Contexte
- Modèle : deepseek-v4-pro
- Projet : AI_IT_TOOLS

### Résumé
Session de veille IA large spectre : analyse de MiniMax M4 et de ses signaux disruptifs (silicium Huawei Ascend, open-weight chinois, sparse attention), puis elargissement aux 6 leviers de reduction de cout / augmentation de puissance, cartographie des societes actives par levier et statut boursier des 3 pure-play (Cerebras CBRS, MiniMax 0100.HK, Z.ai 2513.HK), avec mise en place d'une automation de veille hebdo. En amont : purge/dedup de la table user_model (protocole Honcho) et validation de 21 insights appliques a USER.md.

### Actions
1) Bootstrap complet Dobby (activation). 2) Purge Honcho : 9 insights doublons/faibles valeurs passes en rejected dans team.db. 3) Validation de 21 insights (1 rejete : id 23), 18 lignes appliquees dans USER.md. 4) Trois fiches de veille ecrites dans TEAM_Inbox (MiniMax M4, efficacite cout/puissance, cartographie leviers). 5) Automation hebdo veille-champs-libres-ia creee. 6) Analyse boursiere des 3 pure-play (CBRS, 0100.HK, 2513.HK).

### Décisions
1) JC rejette l'insight 23 (iMac miroir M5 via noVNC). 2) Veille elargie aux leviers cout/puissance au-dela du seul MiniMax M4. 3) Deux champs libres a surveiller : silicium ternaire natif et budget de raisonnement. 4) Aucune adoption de M4 ni d'ASIC proprietaire (local-first + discipline de portefeuille).

### Prochaines étapes
1) Laisser tourner l'automation veille-champs-libres-ia (prochaine execution 2026-12-07). 2) Surveiller : publication des poids M4, index tierce AA/Vals croisant M4 vs DeepSeek V4 Pro, premier silicium ternaire natif. 3) Repropose les 2 insights stored (16, 17) quand ils auront muri.
