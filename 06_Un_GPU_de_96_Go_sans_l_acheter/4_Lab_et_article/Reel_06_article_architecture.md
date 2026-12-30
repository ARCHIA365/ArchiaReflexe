# Calcul élastique : quand louer un GPU plutôt que l'acheter

*Par Rodrigue Yengo, architecte et formateur, ARCHIA365*

La bonne question n'est pas « quelle carte choisir ? ». C'est « combien d'heures utiles, avec quelles données ? ».

## Le problème à résoudre

ARCHIFRIDAYS veut tester un grand modèle quelques heures par mois. L'achat immobilise un budget et une machine. La location transforme cette dépense en coût d'usage, mais elle ajoute une dépendance et un risque d'oubli.

## Décider en quatre questions

```mermaid
flowchart TB
  subgraph S1[Question 1]
    direction LR
    A[Données autorisées dans le cloud ?] -->|Non| L[Machine interne]
  end
  subgraph S2[Question 2]
    direction LR
    B[Usage régulier ?] -->|Non| C[Location à l'heure]
  end
  subgraph S3[Question 3]
    direction LR
    D[Achat amorti à temps ?] -->|Oui| M[Machine interne]
  end
  subgraph S4[Question 4]
    direction LR
    N[Location à l'heure] ---|Non| E[Disponibilité garantie nécessaire ?] -->|Oui| F[Offre cloud réservée]
  end
  S1 -->|Oui| S2 -->|Oui| S3 -->|Non| S4
```

La sensibilité des données passe avant le prix. Un calcul moins cher n'autorise pas un transfert interdit.

## Calculer le seuil

Le seuil est le nombre d'heures à partir duquel l'achat coûte moins que la location :

```
seuil en heures = prix d'achat / (prix de location par heure - coût horaire de la machine achetée)
```

Le coût horaire de la machine achetée comprend l'électricité et la maintenance. Ajoutez aussi le temps passé à l'administrer.

| Situation | Orientation |
|---|---|
| Essai de quelques heures | Location |
| Formation ponctuelle | Location, avec réservation si la date est fixe |
| Production continue | Comparer achat et offre cloud réservée |
| Données non exportables | Machine interne |

## Comprendre les limites d'un carnet en ligne

Un carnet comme Google Colab convient à l'essai. Sa documentation précise trois points à prendre en compte :

- Les ressources ne sont pas garanties et varient dans le temps.
- La durée d'une session est limitée.
- La machine est supprimée après une période d'inactivité.

Pour un service attendu par des utilisateurs, choisissez une offre avec un engagement de disponibilité.

## Placer les contrôles

```mermaid
sequenceDiagram
  actor U as Demandeur
  participant A as Agent
  participant C as Carnet distant
  participant B as Suivi du budget
  U->>B: Fixe un montant maximal
  U->>A: Demande un calcul
  A->>C: Exécute la cellule
  C-->>A: Résultat et durée
  A-->>U: Présente le résultat
  U->>C: Supprime la session
  U->>B: Relève la dépense
```

L'arrêt fait partie du calcul. Sans responsable désigné, une session oubliée devient une dépense.

## Ce que l'architecte doit formaliser

1. Les catégories de données autorisées sur une machine louée.
2. Le budget par projet et l'alerte associée.
3. La personne chargée de l'arrêt.
4. L'endroit où les résultats sont conservés.
5. Le seuil qui déclenche une nouvelle comparaison avec l'achat.

## Exemple de décision d'architecture

| Rubrique | Contenu |
|---|---|
| Contexte | Essais mensuels sur des données fictives |
| Décision | Location à l'heure, budget plafonné, arrêt par le demandeur |
| Raison | Usage faible et besoin variable |
| Conséquence | Carte non garantie, résultats à exporter |
| Révision | Si l'usage dépasse le seuil calculé pendant trois mois |

## À retenir

La machine la moins chère est souvent celle que l'on pense à éteindre. Mesurez les heures utiles avant de comparer les cartes.

Pour pratiquer, suivez le lab 6 et calculez votre propre seuil.

## Vidéos connexes

- Reel 39, **Générer une vidéo sur votre propre PC** (lire la licence avant la fiche technique)
- Reel 8, **Magnitude : le SSD au secours de la mémoire** (faire fonctionner un modèle plus grand que la mémoire)
