# Dobby — Aide-mémoire des commandes (TUI)

PKA_JCH — 1er décembre 2026

Invocation : tapez `/` puis **Tab** pour l'autocomplétion, ou **Ctrl+K** pour la palette. **Entrée** pour exécuter.

---

## 1. Raccourcis projet (10)

- `/iot` — IoT
- `/veta` — VETALYX
- `/arteon` — ARTEON
- `/wild` — WildNexus Device
- `/invest` — Future Invest
- `/photo` — Photo Nature
- `/jury` — Photo AI Jury
- `/travel` — Travels
- `/vente` — Vente Occasion
- `/aitools` — AI / IT Tools

## 2. Actions (8)

- `/boot` — mode bootstrap (complet / quick / pocket / projet)
- `/save` — clôture de session (mémoire + Daily + thread + team.db)
- `/inbox` — inventaire + routage de `00_INBOX/`
- `/route <fichier>` — router un fichier
- `/search <requête>` — recherche PKA (DeepSeek natif)
- `/transcript <fichier|url>` — analyse de transcript
- `/print [doc]` — impression
- `/backup` — sauvegarde

## 3. Commandes natives utiles (TUI)

- `/help` — aide
- `/model` — changer de modèle (Pro / Flash)
- `/mode` — agent / plan / yolo
- `/compact` — compacter le contexte
- `/cost` — coût de la session
- `/tokens` — détail des tokens
- `/memory` — gérer la mémoire
- `/skills` — lister les skills
- `/config` — éditer la config
- `/settings` — réglages
- `/subagents` — état des sous-agents
- `/task` — file des tâches de fond
- `/provider` — basculer de fournisseur
- `/attach` — joindre un fichier
- `/share` — partager la session

## 4. Lancement (terminal)

- `./bin/dobby.sh` — bootstrap complet
- `./bin/dobby.sh --project 11_IOT` — mode ciblé projet
- `./bin/dobby.sh --quick` — identité seule
- `./bin/dobby.sh --model kimi` — autre runtime (kimi / gemini / local / codex)
