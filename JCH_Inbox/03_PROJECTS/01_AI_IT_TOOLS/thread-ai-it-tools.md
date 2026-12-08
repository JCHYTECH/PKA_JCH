# Thread — AI_IT_TOOLS

> Living document — maintenu par Dobby 🦉 en fin de session sur `/save`.
> **Dernière mise à jour** : 2026-12-06 — QC unifié `bin/pka-qc` + remédiation sécurité (purge historique Tavily + gh-pages fermée) + transcript Harnais (18 skills enrichis)
> **Statut** : 🟢 actif

---

## Vue d'ensemble

Infrastructure IA et outils PKA — maintenance du système Dobby, skills, mémoire, modèles, et architecture multi-modèles (DeepSeek, Kimi, Grok, Claude, Gemini, Qwen). Hub OpenRouter structuré. Bootstrap mémoire v2 opérationnel. Interconnexion MCP Home Assistant locale et read-only vérifiée avec Kimi et DeepSeek.

---

## État actuel

| Axe | Statut | Détail |
|-----|--------|--------|
| Global | 🟢 | Système stable, P0-P2 terminés (19/06) |
| Skills | 🟢 | **50 skills actifs** (audit 25/11 : 73→50, 23 archivés), shadow système |
| Memory Layer | 🟢 | MEMORY.md + team.db + FTS5 (67 sessions indexées) + boucle autonome |
| Boucle mémoire | 🟢 | **Nouveau 22/10** — `bin/pka-memory-review` (review LLM + auto-skill), launchd quotidien 09:15 |
| Gouvernance MCP | 🟢 | **Nouveau 22/10** — `pka_mcp_guard.py` (registre + scan tool poisoning) |
| Tracing coûts | 🟢 | **Nouveau 22/10** — `pka_llm_trace.py`, table `llm_calls` |
| Banc mémoire | 🟢 | **Nouveau 22/10** — `pka_memory_eval.py`, hit@5 66,7 %, MRR 0,556 |
| Export portable | 🟢 | **Nouveau 22/10** — `pka_memory_export.py`, 322 faits atomiques |
| OpenRouter Hub | 🟢 | Restructuré 01/07, multi-modèle opérationnel |
| Grok / Codex | 🟠 | Prototype validé en `exec` : mémoire isolée, MCP, délégation, graphify ; TUI et intégrations externes non certifiés |
| Clôture Kimi | 🟢 | Skill `/save` créé ; invocation utilisateur et sauvegarde complète validées le 05/11 avec `kimi-code`. Le TUI Grok reste un essai distinct |
| MCP multi-clients | 🟡 | `ha-lupo-ro` configuré pour Kimi, DeepSeek et Claude ; appels capteurs réels réussis dans Kimi et DeepSeek. Claude nécessite une réauthentification Anthropic ; Codex a réussi OAuth HA mais ses modèles sont refusés par le compte. Aucun accès public pour ChatGPT Web |
| Code base | 🟢 | **126 scripts Python**, 57 binaires `bin/`, 117 fichiers `.md` |
| Miroir iMac↔M5 | 🟢 | Pont noVNC (websockify 6080 → VNC 5900 M5), launchd auto-start ; l'iMac 2017 affiche l'écran du M5 via Safari |
| Miroir iMac↔M1 | 🟢 | **Nouveau 13/11** — pont noVNC port 6081 → VNC 5900 M1 (VNC legacy activé via kickstart) ; l'iMac affiche l'écran du M1 via Safari |
| Dobby mobile / voix | 🟡 | Briques livrées : prompt mobile + prompt pocket (`99_SYSTEM/dobby-*-prompt.md`), mode `--pocket` dans `bin/dobby.sh`, générateur `scripts/pka_pocket_build.py`. Déploiement iPhone/iPad (Open WebUI/Cherry Studio) + raccourci Siri CarPlay restent à monter. |
| Lisibilité terminal Kimi | 🟢 | Thème `jc-contraste` sélectionné dans `/Users/jchavauxm5/.kimi-code/tui.toml`, défini dans `/Users/jchavauxm5/.kimi-code/themes/jc-contraste.json` ; `kimi doctor` validé. Jaune pour la ligne de commande, cyan pour le code intégré ; rendu de toutes les sorties Bash non garanti |

---

## Décisions clés

| Date | Décision | Contexte |
|------|----------|----------|
| 2026-12-06 | **Purge historique + remédiation sécurité** — clé Tavily exposée (`mcp_registry.json` suivi git) + gh-pages publiait tout le dépôt → rotation, détachement secrets (`.gitignore`), `pages.yml`→`site`, purge `git filter-repo` (vérifié : 0 secret remote, 404 public) | Veille web 4 sous-agents ; plan `TEAM_Inbox/2026-12-05_dobby_alerte-securite-exposition-secrets.md` |
| 2026-12-06 | **`bin/pka-qc`** — contrôle qualité unifié (vault/system/mcp/ttd → score 0-100 + journal JSONL de benchmarking) ; corrections QC → score 70→100 | Demande JC « unifier QC pour efficacité + traçabilité » |
| 2026-12-06 | **Règle description d'outil = contrat de décision** (prompt, pas doc) + 18 descriptions de skills enrichies (« quand ne pas s'en servir / quoi préférer ») | Transcript « Le Harnais » (Projets IA) ; règle `SOUL.md` |
| 2026-12-06 | **Scoping MCP validé** — 11 serveurs → 5 noyau + 6 à la demande, clés supprimer/pousser/fusionner masquées (`~/.deepseek/mcp.json`) | JC valide ; cf. `TEAM_Inbox/2026-12-06_dobby_audit-mcp-scoping.md` |
| 2026-12-06 | **Critère de mort des veilles** — « un radar, pas un abonnement » : compteur semaines sans action, arrêt à 3 | JC valide ; règle `SOUL.md` |
| 2026-12-06 | **Pin YOLO persistant** (`mode = "yolo"` dans config.toml) — fin des décrochages en Plan | Diagnostic config ; JC « yolo ok » |
| 2026-12-06 | **Veille élargie aux leviers coût/puissance + 2 champs libres + automation** — 6 leviers (serving, ternaire/MatMul-free, silicium, distillation, quantisation, test-time), 3 fiches dans TEAM_Inbox, automation hebdo `veille-champs-libres-ia` | Demandé par JC ; cf. `TEAM_Inbox/2026-12-06_dobby_veille-efficacite-cout-puissance.md` |
| 2026-12-06 | **Purge Honcho + USER.md** — 9 doublons → rejected, 21 insights validés (JC rejette id 23), 18 lignes appliquées à USER.md | Protocole Honcho ; « purge d'abord » puis « 23 à rejeter » |
| 2026-12-05 | **Pas d'application ChatGPT Dots (risque sécurité)** — agents autonomes OpenAI écartés : mémoire opaque non supprimable, prompt injection, verrou fournisseur. On retient 2 patterns (garde-fous par permission, kill switch + auto-review) pour le harnais Dobby | Analyse transcript (`TEAM_Inbox/2026-12-05_dobby_analyse-transcript-chatgpt-dots.md`) ; cohérent avec la leçon Nod du 02/12 |
| 2026-12-02 | **Nod (n8n) = référence d'architecture du Dobby mobile** — agent personnel open source (Apache 2.0), self-hosted, frontend WhatsApp/Telegram, BYO-model, et **Vault** isolant les credentials du modèle (anti prompt-injection) | Analyse transcript Nod (`TEAM_Inbox/2026-12-02_dobby_analyse-transcript-nod-n8n.md`) ; pattern réutilisable pour Cherry Studio/Tailscale/passerelle Siri et le garde-fou `decision-gate` |
| 2026-12-02 | **Nod désinstallé** — benchmark 5 tests OK (WhatsApp + DeepSeek V4 Pro, voix STT/WAV) mais verdict JC « n'apporte rien de plus » que Dobby + Cherry Studio → désinstallation complète (app + VM Lima + données). On retient les 2 patterns (Vault, permission model) pour le harnais | Rapport `TEAM_Inbox/2026-12-02_dobby_benchmark-nod-vs-cherry-studio.md` |
| 2026-11-30 | **Thème terminal `jc-contraste`** — renforcer la lisibilité sans modifier les outils ni les données PKA | Configuration Kimi validée ; `/reload-tui` pour recharger l’interface. Aucune promesse de recoloration de toutes les sorties Bash |
| 2026-11-30 | **Dobby Pocket = 4e mode bootstrap** (`--pocket`) — prompts condensés mobile (voix, sans workspace) et terminal (outils, contexte réduit) ; snapshot dérivé d'`etat-projets.md` via `pka_pocket_build.py` (un champ = un écrivain) | Conseil/planification rapide sans régénérer le bootstrap complet |
| 2026-11-30 | **`bin/pka-print` en ordre inverse** — `outputorder=reverse` (pages N → 1), corrige la règle durable précédente (normal) | Stack qui retombe à l'endroit sur l'EPSON |
| 2026-11-30 | **Voix = couche de transport** — DeepSeek texte-only ⇒ le prompt système marche tel quel en voix (dictée → texte → synthèse), pas de modèle audio séparé | Confirme que le condensé Dobby fonctionne en vocal |
| 2026-11-30 | **Dobby mobile centralisé sur M5** — Cherry Studio iPhone/iPad via Tailscale pour le dialogue complet ; Siri/Raccourcis vers une passerelle authentifiée à développer pour CarPlay, tour par tour | Conserver le bootstrap PKA et les outils sur M5 ; aucune installation ni validation réelle à ce stade |
| 2026-11-30 | **Bootstrap complet initial, contexte compact ensuite** — historique mobile limité, sources rouvertes à la demande, dictée/lecture système et réponses vocales courtes | Réduire tokens, coûts et latence sans dégrader le contexte ; mesures à réaliser avant automatisation |
| 2026-11-29 | **Règle chemins cliquables (SOUL)** — ne jamais piloter Terminal via `osascript do script` pour ouvrir un fichier (ferme la fenêtre Zsh de JC) ; moyens passifs `obsidian://` / `file://` / `open -R` | Incident JC → règle gravée SOUL + pense-bête `wiki/chemins-cliquables.md` + pointeur USER.md |
| 2026-11-25 | **Audit skills (73→50) + reMarkable sans Connect (USB local)** — 21 SEO archivés (4 gardés), fusion deep-psychology+mind-reader→introspection-jc, competitive-framework archivé | Audit skills + leçon transcript « ne pas accumuler de skills » |
| 2026-11-25 | **Harnais PKA cartographié + routage modèles consolidé** — PKA est un harnais (seul maillon non possédé = runtime DeepSeek TUI) ; source unique `docs/system/models-routing.json` (absorbé model_config.json) ; catalogue ~65 opérations pour l'interface web | Analyse transcript « Comprendre la puissance du Harnais » + consolidation 3 sources → 1 |
| 2026-11-23 | Périmètre Graph arteon.be réduit en lecture seule | App 0b8dde80 : Mail.Read, Calendars.Read, Contacts.Read, User.Read (déléguées). Mail.Send + écritures retirés pour faciliter le consentement Orban45 |
| 2026-11-24 | Consentement Graph arteon.be accordé (Orban45) | Nouvelle app dédiée `0b8dde80` lecture seule (Mail.Read, Calendars.Read, Contacts.Read). Transfert arteon.be → Gmail mis en place côté Orban. Reste : test OAuth + confirmation |
| 2026-11-23 | Roster Ollama M1 maintenu à 10 modèles | qwen2.5-coder 14b/32b et gemma3:27b jugés redondants ; re-téléchargés seulement à l'usage (gemma3:27b si Cozmo démarre) |
| 2026-11-11 | Pont noVNC pour le miroir iMac↔M5 | iMac 2017 non éligible AirPlay + partage d'écran Apple Ventura↔macOS 26 incompatible → noVNC navigateur (zéro install iMac, auto-start launchd) |
| 2026-11-07 | Recherche scriptée basculée sur DeepSeek natif | `bin/pka-search` (Search/Fetch, $0.75/1k) ; Tavily conservé pour l'interactif TUI et le MCP Lightroom |
| 2026-11-07 | Sous-agents ouverts en `deepseek-v4-flash` | Règle AGENTS.md (RÈGLE DÉLÉGATION) ; orchestrateur reste en `deepseek-v4-pro`. Le TUI 0.8.39 n'a pas de clé `[subagents]` — pilotage au niveau du `model` d'`agent_open` |
| 2026-11-06 | Relais MCP Home Assistant local et read-only pour les clients IA | Outils d’action filtrés ; Kimi et DeepSeek validés par appels réels. Ne pas exposer HA publiquement pour élargir les clients |
| 2026-11-05 | Prototype Grok séparé via Codex/OpenRouter | `bin/dobby.sh` inchangé ; capacités locales essentielles validées, limites explicites |
| 2026-11-05 | `/save` Kimi raccordé à la mémoire PKA | Le rituel Dobby partagé remplace la confusion avec le transcript Kimi |
| 2026-10-22 | **Boucle mémoire autonome** | `pka-memory-review` : review LLM (deepseek-chat), auto-skill, FTS, apply. Launchd 09:15 quotidien |
| 2026-10-22 | **Gouvernance MCP** | `pka_mcp_guard` — registre versionné + scan tool poisoning (OWASP ASI01) |
| 2026-10-22 | **Banc mémoire** | LoCoMo-like : hit@5 66,7 %, MRR 0,556, 306 tokens/requête |
| 2026-10-22 | **Retriever corrigé** | tokenisation (phrases entières ne matchaient jamais), classement par score, source State ajoutée |
| 2026-07-03 | Création skill `pka-thread-file` | Analyse Threads Memory System (Ev Chapman) — gap identifié : pas de living thread files par projet |
| 2026-07-03 | Template thread-file deployé | Standard unique pour tous les projets PKA |
| 2026-06-19 | Split SOUL/USER/MEMORY | Pattern Hermes — séparation personnalité / profil / connaissances |
| 2026-06-19 | Memory Nudge synchrone | Mode batch inefficace → passage en synchrone post-réponse |

---

## TTD — Pending

- [x] **P2 · — · (Dobby)** ✅ Benchmark Nod fait le 02/12 (WhatsApp, DeepSeek V4 Pro, voix) — 5 tests OK mais JC conclut « n'apporte rien de plus » → **désinstallé**. Patterns retenus (Vault, permission model). Rapport `TEAM_Inbox/2026-12-02_dobby_benchmark-nod-vs-cherry-studio.md`.
- [x] **P1 · — · (Dobby)** ✅ Voie « requête de graphe » ajoutée au harnais : `bin/pka-graph-query` (ask/path/explain/structure/status) + action `graph.query` dans `docs/system/actions-catalogue.json` + RÈGLE GRAPHE LOCAL dans `AGENTS.md`. Les questions de structure/liens/orphelines passent par l'index local (graphify + pka_vault_health) et renvoient des pointeurs, pas le contenu des notes. Source : transcript Obsidian connecteurs IA (`TEAM_Inbox/2026-12-07_dobby_analyse-transcript-obsidian-connecteurs-ia.md`).
- [ ] **P2 · — · (Forge)** Renommage atomique link-aware : hook dans `pka_vault_maintenance.py` qui propage les wikilinks au renommage (au lieu de seulement détecter les cassés a posteriori)
- [ ] **P2 · — · (Dobby)** Recouper le modèle de dossiers Humains/read-only vs Machine/write-only avec la leçon Nod (Vault + permission checker) avant d'écrire la règle
- [ ] **P2 · — · (Forge/Araignée)** Intégrer la leçon sécurité Nod (Vault isolant les credentials du modèle + checker de permissions) au harnais Dobby et au garde-fou `decision-gate`
- [ ] **P2 · — · (Dobby)** Extraire les patterns garde-fous ChatGPT Dots (permission model, kill switch, auto-review) pour le harnais Dobby — sans intégration, sans données
- [ ] **P1 · — · (JC + Dobby)** Installer et appairer Cherry Studio Desktop/Mobile puis valider lecture seule, bootstrap complet, voix et Tailscale sur iPhone/iPad hors du bureau
- [ ] **P2 · — · (Dobby)** Mesurer tokens non cachés, cache, latence, coût et qualité avant d'automatiser la compaction ou le routage des modèles
- [ ] **P2 · — · (JC + Dobby)** Développer la passerelle Siri authentifiée, limitée à Tailscale, puis tester le dialogue tour par tour dans le véhicule à l'arrêt
- [ ] **P1 · — · (Dobby)** Monter le raccourci Siri CarPlay (recette dans `2026-11-30_dobby_pocket-launcher-apports-installation.md`) et déployer `dobby-mobile-prompt.md` dans Open WebUI
- [ ] **P2 · — · (Dobby)** Renommer le guide mobile pour éviter la règle .gitignore *token* ou décider de son versionnement explicite
- [ ] **P1 · — · (Dobby)** Câbler le Hub JCH : snapshot → radar + 5 boutons self-service (inbox/route, transcript, imprimer, recherche, save) — reporté « tout à l'heure » par JC
- [ ] **P2 · — · (JC + Dobby)** Rotation des secrets (repo public) — **seul reliquat** ; Ethernet M1 ✅ fait le 25/11 (TL-SG605E, en8 gigabit, auto-login activé, 5 pulls Ollama relancés)
- [ ] **P2 · — · (Dobby)** Maintenance continue — `pka-thread-file` + boucle mémoire à chaque fin de session
- [ ] **P1 · — · (Dobby)** Ajouter un mode observation/dry-run aux watch loops (inspiré SuperAgent : évaluer le signal, enregistrer ce qu'il ferait, sans agir)
- [ ] **P2 · — · (JC + Dobby)** Essayer le TUI/double-clic Grok ; le rituel `/save` Kimi est terminé et ne fait plus partie de cet essai
- [ ] **P2 · — · (JC + Dobby)** ACL Tailscale — durcir l'accès réseau (reporté 13/11) : (1) poser la politique ACL (filet `autogroup:admin`→`*:*` ; `autogroup:member`↔`autogroup:member` ; `autogroup:member`→`tag:van:8123/1883/22222`) ; (2) taguer `lupo` en `tag:van`. Procédure prête (cf. `tailscale status` + `credentials-central.md`).
- [x] **P2 · — · (Dobby)** Mot de passe VNC dédié appliqué sur M5 + M1 (13/11) — plus l'admin ; raccourcis + onglets à jour
- [x] **P1 · — · (JC)** FDA accordée à `sshd-keygen-wrapper` (13/11) → raccourcis Bureau `M5-ecran-novnc.webloc` + `M1-ecran-novnc.webloc` créés. **Reste** : Accessibilité (épinglage UI encore bloqué — System Events pend en SSH).
- [ ] **P1 · — · (JC)** Réserver l'IP de l'EPSON ET-8550 en DHCP (actuellement .75, instable .65→.71→.75) pour stabiliser la file d'impression réseau
- [x] **P1 · Graph + transfert arteon.be CLOS · (JC + Dobby)** ✅ Connexion Graph lecture seule validée ; doublons supprimés (Roman Dillen) ; transfert arteon.be → Gmail actif (copie conservée côté arteon.be), testé le 24/11
- [x] **P2 · Yahoo → Gmail CLOS · (JC + Dobby)** ✅ `jc_havaux@yahoo.com` ajouté à Gmail (OAuth ShuttleCloud), import en tâche de fond (~3 600 mails, jusqu'à 2 j) ; fréquence auto (pas de réglage manuel OAuth) ; 2FA + mot de passe renouvelés ; email jchytech.be retiré (forwarde vers arteon.be).
- [ ] **P2 · — · (Dobby)** Repropose les 2 insights Honcho `stored` (id 16 délégation technique, 17 rapport état physique) quand ils auront mûri
- [ ] **P2 · — · (Dobby)** Veille M4 : suivre la publication des poids + un index tierce AA/Vals croisant M4 vs DeepSeek V4 Pro avant toute réévaluation d'adoption
- [ ] **P2 · — · (Dobby)** Régénérer `bootstrap-context.md` au prochain lancement (périmé au 29-11 : règles SOUL + USER.md d'aujourd'hui absentes)

## TTD — Done

- [x] 2026-12-06 · Analyse transcript Harness Engineering 2.0 (RLM + fact-check) → fiche + routing 99_REFERENCES
- [x] 2026-12-06 · 2 automations hebdo créées (veille-harnais-engineering + veille-champs-libres-ia)
- [x] 2026-12-06 · Revue harnais P1/P2/P3 + veille harnais + audit MCP (scoping 11→5 noyau)
- [x] 2026-12-06 · 3 règles SOUL ajoutées (après-compaction write-back, critère de mort veilles, parallélisation)
- [x] 2026-12-06 · Pin mode=yolo dans config.toml
- [x] 2026-12-06 · Purge Honcho : 9 doublons → rejected, 21 insights validés (+1 rejeté id 23), 18 lignes appliquées à USER.md
- [x] 2026-12-06 · 3 fiches de veille écrites dans TEAM_Inbox/ (MiniMax M4, efficacité coût/puissance, cartographie leviers + statut boursier)
- [x] 2026-12-06 · Automation hebdo `veille-champs-libres-ia` créée (silicium ternaire + budget raisonnement)
- [x] 2026-12-04 · bin/pka-print : force A4 (papersize=a4 + force_a4 Ghostscript sur PDF entrants) — tout PDF ré-encodé A4 avant impression
- [x] 2026-12-04 · Défaut papier EPSON ET-8550 passé en A4 (lpoptions media=A4 sur 3 files) ; vérif IPP : media-default = iso_a4_210x297mm
- [x] 2026-12-02 · Pipeline email simplifié : archivage `gmail_imap_fetch`/`gmail_imap_processor` + `email_imports` + `email_routing.json` ; `gmail_common.py` extrait ; gateway réparé (import, OUTPUT_ROOT→email_triage, +unsubscribe, mark_read_archive)
- [x] 2026-12-02 · Liste adresses Dobby mise à jour (11 alias + tri alphabétique) + règle « chemin en tête de fichier » ajoutée à SOUL.md
- [x] 2026-11-30 · Thème Kimi `jc-contraste` créé et sélectionné ; sauvegarde de `tui.toml` conservée et `kimi doctor` validé. Limites de coloration des sorties Bash explicitées.
- [x] 2026-11-30 · Briques Dobby pocket livrées : prompts mobile/pocket + mode `--pocket` + générateur `pka_pocket_build.py` ; `bin/pka-print` corrigé (ordre inverse)
- [x] 2026-11-30 · Architecture mobile et vocale documentée : Cherry Studio → Tailscale → Dobby complet sur M5 ; Siri/Raccourcis/CarPlay identifié comme passerelle à développer
- [x] 2026-11-30 · Guide mobile, apports/défauts, installation et optimisation du contexte créé puis envoyé à l'impression (sortie papier non vérifiée)
- [x] 2026-11-30 · Préférence Dobby mobile vocal/full bootstrap enregistrée dans la mémoire PKA (fait #46)
- [x] 2026-11-06 · MCP Home Assistant Lupo read-only configuré et vérifié dans Kimi et DeepSeek ; relais persistant loopback actif, aucune exposition Internet ; limites Claude/Codex/ChatGPT consignées
- [x] 2026-11-05 · Noyau Dobby/Grok validé : mémoire, MCP, délégation et graphify
- [x] 2026-11-05 · Skill Kimi `/save` créé, chargé en dry-run et revu indépendamment
- [x] 2026-11-05 · Invocation utilisateur `/save` et sauvegarde non interactive validées avec `kimi-code` ; Daily note, log, threads, TTD, Honcho et vérifications intégrés au rituel

---

## Historique sessions

| Date | Résumé session | Livrable |
|------|---------------|----------|
| 2026-12-06 | QC unifié (bin/pka-qc) + remédiation sécurité (rotation Tavily, détachement secrets, purge historique, gh-pages fermée) + transcript Harnais (règle description=contrat + 18 skills) | `bin/pka-qc`, `scripts/purge_secret_history.sh`, `TEAM_Inbox/2026-12-05_dobby_alerte-securite-exposition-secrets.md`, `TEAM_Inbox/2026-12-06_dobby_analyse-transcript-harnais-agent.md` |
| 2026-12-06 | Harnais engineering 2.0 : analyse transcript → revue P1/P2/P3 → veille harnais (MCP stateless, compaction proactive) → audit MCP + scoping (5 noyau) → 3 règles SOUL + pin YOLO | `TEAM_Inbox/2026-12-06_dobby_analyse-transcript-harnais-engineering-2.0.md`, `TEAM_Inbox/2026-12-06_dobby_revue-harnais-engineering-2.0.md`, `TEAM_Inbox/2026-12-06_dobby_veille-harnais-engineering.md`, `TEAM_Inbox/2026-12-06_dobby_audit-mcp-scoping.md` |
| 2026-12-06 | Veille IA large spectre : MiniMax M4 → 6 leviers coût/puissance → cartographie sociétés + statut boursier (CBRS/0100.HK/2513.HK) + automation veille ; purge Honcho (21 validés, 9 purgés, USER.md +18 lignes) | `TEAM_Inbox/2026-12-06_dobby_veille-minimax-m4.md`, `TEAM_Inbox/2026-12-06_dobby_veille-efficacite-cout-puissance.md`, `TEAM_Inbox/2026-12-06_dobby_cartographie-leviers-efficacite.md` |
| 2026-12-05 | Transcript ChatGPT Dots analysé → pas d'application (sécurité : mémoire opaque, prompt injection, verrou fournisseur) ; patterns garde-fous à étudier | `TEAM_Inbox/2026-12-05_dobby_analyse-transcript-chatgpt-dots.md` |
| 2026-12-04 | Impression A4 : pka-print (papersize + Ghostscript) + défaut EPSON A4 | `bin/pka-print` |
| 2026-12-02 | Benchmark Nod (n8n) sur M5 : canal WhatsApp + DeepSeek V4 Pro, 5 tests OK (recherche exacte, rappel programmé, mémoire), verdict « complément pas remplacement » ; découverte HAOS 18.5 (CVE-2026-98432) → TTD IOT | `TEAM_Inbox/2026-12-02_dobby_benchmark-nod-vs-cherry-studio.md` |
| 2026-12-02 | Pipeline email simplifié : archivage fetch/processor/email_imports, gateway réparé (routage alias, +unsubscribe) ; liste adresses Dobby à jour + tri alpha + impression | `scripts/gmail_common.py`, `scripts/gmail_inbox_gateway.py`, `docs/system/liste-adresses-mail-dobby.md` |
| 2026-11-30 | Lisibilité terminal Kimi améliorée par le thème `jc-contraste` ; configuration validée, rendu Bash complet non garanti | `/Users/jchavauxm5/.kimi-code/tui.toml`, `/Users/jchavauxm5/.kimi-code/themes/jc-contraste.json` |
| 2026-11-30 | Dobby pocket livré : prompts mobile/pocket + mode `--pocket` + générateur snapshot + doc apports/installation imprimé (ordre inverse) ; presets photo XMP (Yarrow/Vignette -M) + triage mail | `JCH_Inbox/99_SYSTEM/dobby-pocket-prompt.md`, `scripts/pka_pocket_build.py`, `JCH_Inbox/03_PROJECTS/01_AI_IT_TOOLS/2026-11-30_dobby_pocket-launcher-apports-installation.md` |
| 2026-11-30 | Dobby mobile vocal et optimisation du contexte : architecture Cherry Studio/Tailscale/M5 et CarPlay à développer ; bootstrap mesuré ; guide créé et envoyé à l'impression ; aucun test iPhone/iPad/voiture | `JCH_Inbox/03_PROJECTS/01_AI_IT_TOOLS/2026-11-30_dobby_mobile_optimisation-tokens-et-installation.md`, `wiki/Daily/2026/11/2026-11-30-dobby-mobile-vocal-et-optimisation-du-contexte.md` |
| 2026-11-25 | Audit skills (73→50) + reMarkable USB (19 SOP + 16 ADR WildNexus) + comparatif modèles locaux M1 (phi4:14b < qwen2.5:32b < V4) | TEAM_Inbox/2026-11-25_dobby_audit-skills-pka.md, docs/system/frontieres-skills-inbox.md, skills/introspection-jc/ |
| 2026-11-25 | Harnais PKA cartographié + routage consolidé (source unique) + catalogue ~65 opérations imprimé ; Hammerspoon fenêtre ⌃⌥⌘↑/↓ ; M1 vérifié Wi-Fi (pas Ethernet) | docs/system/harnais-pka.md, docs/system/models-routing.json, scripts/pka_model_router.py, docs/system/catalogue-operations.md |
| 2026-11-23 | Flux mail OAuth nettoyés (archivés) + consentement Graph arteon.be préparé (lecture seule, app 0b8dde80) ; 3 modèles Ollama cœur restaurés sur M1 | `_local/archives/mail-oauth-dead-2026-11-23/`, `JCH_Inbox/06_ADMIN/reponse-orban45-2026-11-23.md` |
| 2026-11-23 | Hammerspoon installé (bascule curseur entre 3 écrans M5, ⌃⌥⌘←/→) ; file CUPS EPSON corrigée (.75) ; `bin/pka-print` fixé (IP + outputorder=normal) | `~/.hammerspoon/init.lua`, `bin/pka-print` |
| 2026-11-20 | Clipper iPad → inbox : vault iCloud « PKA Capture » + pull one-way (bin/pka-clip-pull, launchd 15 min) ; miroir lecture seule iPad→M5 | `bin/pka-clip-pull`, `bin/install-clip-pull-launchd.sh`, `_local/launchd-plists/com.dobby.pka-clip-pull.plist` |
| 2026-11-17 | TeamViewer M5 réparé : 4 LaunchDaemons désactivés (`.plist.disabled`) → renommage manuel + `launchctl bootstrap` Helper/service ; app stable, plus de crash | — |
| 2026-11-11 | Pont noVNC iMac↔M5 (miroir d'écran) : iMac 2017 affiche le M5 via Safari, auto-start launchd, correctif noVNC (type ARD retiré) | `_local/novnc/`, `_local/launchd-plists/com.dobby.m5-vnc-novnc.plist`, `wiki/Daily/2026/11/2026-11-11-imac-miroir-de-m5-via-novnc-pont-websocket.md` |
| 2026-11-07 | Veille DeepSeek V4 + intégration transcript TV privacy + inventaire magazine Photo : recherche native, sous-agents flash, skill analyse-transcript, matrice-modeles à jour | `bin/pka-search`, `skills/analyse-transcript/`, `wiki/Daily/2026/11/2026-11-07-veille-deepseek-v4-et-evolution-du-systeme-pka.md` |
| 2026-11-06 | Intégration des trois transcripts YouTube : MCP HA multi-clients, supervision et Time Machine côté IOT, test Lightroom et socle JCH côté PHOTO_AI_JURY | `scripts/ha_mcp_loopback_proxy.py`, `scripts/mcp_ha_lupo_readonly.sh`, `wiki/Daily/2026/11/2026-11-06-mcp-home-assistant-et-lightroom-testes.md` |
| 2026-11-05 | Invocation utilisateur `/save` exécutée avec succès dans Kimi ; TUI Grok toujours à tester séparément | `wiki/Daily/2026/11/2026-11-05-stabilisation-zigbee-rpi-et-revue-multiprojet.md` |
| 2026-11-05 | Prototype Grok validé et skill Kimi `/save` ; limites TUI et intégrations externes documentées | `bin/lancer-grok.command`, `.agents/skills/save/SKILL.md`, `wiki/Daily/2026/11/2026-11-05-validation-dobby-grok-et-save-kimi.md` |
| 2026-10-22 | Loop mémoire autonome + gouvernance MCP + tracing + banc + export portable ; retriever corrigé | `bin/pka-memory-review`, `scripts/pka_mcp_guard.py`, `pka_llm_trace.py`, `pka_memory_eval.py`, `pka_memory_export.py` |
| 2026-10-22 | Re-vérification des 8 projets (correction de 5 notes) | `2026-10-22_dobby_reverification-projets.md` |
| 2026-07-03 | Analyse Threads Memory System → skill pka-thread-file créé, template deployé, skill enregistré dans outils-index.md | `TEAM_Inbox/2026-07-03_dobby_analyse-threads-memory-system.md` |
| 2026-07-01 | Hub OpenRouter restructuré | — |
| 2026-06-19 | Split SOUL/USER/MEMORY, P0-P2 terminés | — |

---

## Liens

- INDEX : `03_PROJECTS/01_AI_IT_TOOLS/INDEX.md`
- Skills : `skills/` (30+ skills)
- Outils index : `docs/system/outils-index.md`
- Memory bootstrap : `docs/system/dobby-memory-bootstrap.md`

---

*Fichier maintenu par Dobby 🦉 via le skill `pka-thread-file`. Ne pas éditer manuellement.*