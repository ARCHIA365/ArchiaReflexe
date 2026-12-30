# Hiérarchie mémoire : carte graphique, mémoire vive, disque

*Par Rodrigue Yengo, architecte et formateur, ARCHIA365*

Une mémoire rapide est rare et coûteuse. Une mémoire lente est abondante. Toute l'architecture consiste à placer chaque donnée au bon endroit, au bon moment.

## Le problème à résoudre

ARCHIALEARN veut utiliser un grand modèle sur des postes existants. Le modèle dépasse la mémoire disponible. Acheter une nouvelle carte est une solution. Répartir le modèle en est une autre, avec un effet sur le temps de réponse.

## Trois étages, trois usages

```mermaid
flowchart TB
  subgraph S1[1. Carte graphique : la plus rapide, la plus petite]
    direction LR
    A[Couches communes] --- B[Experts les plus utilisés]
  end
  subgraph S2[2. Mémoire vive : intermédiaire]
    direction LR
    C[Experts utilisés souvent]
  end
  subgraph S3[3. Disque NVMe : la plus lente, la plus grande]
    direction LR
    D[Tous les autres experts]
  end
  S3 -->|Préchargement| S2 -->|Préchargement| S1
```

Magnitude applique ce principe. Il tente de prévoir les prochains experts utiles et de les remonter avant le calcul.

## Pourquoi cela ne marche pas avec tous les modèles

Certains modèles sont composés de nombreux experts. Selon le projet Magnitude, environ 5 % travaillent à chaque fragment de texte dans la plupart des grands modèles ouverts récents. Les autres peuvent attendre plus loin.

| Type de modèle | Part utilisée à chaque fragment | Lecture depuis le disque |
|---|---|---|
| Composé de nombreux experts | Une petite partie | Envisageable |
| Classique, dit dense | L'ensemble | Inadaptée |

## Trouver le ralentissement

```mermaid
flowchart LR
  A[Réponse lente] --> B{Première demande ?}
  B -->|Oui| C[Chargement du modèle]
  B -->|Non| D{Lecture du disque ?}
  D -->|Oui| E[Mémoire insuffisante]
  D -->|Non| F[Calcul trop lourd]
```

Chaque cause appelle une réponse différente :

- **Chargement :** charger le modèle avant l'arrivée des utilisateurs.
- **Lecture du disque :** ajouter de la mémoire ou choisir un modèle plus compact.
- **Calcul :** choisir un modèle plus petit ou une carte plus puissante.

## Et l'usure du disque ?

Le projet précise que les poids du modèle sont seulement lus. L'usure d'un disque SSD provient surtout des écritures. Le téléchargement et le remplacement fréquent de grands modèles écrivent en revanche beaucoup de données. Il faut aussi compter l'espace occupé.

## Ce que l'architecte doit formaliser

1. Le temps de réponse maximal accepté par les utilisateurs.
2. Le débit réel du disque et la quantité de mémoire réservée.
3. Le type de modèle autorisé et sa licence.
4. Le nombre de personnes servies en même temps.
5. Le seuil à partir duquel une nouvelle machine devient préférable.

## Exemple de décision d'architecture

| Rubrique | Contenu |
|---|---|
| Contexte | Résumés de cours, sans urgence, sur des postes existants |
| Décision | Modèle à experts réparti entre mémoire et disque, pour les tâches différées |
| Raison | Documents conservés sur place et matériel réutilisé |
| Conséquence | Temps de réponse plus long, usage interactif limité |
| Révision | Si le délai dépasse le seuil fixé pendant deux semaines |

## À retenir

Pouvoir lancer un modèle ne veut pas dire pouvoir travailler avec. Mesurez le délai ressenti par l'utilisateur, pas seulement la réussite du chargement.

Pour pratiquer, suivez le lab 8 et mesurez votre propre disque.

## Vidéos connexes

- Reel 7, **Un modèle 27B dans moins de 6 Go** (comprendre la compression d'un modèle)
- Reel 1, **Quelle IA votre PC peut-il faire tourner ?** (mesurer votre machine avant de télécharger un modèle)

**Source :** [documentation officielle de Magnitude](https://docs.magnitude.dev).
