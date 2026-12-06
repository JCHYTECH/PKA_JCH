---
name: vibe-coding-app
description: Construire une application (ou un outil) avec un codeur IA — Claude Code / ChatGPT Codex — via un prompt structuré en 5 étapes. Déclencher sur « construis une appli », « fais-moi un outil », « vibe coding », « build une app », « génère une application ».
---

# /vibe-coding-app — Construire une appli avec un codeur IA

> **Version PKA** — 2026-12-01 — Dobby 🦉, à partir de Renaud Varoqueaux (tuto OpenAI Image 2.6, 2026-11-08).
> Source : `TEAM_Inbox/2026-12-01_dobby_analyse-transcript-openai-image-2-6-appli.md`.

## Principe

Quand JC veut un outil/app sur mesure, ne pas empiler les modèles ou les agents, mais faire générer l'appli par un codeur IA (Claude Code ou ChatGPT Codex) piloté par un prompt structuré en **5 étapes**.

## Le prompt en 5 étapes

1. **Objectif final** — le but global (gagner du temps, uniformiser, automatiser), pas la spec technique. Donne la direction au codeur.
2. **Fonctionnalités attendues** — ce que l'appli doit faire.
3. **Expérience / UX** — ce que ça donne à l'écran.
4. **Contraintes techniques** — dont `.env` pour les secrets : *« tu n'écriras aucune clé API en dur ; elles sont dans un fichier `.env`, tu t'en sers »*.
5. **Livrable attendu** *(optionnel)* — appli + guide d'utilisation + icône + docs…

## Réflexe sécurité (non négociable)

- Jamais de clé API en dur dans le code généré → fichier `.env`.
- Clés créées sur `developer.openai.com` (API), pas l'abonnement ChatGPT.
- Validation humaine avant toute mise en ligne ou publication.

## Règles

- Déléguer l'exécution technique à **Forge** (#12) ; Dobby briefe et synthétise.
- Tester sur un cas réel avant de généraliser ; un seul outil à la fois.
- Les coûts réels (API) se mesurent, pas se devinent — vérifier le prix avant d'engager.
