# La passerelle de modèles : un point d'entrée, plusieurs fournisseurs

*Par Rodrigue Yengo, architecte et formateur, ARCHIA365*

Une passerelle réduit la dépendance à un fournisseur. Elle crée aussi un point central, qui voit passer toutes les demandes et détient toutes les clés.

## Le problème à résoudre

ARCHIALEARN utilise un outil de développement relié à un seul fournisseur. Une panne, une hausse de prix ou un retrait de modèle bloque toute l'équipe. L'objectif est de changer de fournisseur sans changer d'outil.

## L'architecture cible

```mermaid
flowchart LR
  A[Outil de développement] --> G[Passerelle]
  G -->|1. Principal| P[Fournisseur A]
  G -->|2. Secours| S[Fournisseur B]
  G -->|3. Local| L[Modèle interne]
  G --> J[(Journal)]
  K[Coffre de clés] --> G
```

L'outil connaît une seule adresse. La passerelle traduit la demande, choisit le fournisseur et applique les règles communes.

## Ce que montre un essai de panne

Nous avons simulé un fournisseur qui renvoie une erreur. Le secours a répondu après 32 secondes. Avant de changer, la passerelle avait essayé cinq fois le premier fournisseur.

```mermaid
sequenceDiagram
  participant O as Outil
  participant G as Passerelle
  participant A as Fournisseur A
  participant B as Fournisseur B
  O->>G: Demande
  loop 5 essais dans notre test
    G->>A: Demande
    A-->>G: Erreur 503
  end
  G->>B: Même demande
  B-->>G: Réponse
  G-->>O: Réponse
```

Deux conséquences apparaissent. L'utilisateur attend, et les deux fournisseurs ont reçu le contenu. Le second point est rarement écrit dans les documents d'architecture.

## Choisir la forme de la passerelle

| Critère | Sur chaque poste | Service central |
|---|---|---|
| Mise en place | Rapide | Projet d'infrastructure |
| Clés | Dispersées | Dans un coffre |
| Suivi des coûts | Individuel | Par équipe ou projet |
| Effet d'une panne | Une personne | Toute l'équipe |
| Usage conseillé | Essai | Entreprise |

Un outil comme Free Claude Code convient à l'apprentissage et à l'essai. Pour une entreprise, évaluez aussi les passerelles gérées, l'authentification, la disponibilité et le support. Vérifiez la licence : AGPL 3.0 pour ce projet.

## Changer de modèle n'est pas neutre

Deux modèles comprennent différemment une même consigne. Un secours peut répondre et faire échouer le travail. Prévoyez un petit jeu de tests, exécuté avec chaque fournisseur : appel d'outil, respect d'un format, modification d'un fichier.

## Ce que l'architecte doit formaliser

1. Les catégories de données autorisées pour chaque fournisseur.
2. L'ordre de secours et la durée maximale d'attente.
3. Le jeu de tests commun et le niveau de qualité minimal.
4. L'emplacement des clés et leur renouvellement.
5. La date du prochain exercice de panne.

## Exemple de décision d'architecture

| Rubrique | Contenu |
|---|---|
| Contexte | Une équipe dépendante d'un seul fournisseur |
| Décision | Passerelle avec un secours validé, données confidentielles exclues du secours |
| Raison | Continuité de service et liberté de choix |
| Conséquence | Un composant de plus à protéger et à superviser |
| Révision | Après chaque exercice de panne trimestriel |

## À retenir

Un plan de secours que l'on n'a jamais testé reste une hypothèse. Un fournisseur de secours est un fournisseur à part entière.

Pour pratiquer, suivez le lab 10 et mesurez votre durée de reprise.

## Vidéos connexes

- Reel 9, **DeepSeek Harness : tout est plugin** (comprendre l'architecture d'un assistant)
- Reel 30, **Confier sa comptabilité à une IA ?** (contrôler les montants et prévoir la sortie)
