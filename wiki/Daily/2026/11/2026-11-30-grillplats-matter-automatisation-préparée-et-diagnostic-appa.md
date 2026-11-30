---
date: 2026-11-30
tags: [daily, PKA, session]
type: daily
status: active
---

# 2026-11-30 — GRILLPLATS Matter — automatisation préparée et diagnostic appairage

## Session — 21:26 — GRILLPLATS Matter — automatisation préparée et diagnostic appairage

### Contexte
- Modèle : kimi-code
- Projet : 11_IOT

### Résumé
Préparation dans Home Assistant de la commande future des enceintes du bureau selon la sortie audio et l’application au premier plan sur le M5. Matter Server, Thread, Companion iOS et les capteurs macOS sont configurés ; le réseau Thread Apple est préféré. L’appairage de la prise IKEA GRILLPLATS reste en échec : aucun nœud, aucune entité de commande et aucune action électrique. Un rapport complet a été déposé dans l’inbox. Les chantiers WildLens et Dobby mobile ont déjà été sauvegardés séparément.

### Actions
- Sauvegarde complète du RPi puis installation et démarrage du Matter Server officiel ; intégrations Matter et Thread présentes.
- Connexion de Companion iOS au serveur Home et import du réseau Thread Apple comme réseau préféré.
- Activation des trois capteurs Companion macOS nécessaires : sortie audio utilisée, sortie active et application au premier plan.
- Création et déploiement du package grillplats-enceintes-bureau.yaml ; contrôle de configuration et redémarrage Home Assistant réussis. La cible switch reste inexistante tant que la prise n’est pas appairée.
- Tentatives d’appairage documentées ; les journaux consultés ne montrent pas de commissionnement, sans établir la cause.
- Rédaction de JCH_Inbox/00_INBOX/2026-11-30_grillplats-enceintes-rapport-appairage.md.
- Amélioration de la lisibilité Kimi avec le thème jc-contraste et validation de la configuration ; aucune garantie pour toutes les sorties de commandes.

### Décisions
- Déclencher la future prise seulement lorsque la sortie audio du M5 est utilisée avec Chrome ou Music au premier plan : allumage après 5 s, extinction après 90 s.
- Ne pas utiliser le micro, ne pas activer JavaScript from Apple Events dans Chrome et ne pas prétendre détecter précisément YouTube.
- Utiliser l’Apple TV comme routeur de bordure Thread ; ne pas flasher les dongles Sonoff, réinitialiser l’Apple TV ou installer une mise à jour corrective aveugle.
- Privilégier une tentative contrôlée avec erreur exacte et journaux, puis le test Apple Home avec partage Matter si nécessaire.

### Prochaines étapes
- Redémarrer simplement l’iPhone et l’Apple TV, remettre la prise en appairage puis effectuer une seule tentative en capturant le message exact et les journaux.
- Vérifier le réseau de l’Apple TV, le LAN/VLAN, IPv6 et mDNS ; si elle est en Ethernet, tester le même Wi-Fi que l’iPhone.
- Si l’échec persiste sans trace Matter, tester dans Apple Home puis partager vers Home Assistant.
- Après appairage : vérifier l’entité switch, tester ON/OFF sans enceintes, valider les libellés Chrome/Music, les délais, la commande manuelle et le sommeil du M5.
- Aucune validation de bout en bout ni aucune commande électrique n’a encore été réalisée.
