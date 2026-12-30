# MCP, le connecteur standard entre agents et systèmes

*Par Rodrigue Yengo, architecte et formateur, ARCHIA365*

MCP simplifie le branchement d'un outil à un agent. Il ne dit pas si ce branchement est souhaitable. Cette décision reste un sujet d'architecture.

MCP signifie Model Context Protocol. C'est un protocole ouvert qui permet à un assistant de découvrir des outils et de les appeler.

## Le problème à résoudre

Sans standard, chaque assistant demande un connecteur propre à chaque système. Avec un contrat commun, un même connecteur peut servir plusieurs assistants compatibles.

```mermaid
flowchart LR
  A[Claude Code] --> P[Contrat MCP]
  B[Autre assistant] --> P
  P --> C[Connecteur Gemini]
  P --> D[Connecteur documentaire]
  P --> E[Connecteur métier]
  C --> F[API Google]
  D --> G[Documents internes]
  E --> H[Application interne]
```

## Ce qui se passe lors d'un appel

```mermaid
sequenceDiagram
  actor U as Utilisateur
  participant A as Claude Code
  participant M as Connecteur MCP
  participant G as API Gemini
  U->>A: Question sur une vidéo
  A->>M: Demande la liste des outils
  M-->>A: Noms et paramètres
  A->>U: Demande l'autorisation
  U-->>A: Accepte
  A->>M: Appelle l'outil vidéo
  M->>G: Envoie la question et l'adresse
  G-->>M: Réponse
  M-->>A: Résultat
  A-->>U: Synthèse à vérifier
```

La frontière importante se trouve entre le connecteur et l'API. C'est là que les données quittent votre poste.

## Le couplage caché

MCP réduit le couplage technique. Il en reste trois autres :

| Couplage | Exemple constaté | Réponse d'architecte |
|---|---|---|
| Modèle | Le modèle par défaut du connecteur a été arrêté par Google | Fixer le modèle dans la configuration |
| Version | Un réglage documenté est absent de la version publiée | Tester la version réellement installée |
| Contexte | Le connecteur charge 37 outils | Limiter les connecteurs actifs |

## Gérer les secrets et les données

- **Une clé par usage.** Elle se révoque sans bloquer les autres projets.
- **Un droit minimal.** Un connecteur n'a accès qu'à ce qui est nécessaire.
- **Une version fixée.** `npx -y` installe la dernière version. En entreprise, indiquez un numéro de version validé.
- **Un registre des flux.** Il précise quelles données partent, où et pour quelle raison.

Les [conditions de l'API Gemini](https://ai.google.dev/gemini-api/terms) distinguent les services payants et non payants, avec des règles propres à l'Espace économique européen, à la Suisse et au Royaume-Uni. Faites valider leur lecture par votre responsable juridique.

## Décider avant de brancher

```mermaid
flowchart LR
  B{Projet maintenu ?} -->|Oui| C{Données autorisées à sortir ?}
  C -->|Oui| D{Droits limités ?}
  D -->|Oui| E[Essai, version fixée, puis catalogue]
  B -->|Non| X[Refuser]
  C -->|Non| Y[Solution interne]
  D -->|Non| Z[Réduire les droits]
```

## Exemple de décision d'architecture

| Rubrique | Contenu |
|---|---|
| Contexte | Analyse de vidéos publiques par une équipe de formation |
| Décision | Connecteur Gemini autorisé, clé dédiée, version et modèle fixés |
| Raison | Usage utile, sans donnée interne |
| Conséquence | Contrôle régulier du modèle et du connecteur |
| Révision | Tous les trois mois, ou à l'annonce d'un arrêt de modèle |

## À retenir

Brancher un outil est facile. Savoir ce qu'il envoie, et à qui, demande plus d'attention.

Pour pratiquer, suivez le lab 4, puis complétez votre registre des flux.

## Vidéos connexes

- Reel 33, **Quatre connecteurs pour votre assistant, et leurs droits** (donner le droit minimal à chaque connecteur)
- Reel 20, **Les nouveautés Claude à retenir** (choisir une nouveauté selon le besoin)
