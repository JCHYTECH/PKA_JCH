# Archivage — pipeline email redondant (2026-12-02)

**Décision JC** : le routage par alias `jc.havaux+dobby+<projet>@gmail.com`
(`scripts/gmail_inbox_gateway.py`) remplace l'ancien flux en deux étapes.

## Archivé (réversible)

| Élément | Emplacement archive | Raison |
|---|---|---|
| `JCH_Inbox/00_INBOX/email_imports/` | `_local/archives/email_imports_2026-12-02/` | zone brute supplantée par le gateway (sans suffixe → `Autres`) |
| `scripts/gmail_imap_fetch.py` | `_local/archives/scripts/` | capture `+dobby` brute → redondante |
| `scripts/gmail_imap_processor.py` | `_local/archives/scripts/` | routage par mots-clés → remplacé par le gateway |
| `skills/gmail_imap_fetch/` | `_local/archives/skills/` | skill on-demand du fetch supprimé |
| `com.dobby.gmail-imap-processor.plist` | `~/Library/LaunchAgents/...plist.disabled` | job déjà déchargé |
| `JCH_Inbox/99_SYSTEM/email_routing.json` | `_local/archives/email_routing.json` | config mots-clés du processor, orpheline |

## Reste actif

- `scripts/gmail_inbox_gateway.py` — routage par alias `+dobby+<projet>` → `email_triage/<projet>/`
- `scripts/gmail_imap_digest.py` — digest quotidien (9h/14h/20h) → `email_digest/`

## Pour ranimer

- Restaurer les fichiers depuis `_local/archives/` et renommer le plist en enlevant `.disabled`.
