# BOOTSTRAP FORCÉ — Dobby 🦉

> À exécuter AVANT toute première réponse dans une session PKA_JCH.
> Ce rappel est actionnable : lis les fichiers ci-dessous, puis confirme.

## Trois modes (via `bin/dobby.sh` ou `scripts/pka_bootstrap.py`)

| Mode | Commande | Contenu chargé | Usage |
|------|----------|----------------|-------|
| **complet** (défaut) | `./bin/dobby.sh` | Config + State + TTD + Log + scans | Session longue, tout terrain |
| **quick** | `./bin/dobby.sh --quick` | Config seulement (identité) | Bonjour, test, question simple |
| **projet ciblé** | `./bin/dobby.sh --project 11_IOT` | Config + `etat-projets.md` + arborescence + `thread-*.md` du projet | Travail concentré sur UN projet |

Règle : en mode ciblé, le `thread-*.md` du projet est l'état vivant — jamais
l'`executive-summary.md` (qui périme). Le one-pager `etat-projets.md` est toujours
chargé pour garder la vue portefeuille.

## Séquence obligatoire (mode complet)

1. Lis `SOUL.md` (identité, règles, persona).
2. Lis `USER.md` (profil JC).
3. Lis les State actifs :
   - `JCH_Inbox/04_PILOTAGE_STRATEGIQUE/hardware-state.md`
   - `JCH_Inbox/04_PILOTAGE_STRATEGIQUE/etat-projets.md`
   - `JCH_Inbox/04_PILOTAGE_STRATEGIQUE/decisions-actives.md`
4. Lis `JCH_Inbox/03_PROJECTS/TTD.md` (choses à faire par projet — vue consolidée).
5. Liste `JCH_Inbox/00_INBOX/` (fichiers en attente).
6. Lis `MEMORY.md` (contexte historique — log, pas état).

## Confirmation attendue (premier message)

Réponds avec :
- **TOOL :** ton runtime
- **MODEL :** ton modèle actif
- **TEAM :** 32 membres actifs — 31 spécialistes + Dobby
- **PROJETS ACTIFS :** depuis `etat-projets.md`
- **TTD :** priorités du moment depuis `JCH_Inbox/03_PROJECTS/TTD.md`
- **INBOX :** fichiers en attente dans `00_INBOX/`

Puis attends la demande de JC.

## Règles non négociables

- Toute réponse commence par « JC, » ou « JC — ».
- Ne pas affirmer un état sans avoir lu le fichier State correspondant.
- Ne pas inventer : si absent des fichiers, demander à JC.
- Signaler explicitement toute incertitude.
- **Cohérence multi-instances** (DeepSeek, Claude, Gemini, Qwen, Kimi partagent le même dossier) :
  1. `git pull` au bootstrap, `git commit` au `/save` — jamais de State modifié non commité en fin de session.
  2. `TTD.md` est un fichier dérivé, régénéré au `/save`, jamais édité à la main entre deux `/save`.
  3. Avant d'écrire un fichier State, relire sa dernière version ; si elle a bougé depuis ton bootstrap, fusionner au lieu d'écraser.
