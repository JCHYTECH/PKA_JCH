---
date: 2026-11-30
tags: [daily, PKA, session]
type: daily
status: active
---

# 2026-11-30 — Dobby mobile vocal et optimisation du contexte

## Session — 09:25 — Dobby mobile vocal et optimisation du contexte

### Contexte
- Modèle : kimi-code
- Projet : AI_IT_TOOLS

### Résumé
Architecture mobile et vocale définie pour Dobby : Cherry Studio comme client iPhone/iPad d’un agent complet sur M5, Siri/Raccourcis pour le pilote CarPlay, accès par Tailscale. Stratégie de réduction des coûts et de la latence fondée sur un bootstrap complet initial puis un contexte opérationnel compact. Le chantier vidéo WildLens reste en pause jusqu’au visionnage par JC.

### Actions
- Audit des briques vocales, du bootstrap, du bot Telegram et des accès Tailscale existants ; aucune installation ni exposition réseau réalisée.
- Recherche web officielle sur Cherry Studio Mobile, les agents Desktop distants, la voix, Kiro de Renaud Dékode, Siri et les contraintes CarPlay.
- Mesure du bootstrap consolidé : 221 937 caractères, estimation de 55 000 à 74 000 tokens hors historique et réponses.
- Création de JCH_Inbox/03_PROJECTS/01_AI_IT_TOOLS/2026-11-30_dobby_mobile_optimisation-tokens-et-installation.md, avec apports, défauts, installation et validations.
- Impression du document via bin/pka-print sur EPSON ET-8550, job CUPS EPSON_ET_8550_Series-562 confirmé en cours.
- Capture de la préférence mobile de JC dans la mémoire PKA, fait 46.

### Décisions
- Conserver le cerveau, les fichiers, les outils et la mémoire sur le M5 ; ne pas utiliser une simple application mobile avec une clé API comme substitut à Dobby.
- Retenir Cherry Studio pour iPhone/iPad et Siri/Raccourcis pour un premier dialogue CarPlay tour par tour.
- Appliquer le principe bootstrap complet au démarrage, contexte compact ensuite, avec relecture des sources à la demande.
- Utiliser la dictée système ou SenseVoice et les voix système pour le pilote, sans envoi d’audio au modèle.
- Ne pas modifier le pilote vidéo WildLens pendant sa maturation et son attente de validation par JC.

### Prochaines étapes
- Installer et configurer Cherry Studio Desktop et Mobile, appairer les appareils puis tester le bootstrap réel, la voix et l’accès Tailscale hors du bureau.
- Mesurer tokens non cachés, cache, latence, coût et qualité avant d’automatiser la compaction ou le routage des modèles.
- Développer une passerelle Siri authentifiée et limitée à Tailscale, puis tester dans le véhicule à l’arrêt.
- Visionner le prototype WildLens édition 1 avant toute évolution ou publication.
- Renommer ou versionner explicitement le document mobile, actuellement ignoré par la règle .gitignore *token*.
