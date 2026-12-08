# Transcript — « Obsidian se connecte à TOUS les agents IA ! (Claude, GrokBot, Hermes) »

- **Source** : Thomas Stachowiak | Builder IA — https://www.youtube.com/watch?v=39ioX2TIskI
- **Durée** : 10:53 · **Date de publication** : 25/11/2026 (annonce Obsidian) · **Analyse** : 2026-12-07
- **Question de JC** : « quelque chose en plus que nous ? »

---

## 1 — Comprendre

**Nature** : vidéo tutoriel/démo (FR) — l'auteur installe les nouveaux connecteurs officiels d'Obsidian pour agents IA et mesure la différence « avant / après » sur un vrai coffre.

**Thèse** : les connecteurs officiels Obsidian (Claude, Codex, GrokBot, Hermes) font passer l'agent d'un mode « lit tous tes fichiers » à un mode « interroge l'index local d'Obsidian » — gain de confidentialité, de tokens et de fiabilité (liens toujours à jour).

**Points clés** :
1. Annonce Obsidian du 25/11/2026, ~1 M de vues. Promesse : « tous tes agents travaillent sur la même base, toi tu restes propriétaire de tes données ».
2. **Test 1 — renommage** : sans connecteur, renommer « charte de marque » → 3 liens morts sur un coffre de 14 notes. Avec connecteur, Obsidian met à jour liens + rétroliens de façon atomique.
3. **Test 2 — liens cassés + orphelines** : sans connecteur, l'agent ouvre 14 notes une par une (20 s) et envoie tout au modèle. Avec connecteur, l'agent ne lit **aucune** note — Obsidian répond via son index de liens vivant (1 lien cassé + 11 orphelines trouvés). Sur petit coffre : 20 s vs 27 s (pas plus rapide), mais **0 note envoyée au LLM**.
4. **Test 3 — suppression** : via connecteur, `obsidian delete` → « move to trash » (récupérable), pas un effacement définitif.
5. **Installation** (~5 min) : Obsidian → Paramètres → Général → Avancé → activer « interface en ligne de commande » (installe la commande `obsidian`), puis 2 commandes dans l'agent. Une « skill » d'audit crée 3 dossiers + un fichier de règles sans toucher aux notes.
6. **Modèle de dossiers** : `Humains/` (l'agent lit mais ne peut PAS modifier) · `Machine/` (seul endroit où il écrit : brouillons + résultats finis).
7. **Confidentialité** : Obsidian n'envoie rien lui-même, mais chaque note **lue** par l'agent part au modèle. Le connecteur évite la lecture en routant les questions de graphe vers l'index local. « Ce qui est privé, tu le mets à part. »
8. **Conditions** : bêta + Obsidian Sync payant (4 $/mois annuel, 5 $ mensuel) ; alternative libre Syncthing.

## 2 — Confirmer

- ✅ **Établi** (démo + page officielle) : le connecteur route les questions de structure vers l'index local, réduit à zéro la lecture de fichiers pour ces requêtes, et supprime vers la corbeille. Annonce datée 25/11/2026.
- ⚠️ **Affirmé par l'auteur** : l'« atomicité » du renommage (liens mis à jour automatiquement) — démontré sur un coffre de 14 notes, mais non stressé sur un gros vault avec plugins/aliases.
- ❓ **Non prouvé / à nuancer** : le gain de performance. L'auteur reconnaît lui-même que sur petit coffre c'est **plus lent** (20 s → 27 s). Le vrai gain n'est pas la vitesse, c'est la confidentialité + les tokens. Et la fonction est en bêta, liée à Obsidian Sync payant.

## 3 — Conseiller : « quelque chose en plus que nous ? »

### Déjà couvert par PKA (pas de gap)
- **Liens cassés + notes orphelines** → `scripts/pka_vault_maintenance.py` (6 étapes nocturnes : wikilink patcher, broken_link_scanner, orphan_detector, dedup) + `scripts/pka_vault_health.py`. C'est littéralement le « test 2 » de la vidéo, déjà scripté.
- **Graphe + wikilinks contrôlés** → skill `obsidian-knowledge-graph` + `graphify`.
- **Multi-agents sur le même vault** → `AGENTS.md` + MCP filesystem (Claude, Codex, DeepSeek, Gemini, Qwen, Kimi).

### Vraies nouveautés à extraire (deltas réels)
1. **Interroger l'index local au lieu de tout lire** (🔴 le plus intéressant) — économie de tokens + confidentialité : les questions de graphe/structure ne devraient pas envoyer le contenu des notes au modèle. Chez nous, l'agent lit les fichiers → le contenu part au LLM.
2. **Renommage atomique link-aware** (🟡) — nous on détecte/répare les liens cassés *a posteriori* (batch nocturne) ; Obsidian prévient au moment du renommage. Delta de confort, pas de fond.
3. **Suppression → corbeille** (🟡) — plus sûr qu'un delete direct par un agent.
4. **Modèle `Humains/` (read-only) vs `Machine/` (write-only)** (🟢) — formalise le permission model. On a un équivalent partiel (`JCH_PRIVATE/`, allowed dirs MCP, routing rules), et la leçon « Vault + permission checker » de Nod est déjà en TTD à intégrer au harnais + `decision-gate`.

### À ne pas adopter
- **Obsidian Sync payant** (4–5 $/mois) : redondant avec notre sync existante (miroir iCloud, git, rsync M1). Syncthing = libre mais superflu.
- La fonction est **bêta** et verrouille le connecteur à l'écosystème Obsidian Sync.

### Verdict
Convergent à ~70 % avec ce qu'on a déjà construit. **Pas de gap majeur.** Le seul pattern à réellement récupérer est le n°1 : faire interroger l'index/graphe local à l'agent pour les questions de structure, plutôt que de lire les fichiers — c'est une brique de confidentialité + économie de contexte qui manque à notre harnais.

### Actions proposées
- **P1 · (Dobby + Forge)** — Ajouter au harnais Dobby une voie « requête de graphe » qui passe par `graphify query` / l'index local (`pka_vault_health.py`) au lieu de `read_file`, pour les questions de structure/liens/orphelines. Cible : ne pas envoyer le contenu des notes au modèle quand la réponse est un graphe.
- **P2 · (Forge)** — Intégrer la leçon « renommage atomique » dans `pka_vault_maintenance.py` : un hook de renommage qui propage les wikilinks (au lieu de seulement détecter les cassés).
- **P2 · (Dobby)** — Recouper le modèle de dossiers Humains/Machine avec la leçon sécurité Nod déjà en TTD (Vault + permission checker) avant d'écrire la règle.
