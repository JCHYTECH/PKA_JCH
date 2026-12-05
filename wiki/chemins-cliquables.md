# Pense-bête — Chemins cliquables & Finder

> Comment ouvrir / localiser un fichier depuis une réponse de Dobby.
> Dernière mise à jour : 2026-12-05 — passage à `obsidian://advanced-uri` (`openmode=split`, le terminal reste visible) + plugin **Advanced URI** v2.2.1 installé.

## Le geste (quand la souris est sur le lien)

- **iTerm2** : `⌘ Cmd + clic`
- **Terminal.app** : `⌘ Cmd + double-clic` (ou clic droit → « Ouvrir l'URL »)

## Les 3 formats selon le besoin

| Besoin | Format | Exemple |
|--------|--------|---------|
| Ouvrir une note `.md`, PDF ou image **du vault** (panneau scindé) | `obsidian://advanced-uri?vault=PKA_JCH&filepath=…&openmode=split` | `obsidian://advanced-uri?vault=PKA_JCH&filepath=JCH_Inbox/03_PROJECTS/07_TRAVELS/PKA-DECOUVERTES/VALIDATED_PLACES/2026-11-28_Burg-Satzvey&openmode=split` |
| Ouvrir un autre type (`.docx` `.json` `.py` `.csv`) ou **hors vault** | `file:///…` | `file:///Users/jchavauxm5/PKA_JCH/…/fiche.docx` |
| **Localiser dans Finder** (sélectionner le fichier) | commande `open -R <chemin>` | `open -R /Users/jchavauxm5/PKA_JCH/…/fiche.md` |

> « Voir dans le Finder » n'a **pas de geste souris** : c'est une commande (`open -R`), que Dobby peut lancer pour toi.

## ⚠️ Règle de sécurité — ne jamais fermer la fenêtre Zsh

Pour **ouvrir un fichier**, on n'utilise **jamais** `osascript … "do script"` ni de pilotage de Terminal.app : ça ouvre/contrôle/ferme des fenêtres du terminal (incident JC). Les 3 formats ci-dessus sont **passifs** (schéma URL ou commande `open` non-bloquante) → aucun risque pour la session Zsh.

Distinction utile :
- `osascript … "do script"` → ⛔ pilote Terminal.app (flux Hub/save). Trace : `TEAM_Inbox/2026-11-26_forge_architecture-harnais-dobby.md` (l. 411, 889).
- `osascript … "with administrator privileges"` → ✅ sûr (dialogue mot de passe natif, TeamViewer 2026-11-17). Ne touche pas aux fenêtres.

## Vault Obsidian

- **Principal** : `PKA_JCH` = `/Users/jchavauxm5/PKA_JCH` — schéma `obsidian://` enregistré (vérifié).
- **Secondaire** : `PKA Capture` (iCloud) — web clipper iPad → `bin/pka-clip-pull` → `JCH_Inbox/00_INBOX/web-clips/`.
- Plugins installés : dataview, templater, quickadd, obsidian-git, linter, terminal, column-explorer, omnisearch.

## Vérification 2026-11-29 (test réel)

- `open "obsidian://open?vault=PKA_JCH&file=…Burg-Satzvey"` → exit 0, note ouverte (`lastOpenFiles[0]` = la fiche), shell resté vivant.
- `open -R …Burg-Satzvey.md` → exit 0, Finder activé, shell resté vivant.
