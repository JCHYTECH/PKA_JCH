---
title: Benchmark Nod (n8n) vs Cherry Studio — canal WhatsApp
date: 2026-12-02
projet: 01_AI_IT_TOOLS
status: terminé — 5 tests + voix, Nod désinstallé (verdict « n'apporte rien de plus »)
---

# Benchmark Nod (n8n) — canal WhatsApp, M5 local

## Configuration testée

| Élément | Valeur |
|---|---|
| App | Nod v0.10.6 (arm64, DMG signé/notarié) |
| Hôte | M5 (macOS 26.7.3), local — **pas le VPS** |
| Modèle | **DeepSeek V4 Pro** (provider natif DeepSeek) |
| Canal | **WhatsApp** (QR, client Baileys non officiel) |
| Apps (Composio) | **Non connectées** (skip au benchmark) |

## Résultats par test

| # | Test | Résultat |
|---|---|---|
| 1 | Canal WhatsApp (aller-retour) | ✅ opérationnel |
| 2 | Recherche web factuelle (HA OS) | ✅ **exacte** : 18.5, 6 nov 2026, source GitHub correcte — zéro hallucination |
| 3 | Rappel programmé (Time Machine, 3 Dec 09:00) | ✅ accepté + planifié, sur V4 Pro |
| 4 | Mémoire (garage Lupo 15 jan 2027) | ✅ date restituée |
| 5 | Latence | 3 min cold start → **15 s chaud** (recherche web) |

## Ce que Nod a vs Cherry Studio

- **Exécution réelle** : navigation web avec son propre navigateur, programmation de rappels, mémoire persistante, fichiers. Cherry Studio n'est qu'un **client de chat** qui relaie Dobby — il n'agit pas.
- **Canal WhatsApp natif** : sans Tailscale (passe par les serveurs WhatsApp). Cherry Studio exige Tailscale → API M5.
- **Autonomie** : schedules + mémoire gérés par Nod lui-même.

## Limites constatées

- **Cold start 3 min** au premier message (worker + modèle).
- **M5 doit rester éveillé** pour les schedules (pas de serveur cloud).
- **Apps (Gmail/agenda) non testées** — exigent Composio (skip).
- **WhatsApp QR = Baileys non officiel** → risque documenté de restriction de compte.
- `deepseek-v4-flash` écarté : modèle faible pour le safety check (cohérent avec la règle PKA).

## Voix — test additionnel (02/12)

- **Entrée (STT)** : ✅ Nod transcrit et comprend les notes vocales WhatsApp — malgré DeepSeek texte-only (Nod embarque sa propre transcription, voix locales gratuites).
- **Sortie (TTS)** : ⚠️ Nod répond en **fichier WAV** (cliquer pour écouter), pas en note vocale WhatsApp native inline.
- **Implication Dobby mobile** : la voix Nod = modèle « messages vocaux » (dictée entrante + fichier audio sortant), pas une conversation vocale continue type Siri/Gemini Live. Pour du hands-free en voiture, le WAV à cliquer = friction. La voie conversationnelle reste Dobby (Whisper dictée + TTS) ou Gemini Live.

## Bonus découverte

La requête HA a révélé que **HAOS 18.5 est une release sécurité RPi-only** (CVE-2026-98432, use-after-free IPv4, kernel 6.18.59) alors que Lupo était en 18.3 au 25/11. → **TTD IOT ajouté** (mise à jour RPi Home + Lupo).

## Verdict

**Nod n'est pas un remplaçant de Cherry Studio + Dobby — c'est un complément.**

- **Cherry Studio + Dobby** = frontend de chat vers l'orchestrateur PKA (écosystème complet : team, skills, team.db, projets, graphify, mémoire PKA).
- **Nod** = agent personnel autonome (tâches réelles, rappels, mémoire propre) mais **sans l'écosystème PKA**.

Usage possible : un « agent de vie quotidienne » (rappels, recherches rapides, petites automatisations) à côté de Dobby. Pas un remplacement.

## Actions

- **P1 · Forge/Araignée** — intégrer le pattern **Vault** (credentials isolés du modèle) + **permission model** (seul l'utilisateur autorise) au harnais Dobby et `decision-gate`.
- **P2 · JC (à trancher)** — garder Nod comme assistant quotidien WhatsApp en complément de Dobby, ou le désinstaller après benchmark.
- **✅ P1 · IOT** — mise à jour HAOS 18.5 (déjà ajouté au TTD IOT).

## Références

- Analyse transcript : `TEAM_Inbox/2026-12-02_dobby_analyse-transcript-nod-n8n.md`
- Transcript : `JCH_Inbox/03_PROJECTS/01_AI_IT_TOOLS/99_REFERENCES/nod-agent-personnel-n8n_2026-12-02/`
- Thread : `JCH_Inbox/03_PROJECTS/01_AI_IT_TOOLS/thread-ai-it-tools.md`
