# Dobby Pocket & mobile — apports, défauts et procédure d'installation

> 2026-11-30 · Dobby · Projet `01_AI_IT_TOOLS`
>
> Statut : **artefacts livrés** (prompts + lanceur + générateur). Le déploiement sur les
> appareils de JC (Cherry Studio / Open WebUI / raccourci Siri CarPlay) reste **à valider**.
> Document complémentaire de `2026-11-30_dobby_mobile_optimisation-tokens-et-installation.md`
> (qui porte sur l'optimisation des tokens et l'archi distante ; celui-ci porte sur les
> **briques livrées** et leur bilan apports/défauts).

---

## 1. Objectif

Dialoguer avec Dobby hors du bureau (iPhone / iPad), en voix mains-libres (CarPlay), avec un
bootstrap complet, en maîtrisant coût et latence. Réponse de cette session : Dobby est **texte
sous-jacent** — la voix est une couche de transport (dictée → texte → modèle → synthèse vocale),
donc le prompt système (identité + règles + état) reste intact en mode vocal.

## 2. Briques livrées (artefacts)

| Artefact | Chemin | Rôle |
|---|---|---|
| Prompt mobile (voix) | `JCH_Inbox/99_SYSTEM/dobby-mobile-prompt.md` | Dobby conversationnel, sans workspace, optimisé voix |
| Prompt pocket (terminal) | `JCH_Inbox/99_SYSTEM/dobby-pocket-prompt.md` | Dobby léger, outils disponibles, contexte réduit |
| Mode `--pocket` | `bin/dobby.sh` (flag `--pocket` / `-k`) | 4ᵉ niveau de bootstrap, entre `complet` et `quick` |
| Générateur de snapshot | `scripts/pka_pocket_build.py` | Régénère la section « état des projets » des 2 prompts |

La section snapshot des deux prompts est dérivée d'`etat-projets.md` (one-pager canonique) —
plus de duplication manuelle de l'état (« un champ = un seul écrivain »).

---

## 3. Apports / Défauts

### 3.1 Apports

- **Dobby hors bureau** : un seul condensé (~10 Ko) porte l'identité, les règles absolues, le
  profil JC et l'état des projets — utilisable en voix comme en texte.
- **La voix respecte le prompt système** : parce que DeepSeek n'a pas de modèle audio natif, toute
  voix passe par dictée + synthèse ; le `system` prompt n'est jamais contourné.
- **Lancement léger** : `./bin/dobby.sh --pocket` démarre Dobby sans régénérer le bootstrap
  complet (~2 871 lignes) — adapté au conseil, à l'arbitrage et à la planification rapide.
- **Snapshot toujours frais** : régénéré à chaque lancement `--pocket`, sourcé depuis
  `etat-projets.md` (déjà seuillé à 7 j dans le harnais).
- **Conformité aux règles SOUL** : adresse « JC, », concision, prix/fait sourcé, `--dry-run` par
  défaut, pas d'état inventé — toutes reprises dans les deux prompts.

### 3.2 Défauts / limites

- **CarPlay verrouillé sur Siri** : Apple n'a pas encore ouvert CarPlay aux IA vocales tierces.
  En voiture, la seule voie mains-libres aujourd'hui est un raccourci Siri (question → API → Siri
  lit la réponse), pas une conversation temps réel.
- **Pas de voix native DeepSeek** : la latence est celle d'une dictée + génération + synthèse,
  plus lente qu'un modèle audio temps réel (type Gemini Live / OpenAI Realtime).
- **Mode mobile = conversationnel** : le prompt mobile interdit de prétendre lire/écrire des
  fichiers — Dobby « de poche » conseille et prépare, il n'opère pas.
- **Mode pocket = contexte réduit** : pour un travail de fond (audit, décision structurelle,
  longue session), il faut relancer en `complet` (`./bin/dobby.sh`).
- **Cherry Studio mobile en TestFlight** : distribution officielle par bêta, pas encore en App
  Store stable ; méfiance vis-à-vis de l'app « Shanghai Qianhui » non officielle.
- **Snapshot embarqué = one-pager complet** : plus long (~150 lignes) qu'une liste condensée, mais
  juste et toujours sourcé — compromis assumé (correct > court).

### 3.3 Synthèse par canal

- **Bureau / travail de fond** → `./bin/dobby.sh` (complet, outils, full bootstrap).
- **Bureau / conseil rapide** → `./bin/dobby.sh --pocket` (léger, outils, snapshot frais).
- **Hors bureau / dictée** → client mobile (Open WebUI ou Cherry Studio) + `dobby-mobile-prompt.md`.
- **Voiture / mains-libres** → raccourci Siri + API DeepSeek + prompt mobile (à monter, §4.3).

---

## 4. Procédure d'installation

### 4.1 Terminal — mode pocket (déjà monté, à vérifier)

```bash
[M5] cd /Users/jchavauxm5/PKA_JCH
[M5] zsh -n bin/dobby.sh                          # syntaxe OK attendue
[M5] ./bin/dobby.sh --pocket                      # deepseek-tui : lancement léger (sans régénération)
[M5] ./bin/dobby.sh --pocket --model local        # Dobby léger sur Ollama M1
```

### 4.2 Mobile — prompt condensé (Open WebUI ou Cherry Studio)

1. Héberger un client qui accepte un `system` prompt personnalisé et l'API DeepSeek :
   - **Open WebUI** (recommandé, auto-hébergé, données à soi) : app iOS + config endpoint
     OpenAI-compatible DeepSeek (`https://api.deepseek.com`, clé depuis `platform.deepseek.com`).
   - **Cherry Studio mobile** (TestFlight officiel) : créer un agent « Dobby ».
2. Coller le contenu de `JCH_Inbox/99_SYSTEM/dobby-mobile-prompt.md` comme `system` prompt de
   l'agent (Open WebUI → « System Prompt » ; Cherry Studio → instructions de l'agent).
3. Régénérer le snapshot si besoin avant de copier :
   ```bash
   [M5] python3 scripts/pka_pocket_build.py
   ```
4. Tester une dictée ; vérifier que Dobby répond par « JC, » et reste concis.

### 4.3 Voiture — CarPlay (raccourci Siri, à monter)

CarPlay ne laisse passer que Siri aujourd'hui. Recette prévue (non déployée) :

1. Créer un raccourci Siri « Dobby » : action « Dicter du texte » → action « Récupérer le contenu
   d'une URL » (`POST https://api.deepseek.com/chat/completions`, corps JSON avec
   `messages = [{role: system, content: <dobby-mobile-prompt>}, {role: user, content: <dictée>}]`).
2. Lire la réponse : « Énoncer le texte » (Siri lit la réponse du modèle).
3. Activer « Hey Siri » + autoriser le raccourci en CarPlay (bouton volant → « Dis Siri, Dobby… »).
4. La clé API vit dans le raccourci (jamais dans un prompt public) ; la conversation est un
   échange question/réponse, pas un flux temps réel.

### 4.4 Régénération automatique du snapshot

- À chaque `./bin/dobby.sh --pocket` : le générateur rafraîchit les deux prompts.
- Manuel : `python3 scripts/pka_pocket_build.py` (et `--check` pour l'état).
- Optionnel (non monté) : LaunchAgent quotidien `pka-pocket-build` pour un snapshot frais même
  sans lancer pocket (utile pour le prompt copié dans un client mobile).

---

## 5. Décisions d'architecture à retenir

- **Voix = transport, pas un autre cerveau** : DeepSeek étant texte-only, le prompt système marche
  tel quel en voix ; pas besoin d'un modèle audio séparé pour « être Dobby ».
- **`--pocket` = 4ᵉ mode**, hiérarchie : `complet` > `pocket` > `quick` > `project`.
- **Un seul écrivain par champ** : l'état des projets reste dans `etat-projets.md` ; les prompts
  le dérivent, ne le recopient plus.
- **CarPlay = Siri-only tant qu'Apple n'ouvre pas CarPlay aux IA tierces** (annoncé, pas livré).

*Document généré par Dobby 🦉 — 2026-11-30.*
