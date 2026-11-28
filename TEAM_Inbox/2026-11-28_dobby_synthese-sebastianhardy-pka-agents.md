# Synthèse — Sebastian Hardy : système d'agents + Obsidian → PKA

> Dobby 🦉 — 2026-11-28.
> Source : reels `@sebastianhardy_` (système d'agents « grow my businesses while I train » + reel Obsidian DXA2z9LgrPN).

---

## 1. Les idées de Hardy

1. **Agents spécialisés par étape** (recherche / écriture / montage / planification).
2. **Boucle d'apprentissage continue** (toutes les 6 h) : lire les chiffres, ajuster le prochain coup.
3. **Approbation humaine** en dernier ressort.
4. **Obsidian** : la valeur = les **backlinks** (le graphe), pas les notes ; l'IA doit **relier les notes connexes à chaque sauvegarde**.

## 2. Mapping PKA (ce qui existe déjà)

| Idée Hardy | Équivalent PKA | Statut |
|---|---|---|
| Agents spécialisés | 31 spécialistes + sous-agents (`agent_open`) | ✅ couvert |
| Boucle d'apprentissage | `pka-loop`, `forge-loop`, `bench-loop`, `edge-ai-loop`, `arbor-research` + retro-digest + skill-generator | ✅ couvert (cadence cron quotidienne suffit) |
| Approbation humaine | `decision-gate` + règle `publish --confirm` | ✅ couvert |
| Graphe de connexions | `graphify` + `obsidian-knowledge-graph` | 🟡 partiel (batch, pas auto) |

## 3. Le gap réel — ce qui manque

L'insight transférable d'Obsidian, c'est l'**auto-reliaison à la sauvegarde**, pas le batch :

- On a le **batch** (`obsidian_knowledge_inventory.py` : inventaire → dry-run → appliquer sur demande).
- On n'a **pas** l'auto-reliaison « à chaque sauvegarde » : que chaque nouvelle note se relie automatiquement aux notes connexes existantes.

C'est exactement le point de Hardy : *« configure memory files to actively search for related notes and link them every time it saves. »*

## 4. Actions concrètes

**P1**
- **B1 — Auto-reliaison wikilink à la sauvegarde** : étendre le hook mémoire (`bin/pka-memory-hook` / `bin/pka-vault_maintenance`) pour **suggérer + relier** les notes connexes à chaque nouvelle note, en **dry-run d'abord** (jamais de modification sans validation JC). Cible : `scripts/obsidian_knowledge_inventory.py` ou le hook de sauvegarde.

**P2**
- **B2 — Learn loop sur les loops existantes** : vérifier que chaque loop PKA mesure + ajuste après chaque run (déjà partiel dans forge-loop/bench-loop) ; documenter l'écart, pas le sur-bâtir.
- **B3 — (option) Veille** : rapprocher la « news AI » de Hardy de la veille déjà active (`forge_watch`, `dobby_veille`). Rien à créer, éventuellement à recadrer.

## 5. Honnêteté

- « Le système tourne pendant que je m'entraîne » = **marketing d'influence**. La vraie valeur transférable se réduit à deux choses : (a) la boucle **approuve + apprend**, (b) l'**auto-reliaison Obsidian**. Le reste, PKA le fait déjà mieux et de façon plus rigoureuse (garde-fous, States, thread files).
- Ne pas importer la cadence « 6 h » : PKA est un système de pilotage, pas une ferme à contenu.
