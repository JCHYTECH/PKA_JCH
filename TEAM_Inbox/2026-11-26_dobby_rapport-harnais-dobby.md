# Rapport — Harnais Dobby
### Refonte du Hub JCH en interface de pilotage

**Date** : 26 novembre 2026 · **Auteur** : Dobby 🦉 (orchestrateur PKA_JCH)

---

## 1. Résumé exécutif

Le Hub JCH — un tableau de bord qui *affichait* l'état du système — a été transformé en **harnais Dobby** : une surface de pilotage unique qui donne à son opérateur le contrôle direct d'une équipe de 32 agents IA et de 10 projets. Le chantier livre 6 pages, un cockpit à 8 zones, 8 actions « self-service », un routage multi-modèles, et une consolidation des données sur des sources uniques. Le tout reste **local-first** (aucune donnée chez un tiers) et **indépendant du modèle**.

## 2. Le constat de départ

Le système savait déjà faire ~65 opérations ; le Hub n'en exposait qu'une dizaine. Diagnostic croisé de 4 experts :

- 3-4 listes de projets divergentes selon le fichier consulté.
- Un fichier de tâches consolidé (`TTD.md`) jamais régénéré automatiquement.
- Cinq fichiers se déclarant « source de vérité » en même temps.
- Des coûts et une fraîcheur des données non mesurés.

En une phrase : **personne ne possédait les champs** — le problème n'était pas le stockage, mais la propriété et la génération des données.

## 3. Ce qui a été fait

Le travail suit les **4 natures du harnais** (ergonomique / fonctionnel / organisationnel / structurel) :

- **Ergonomique (l'interface)** — un cockpit de 8 zones (priorité du jour, radar d'état, commandes, file de validation, activité, livrables, santé, inbox) + 5 pages thématiques.
- **Fonctionnel (les capacités)** — un catalogue déclaratif d'actions, avec `dry-run` par défaut (aucune action destructive sans aperçu).
- **Organisationnel (les workflows)** — jobs asynchrones, kanban alimenté par les tâches réelles, routage modèles à 3 niveaux.
- **Structurel (les garde-fous)** — trois fichiers font foi (actions, routage, états), un filet de non-régression automatique, et 4 niveaux de permissions.

## 4. Architecture (l'essentiel)

- **6 couches** : interface → routeur HTTP → domaines → actions → routage modèles → exécution.
- **API versionnée** (`/api/v1/…`) avec table de routes déclarative.
- **Sources uniques** : `actions-catalogue.json` (actions), `models-routing.json` (routage), `state-manifest.yaml` (états).
- **Règle d'or** : « un champ = un seul écrivain ».

## 5. Résultats vérifiés

- 13 pages servies, 18 routes d'API non-régressives (filet de contrôle vert à chaque étape).
- Routage par tâche fonctionnel (ex. « rédiger un article photo » → modèle éditorial ; « firmware embarqué » → modèle local).
- Suppression des appels réseau redondants (soldes providers mis en cache).

## 6. Prochaines étapes

- Intégrer la régénération automatique des tâches à la sauvegarde de session.
- Trancher le sort de l'ancien connecteur de gestion de projet (Plane).

---

*Les détails techniques sont consignés dans les livrables de l'équipe (architecture, UX, schéma de données, veille) — disponibles sur demande.*
