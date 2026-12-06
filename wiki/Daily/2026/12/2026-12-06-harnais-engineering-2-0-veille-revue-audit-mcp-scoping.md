---
date: 2026-12-06
tags: [daily, PKA, session]
type: daily
status: active
---

# 2026-12-06 — Harnais engineering 2.0 - veille + revue + audit MCP + scoping

## Session — 14:24 — Harnais engineering 2.0 - veille + revue + audit MCP + scoping

### Contexte
- Modèle : deepseek-v4-pro
- Projet : AI_IT_TOOLS

### Résumé
Deuxieme moitie de session centree sur le harnais Dobby : analyse du transcript Harness Engineering 2.0 (Rajistics), revue du harnais (P1/P2/P3), veille harnais hebdo (MCP stateless 2026-07-28, compaction proactive Letta, Agent Skills ouvert en standard), audit MCP (11 serveurs scopes : 5 noyau toujours-on + 6 a la demande, cles supprimer/pousser masquees), et 3 regles SOUL ajoutees (apres-compaction write-back, critere de mort des veilles, parallelisation divisible-avant-deleguer). Plus : pin du mode YOLO dans config.toml et 2 automations hebdo creees.

### Actions
1) Analyse transcript Harness Engineering 2.0 (RLM chunke + fact-check) -> fiche TEAM_Inbox + routing vers 99_REFERENCES. 2) Deux automations hebdo creees (veille-harnais-engineering le mardi, veille-champs-libres-ia le lundi). 3) Revue harnais P1/P2/P3 -> fiche + regle SOUL apres-compaction. 4) Veille harnais -> fiche + extension write-back avant compaction. 5) Audit MCP -> fiche + scoping de ~/.deepseek/mcp.json (5 noyau, 6 off, cles masquees) + regle SOUL parallelisation. 6) Pin mode=yolo dans config.toml.

### Décisions
1) JC valide le critere de mort des veilles (un radar, pas un abonnement). 2) JC valide le scoping MCP (noyau 5 + a-la-demande 6 + masquer supprimer/pousser). 3) JC valide les 3 P (migration MCP, audit cache, parallelisation). 4) Pin YOLO persistant (mode=yolo dans config.toml).

### Prochaines étapes
1) Relancer le TUI pour activer le scoping MCP et le mode yolo. 2) Regenerer bootstrap-context.md au prochain lancement (perime au 29-11). 3) La veille-harnais-engineering tourne mardi 2026-12-08 (premiere edition deja faite manuellement).
