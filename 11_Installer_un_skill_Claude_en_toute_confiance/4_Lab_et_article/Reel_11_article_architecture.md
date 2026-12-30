# Gouverner les extensions d'agents

*Par Rodrigue Yengo, architecte et formateur, ARCHIA365*

Un skill ressemble à un document. Pour un agent, c'est une procédure à suivre. Il doit donc entrer dans l'entreprise par le même chemin qu'un logiciel.

## Le problème à résoudre

ARCHIALEARN laisse chaque collaborateur ajouter ses skills. En quelques semaines, personne ne sait lesquels sont utilisés, dans quelle version, ni avec quels droits. Un changement chez l'auteur peut modifier le comportement de l'assistant.

## La chaîne de confiance

```mermaid
flowchart TB
  subgraph S1[1. Recevoir]
    direction LR
    A[Demande] --> B[Origine vérifiée] --> C[Copie de contrôle]
  end
  subgraph S2[2. Contrôler]
    direction LR
    D[Recherche automatique] --> E[Lecture humaine] --> F[Essai isolé]
  end
  subgraph S3[3. Diffuser]
    direction LR
    G[Version figée] --> H[Catalogue interne] --> I[Revue à chaque mise à jour]
  end
  S1 --> S2 --> S3
```

La recherche automatique prépare la lecture. Elle ne la remplace pas.

## Où se trouvent les vraies consignes ?

Notre contrôle de trois skills connus montre trois situations :

| Situation | Exemple observé | Conséquence |
|---|---|---|
| Tout est dans le fichier | Humanizer | Une lecture suffit |
| Un skill en appelle un autre | Grill Me | Lire toute la chaîne |
| Les consignes viennent d'un programme | Agent Browser | Contrôler aussi le programme et sa version |

Ces choix ne sont pas des défauts. Le troisième est expliqué par ses auteurs : les consignes correspondent ainsi à la version installée. L'architecte doit simplement élargir le contrôle.

## Limiter ce qu'un skill peut faire

```mermaid
flowchart LR
  S[Skill] --> A[Agent]
  A --> P{Règles de l'entreprise}
  P -->|Lecture autorisée| L[Dossier de travail]
  P -->|Validation| C[Commande ou envoi]
  P -->|Interdit| X[Secrets et réseau interne]
```

Le skill propose. Les règles de l'entreprise décident. Les droits doivent être appliqués en dehors du skill, car une consigne écrite ne constitue pas une barrière technique.

## Adapter le contrôle au risque

| Niveau | Contenu du skill | Contrôle |
|---|---|---|
| Faible | Texte seul, sans outil | Lecture par une personne |
| Moyen | Commandes ou programme à installer | Deux relecteurs et essai isolé |
| Élevé | Accès aux données ou envoi vers l'extérieur | Analyse de sécurité et validation du responsable |

## Ce que l'architecte doit formaliser

1. Le propriétaire du catalogue interne.
2. Les origines acceptées et les licences autorisées.
3. Les droits maximaux pour chaque niveau de risque.
4. La règle de mise à jour : aucune nouvelle version sans relecture.
5. La procédure de retrait en cas d'incident.

## Exemple de décision d'architecture

| Rubrique | Contenu |
|---|---|
| Contexte | Skills ajoutés librement par les collaborateurs |
| Décision | Catalogue interne, versions figées, deux relecteurs dès le niveau moyen |
| Raison | Comportement prévisible et origine connue |
| Conséquence | Délai de validation et catalogue à maintenir |
| Révision | Tous les six mois ou après un incident |

## À retenir

Un skill populaire n'est pas un skill vérifié. Lire, limiter, figer : trois gestes simples réduisent le risque.

Pour pratiquer, suivez le lab 11 et trouvez la consigne cachée.

## Vidéos connexes

- Reel 27, **Transformer un livre ou une vidéo en skill** (garder la méthode sans recopier le texte)
- Reel 14, **Skills « presque illégaux » : les bons réflexes** (évaluer le risque avant l'outil)
