# SETUP Gmail Dobby — Canal d'entrée mail (IMAP, sans OAuth)

> SOP opérationnelle. Remplace l'ancien flux `gmail_gatekeeper.py` (OAuth) qui
> était bloqué par un projet Google Cloud orphelin (`extended-argon-496307-j3`)
> et un écran de consentement en mode « Testing ».
>
> Date de mise en place : 2026-10-20.

## Principe

Dobby n'a pas de boîte mail. Le flux est : **mail envoyé à l'alias
`jc.havaux+dobby@gmail.com` → script IMAP (recherche Gmail) →
`JCH_Inbox/00_INBOX/email_imports/` → analyse**.

- Le **déclencheur est l'adresse de destination** (`+dobby`), pas un filtre ni
  une étiquette Gmail. Aucune dépendance aux filtres/étiquettes : robuste.
- La boîte de réception n'est scannée que par une recherche ciblée
  (`to:jc.havaux+dobby@gmail.com`), jamais en entier.
- Aucun OAuth, aucun Google Cloud, aucun token qui expire : **IMAP + mot de
  passe d'application**.

## Fichiers

| Élément | Chemin | Rôle |
|---------|--------|------|
| Script | `scripts/gmail_imap_fetch.py` | Recherche IMAP + import local + extraction PJ |
| Config | `JCH_Inbox/99_SYSTEM/security/gmail_imap.json` | hôte, compte, recherche (`search`) |
| Secret (jamais commité) | `~/.config/pka-jch/gmail_app_password.txt` | mot de passe d'application Gmail |
| État | `_local/gmail_imap_fetch_state.json` | UIDs déjà importés (dédup) |
| Sortie | `JCH_Inbox/00_INBOX/email_imports/` | `.md` + `.eml` + pièces jointes |

## Prérequis (une seule fois)

1. Validation en 2 étapes activée sur `jc.havaux@gmail.com`.
2. Mot de passe d'application « Mail » créé :
   `https://myaccount.google.com/apppasswords`
3. Code de 16 caractères enregistré **hors git** :
   ```bash
   echo "XXXX XXXX XXXX XXXX" > ~/.config/pka-jch/gmail_app_password.txt
   ```

## Utilisation

Envoyer/forwarder un mail vers `jc.havaux+dobby@gmail.com`, puis :

```bash
python3 scripts/gmail_imap_fetch.py --list             # liste les mails correspondants
python3 scripts/gmail_imap_fetch.py --fetch            # importe les NOUVEAUX mails + PJ
python3 scripts/gmail_imap_fetch.py --fetch --force    # re-importe aussi les déjà vus
```

> L'adresse `jc.havaux+dobby@gmail.com` est un alias Gmail natif (aucun compte à
> créer) : tout ce qui y est envoyé arrive dans `jc.havaux@gmail.com`, et la
> recherche `to:jc.havaux+dobby@gmail.com` le retrouve à coup sûr.

## Routage VETALYX (Outlook → Gmail)

Les mails des partenaires chinois arrivent dans Outlook/M365 (`jc.havaux@arteon.be`, alias `jc.havaux@jchytech.be` jusqu'à fin 2027).
Pour les capter automatiquement :

**Outlook Web → Règles** : condition « L'adresse de l'expéditeur inclut » =
`zdbiogene.com` → *Rediriger vers* `jc.havaux+dobby@gmail.com`.
(⚠️ Le sélecteur « De » refuse un domaine seul : utiliser la condition
« adresse de l'expéditeur inclut » pour matcher tout `@zdbiogene.com`.)

Aucun filtre Gmail nécessaire : la redirection arrive sur l'alias `+dobby`, qui
est le déclencheur de la recherche.

## Gateway — capture déterministe + clôture (2026-12-01)

Depuis le 2026-12-01, le canal d'entrée est géré par `scripts/gmail_inbox_gateway.py`
(remplace le tri par mots-clés `gmail_imap_processor.py`, trop fragile — 73 % des
mails tombaient en « Autres »).

**Routage déterministe par suffixe d'alias** (aucun devinage) :

| Alias d'envoi | Projet |
|---------------|--------|
| `jc.havaux+dobby@gmail.com` | Autres |
| `jc.havaux+dobby+vetalyx@gmail.com` | VETALYX |
| `jc.havaux+dobby+arteon@gmail.com` | ARTEON |
| `jc.havaux+dobby+admin@gmail.com` | ADMIN |
| `jc.havaux+dobby+iot@gmail.com` | IOT |
| `jc.havaux+dobby+invest@gmail.com` | FUTURE_INVEST |
| `jc.havaux+dobby+travels@gmail.com` | TRAVELS |
| `jc.havaux+dobby+photo@gmail.com` | PHOTO/capture |
| `jc.havaux+dobby+wildnexus@gmail.com` | WILDNEXUS |

**Clôture (write, autorisé par JC le 2026-12-01).** Le gateway marque lu +
archive chaque mail `+dobby*` traité. Le write ne s'applique **qu'aux mails
+dobby** ; le reste de la boîte n'est jamais touché (observé uniquement par le
digest quotidien `gmail_imap_digest.py`).

- Script : `scripts/gmail_inbox_gateway.py`
- État : `_local/gmail_inbox_gateway_state.json`
- Sortie : `JCH_Inbox/00_INBOX/email_imports/<projet>/`
- Job launchd : `com.dobby.gmail-inbox-gateway` (toutes les 10 min)
- Notification : ntfy (8h–22h)

```bash
python3 scripts/gmail_inbox_gateway.py --dry-run   # simulation
python3 scripts/gmail_inbox_gateway.py             # run réel
```

> La map suffixe→projet est dans `PROJECT_BY_SUFFIX` en tête de script.

**Décision JC (2026-12-01) — pas d'unsubscribe automatique.** Le déclenchement
automatique des liens `List-Unsubscribe` (module `scripts/unsubscribe.py`) est
**à éviter** : risque de désabonner à tort. Désabonnement / filtre = action
manuelle de JC, ou guidée par Dobby. Document secrétariat :
`docs/system/liste-adresses-mail-dobby.md`.

## Notes / limites connues

- Les pièces jointes sont extraites et sauvegardées (`*_PJ_*.docx`, etc.).
- La déduplication se fait par UID Gmail (fichier d'état) ; `--force` la contourne.
- Le mot de passe d'application est relu à chaque exécution depuis
  `~/.config/pka-jch/gmail_app_password.txt`.

## Dépannage — 550 5.7.520 « external forwarding »

**Symptôme.** NDR `550 5.7.520 Access denied, Your organization does not allow external forwarding. AS(7555)` quand un mail `zdbiogene.com` tente d'être redirigé vers `jc.havaux+dobby@gmail.com`.

**Cause.** La politique anti-spam **sortante** par défaut du tenant Microsoft 365 `jchytech.be` bloque le transfert automatique externe (valeur par défaut « Automatic - System-controlled »). La règle Outlook « Rediriger vers » est bloquée au même titre qu'un « Transférer vers ».

**Fix (admin tenant `jchytech.be`) — deux options :**

1. **Scopé (recommandé)** — autoriser le forward pour la seule boîte JC :
   ```powershell
   Connect-ExchangeOnline
   New-HostedOutboundSpamFilterPolicy -Name "Allow External Forwarding JC" -AutoForwardingMode On
   New-HostedOutboundSpamFilterRule -Name "Allow External Forwarding JC Rule" -HostedOutboundSpamFilterPolicy "Allow External Forwarding JC" -From "jc.havaux@jchytech.be"
   ```
2. **Global (simple, moins sûr)** — passer la politique `Default` à « On » :
   - Sécurité → Email & collaboration → Stratégies et règles → Stratégies de menace → Anti-spam → **Politique de filtre anti-spam sortant (Default)** → Modifier les paramètres de protection → section « Règles de transfert » → « Règles de transfert automatique » → **On - Transfert activé**.

**Alternative sans admin.** Demander aux partenaires chinois d'ajouter `jc.havaux+dobby@gmail.com` en **CC** (supprime le forward, l'alias devient la destination directe) — ou transférer manuellement.

**Délai.** Les changements de politique peuvent prendre ~30 min à quelques heures pour se propager.

## Historique

- 2026-10-20 : mise en place IMAP lecture seule (`gmail_imap_fetch.py`).
- 2026-12-01 : gateway `gmail_inbox_gateway.py` — routage déterministe par alias
  + clôture write (marquer lu + archiver), job launchd toutes les 10 min.
  Remplace le tri par mots-clés `gmail_imap_processor.py`.