---
date: 2026-12-06
tags: [daily, PKA, session]
type: daily
status: active
---

# 2026-12-06 — QC unifié + remédiation sécurité (purge historique) + veille harnais

## Session — 17:33 — QC unifié + remédiation sécurité (purge historique) + veille harnais

### Contexte
- Modèle : deepseek
- Projet : 01_AI_IT_TOOLS

### Résumé
Session majeure système : (1) construction de bin/pka-qc, orchestrateur QC unifié (vault/system/mcp/ttd → score 0-100 + journal JSONL de benchmarking) ; (2) veille web 4 sous-agents → 2 failles critiques vérifiées (clé Tavily en clair dans un fichier suivi git + gh-pages publiant tout le dépôt) ; (3) remédiation complète : rotation Tavily, détachement secrets (.gitignore), pages.yml → publish_dir site, purge historique git filter-repo + force-push (vérifié : 0 secret remote, 404 public) ; (4) transcript « Le Harnais » + P2 (règle SOUL description=contrat de décision, 18 descriptions de skills enrichies).

### Actions
bin/pka-qc créé (fédère 4 checks existants, pondération 0.5/0.3/0.1/0.1, historique _local/state/qc-history.jsonl). Corrections QC (permissions auto-heal, backup, pointers, todo) → score 70→100. 4 livrables veille (sécurité/audit/supply-chain/gouvernance). Rotation Tavily + fingerprint mcp_registry recalculé. Purge historique exécutée (scripts/purge_secret_history.sh) + force-push + resync. 18 descriptions de skills enrichies par sous-agent.

### Décisions
Pas d'application ChatGPT Dots (risque sécurité). Pas d'achat DxO PureRaw 6 — attente V7. Purge historique exécutée après rotation (secrets retirés du remote). Règle SOUL : description d'outil = contrat de décision (prompt, pas doc).

### Prochaines étapes
JC : rotation AP van (30d34d25594d3617) + M1 (5443) — encore valides. Re-cloner les autres machines (historique réécrit). Optionnel : désactiver GitHub Pages (Settings).
