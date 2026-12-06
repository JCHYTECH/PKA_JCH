# Audit harnais — MCP (scoping + migration) & cache

> **Date :** 2026-12-06 · **Auteur :** Dobby 🦉 · **Type :** exécution P1/P2 (suite veille harnais)
> **Réf. :** `TEAM_Inbox/2026-12-06_dobby_veille-harnais-engineering.md` · config MCP : `~/.deepseek/mcp.json`

---

## 1. Inventaire MCP — 11 serveurs, tous non scopés

**Constat critique :** dans `~/.deepseek/mcp.json`, **tous** les serveurs ont `enabled_tools: []` et `disabled_tools: []` — c'est-à-dire **aucun filtrage d'outils** : chaque serveur expose la totalité de ses outils. C'est exactement l'anti-pattern signalé par MCP 2026 (« surexposer "pour être sûr" = l'inverse de la sûreté »).

| Serveur | Commande | Accès | Risque |
|---|---|---|---|
| **pka-filesystem** | server-filesystem (workspace PKA) | lecture + **écriture/suppression** sur tout le workspace | 🔴 surface max |
| **pka-github** | server-github + `GITHUB_TOKEN` | **écriture GitHub** (issues, PR, push de fichiers) | 🔴 token PAT |
| **pka-git** | mcp-server-git (repo PKA) | **commit / merge / push** | 🔴 écriture repo |
| **pka-sqlite** | mcp-server-sqlite `TEAM/team.db` | **lecture/écriture** sur la mémoire | 🔴 intégrité mémoire |
| **pka-homeassistant** | mcp_ha_wrapper.sh | **contrôle domotique van** (allumer/éteindre) | 🔴 physique |
| **pka-gcalendar** | gcal-mcp | **écriture agenda** personnel | 🟡 |
| **pka-playwright** | @playwright/mcp chromium | **navigateur arbitraire** (comptes connectés) | 🟡 exfiltration |
| **pka-plane** | mcp_plane_server.py + token | écriture issues Plane | 🟡 |
| **pka-ollama** | mcp_ollama_server.py | lecture + pull modèles (M1 local) | 🟢 local |
| **ha-lupo-ro** | mcp_ha_lupo_readonly.sh | **lecture seule** HA van | 🟢 déjà scopé ✓ |
| **lightroom** | lightroom-mcp (node) | import/développement/export/notes | 🟢 photo |

*Note :* le serveur `lightroom` a été déplacé de `config.toml` (retiré le 5 déc) vers `mcp.json` — la config MCP vit désormais uniquement dans `mcp.json`.

---

## 2. Scoping recommandé (à valider par JC)

**Principe :** exposer un **noyau toujours-on**, et désactiver les serveurs de domaine (photo, van, agenda, browser, Plane) sauf quand une session les exige.

1. **Noyau toujours-on (5)** : `pka-filesystem`, `pka-git`, `pka-sqlite`, `pka-github`, `pka-ollama`.
2. **À la demande (6)** : `lightroom` (photo), `pka-homeassistant` + `ha-lupo-ro` (van), `pka-gcalendar` (agenda), `pka-playwright` (browser), `pka-plane` (Plane).
3. **Filtrage fin** : peupler `enabled_tools` pour retirer les outils destructeurs du noyau (ex. `delete`/`move` de filesystem, `push` de git) quand une session n'en a pas besoin.

**Je n'applique pas ce scoping moi-même** : désactiver un serveur peut casser un workflow (photo, van, agenda). C'est une décision JC — je propose la grille, tu coches.

---

## 3. Migration MCP — spec 2026-07-28 (stateless)

- Nos 11 serveurs tournent en **stdio (stateful)** — la spec antérieure.
- La **spec 2026-07-28** est **stateless** (Streamable HTTP, cacheable, routable) et **rétro-incompatible** avec les serveurs antérieurs.
- **Quand migrer ?** rien n'urge (les serveurs fonctionnent aujourd'hui). La migration devient nécessaire quand le TUI DeepSeek monte en version MCP (stateless), ou quand on branche un serveur neuf.
- **Action :** noter « migration MCP stateless » comme dette technique à traiter à la prochaine montée de version du runtime. Aucun blocage immédiat.

---

## 4. Audit cache (P2) — verdict

- **Préfixe byte-stable dans la session ✓** : le préfixe statique (system prompt + `AGENTS.md` + context pack + `bootstrap-context.md`) est gelé au chargement. La seule entrée dynamique — `<turn_meta>` (date + working set) — est correctement placée **en queue**, pas dans le préfixe. → **aucun invalidateur silencieux** (pas de `datetime.now()` dans le préfixe).
- **Bootstrap périmé (à signaler, hors cache)** : `_local/bootstrap-context.md` est **généré le 2026-11-29 22:12** — les changements d'aujourd'hui (règles SOUL, `USER.md`, `team.db`) n'y sont **pas**. → **régénérer au prochain lancement** (`bin/dobby.sh`) pour ne pas repartir sur un état vieux de 7 jours.
- **Recommandation durable** : ne jamais interpoler de contenu dynamique (date, heure, id) dans le préfixe system/AGENTS ; le garder en queue de message. Déjà respecté par construction.

---

## Corrections appliquées ce jour

- **`SOUL.md`** — « Règle de parallélisation — divisible avant de déléguer » *(P2)*.

## En attente de validation JC

1. **Scoping MCP** : valider la grille noyau/à-la-demande (§2) → j'applique `disabled`/`enabled_tools` en conséquence.
2. **Régénérer `bootstrap-context.md`** au prochain lancement.

---

*Audit Dobby 🦉 — P1 documenté, P2 appliqués (règle parallélisation + verdict cache).*
