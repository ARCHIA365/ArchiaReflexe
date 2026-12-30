# Connecteurs MCP : gouverner les accès de l'assistant

*Par Rodrigue Yengo, architecte et formateur, ARCHIA365*

Un connecteur s'installe souvent en quelques lignes. Chaque ligne ouvre pourtant un chemin entre votre assistant, vos données et un service. L'architecte doit rendre ce chemin visible.

## Le problème à résoudre

ARCHIA365 relie quatre outils à son assistant : recherche, extraction, navigateur et documentation. Aucun n'est dangereux par nature. Ensemble, ils permettent de lire un contenu extérieur, d'agir dans un navigateur et d'envoyer des informations à plusieurs services.

## Voir les flux

```mermaid
flowchart LR
  A[Assistant] --> R[Recherche]
  A --> F[Firecrawl]
  A --> P[Playwright]
  A --> C[Context7]
  R --> W[Web]
  F --> W
  P --> N[Navigateur isolé]
  C --> D[Documentation]
```

La combinaison compte autant que chaque outil. Une page lue par un connecteur peut contenir une consigne qui pousse l'assistant à agir avec un autre.

## Appliquer le droit minimal

| Connecteur | Besoin | Limite à fixer |
|---|---|---|
| Recherche | Trouver une source | Aucune donnée client |
| Firecrawl | Lire une page | Fonctions et sites utiles |
| Playwright | Tester notre site | Profil isolé, sans compte personnel |
| Context7 | Lire une documentation | Aucun code interne dans la question |

La documentation de Playwright MCP précise que la liste des origines autorisées n'est pas une barrière de sécurité. L'isolement doit donc être assuré autour du navigateur.

## Contrôler le cycle de vie

```mermaid
flowchart TB
  B[Besoin] --> V[Vérification]
  V --> I[Version figée]
  I --> U[Usage tracé]
  U --> R{Revue}
  R -->|Utile| I
  R -->|Inutile| S[Suppression]
```

## Relier aux CIS Controls v8.1

| Domaine | Application |
|---|---|
| 2. Inventaire des logiciels | Registre des connecteurs |
| 4. Configuration sécurisée | Versions figées et secrets protégés |
| 6. Gestion des accès | Droits minimaux |
| 15. Fournisseurs de services | Conditions et données envoyées |

## Ce que l'architecte doit formaliser

1. Le besoin et le propriétaire.
2. Les données envoyées.
3. Le droit de lecture ou d'action.
4. La version et l'emplacement du secret.
5. La date de revue ou de suppression.

## Exemple de décision d'architecture

| Rubrique | Contenu |
|---|---|
| Contexte | Quatre connecteurs pour une équipe de développement |
| Décision | Trois connecteurs en lecture et un navigateur isolé |
| Raison | Les actions sont limitées à un site de test |
| Conséquence | Les nouvelles versions passent par une vérification |
| Révision | Tous les trois mois |

## À retenir

Un connecteur sans propriétaire ni date de revue est un accès oublié.

Pour pratiquer, suivez le lab 33.

## Vidéos connexes

- Reel 4, **Donnez les pouvoirs de Gemini à Claude Code** (relier un second modèle et gouverner le connecteur)
- Reel 11, **Installer un skill Claude en toute confiance** (lire un skill avant de l'installer)

**Sources :** [dépôt Context7](https://github.com/upstash/context7), [dépôt Firecrawl MCP](https://github.com/firecrawl/firecrawl-mcp-server), [dépôt Playwright MCP](https://github.com/microsoft/playwright-mcp) et [CIS Controls v8.1](https://www.cisecurity.org/controls/v8-1).
