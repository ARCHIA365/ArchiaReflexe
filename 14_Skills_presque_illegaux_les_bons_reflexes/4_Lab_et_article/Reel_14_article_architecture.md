# Usages sensibles de l'IA : évaluer le risque avant l'outil

*Par Rodrigue Yengo, architecte et formateur, ARCHIA365*

Certains outils sont présentés comme « presque illégaux ». La formule attire l'attention, mais elle pose mal la question. Le même outil peut protéger une entreprise ou nuire à une personne. C'est l'usage qu'il faut évaluer.

## Le problème à résoudre

ARCHIALEARN reçoit une demande simple : installer un skill capable de retrouver le lieu d'une photo. L'équipe communication veut vérifier ses images avant publication. Techniquement, l'installation prend quelques minutes. Mais qui pourra l'utiliser, avec quelles photos et pour quoi faire ?

## Décider avant d'installer

```mermaid
flowchart TB
  subgraph S1[1. Comprendre la demande]
    direction LR
    A[But écrit] --> B[Donnée utilisée] --> C[Personnes concernées]
  end
  subgraph S2[2. Évaluer le risque]
    direction LR
    D[Droits] --> E[Destination] --> F[Tort possible]
  end
  subgraph S3[3. Décider]
    direction LR
    G[Autoriser] ~~~ H[Encadrer] ~~~ I[Refuser]
  end
  S1 --> S2 --> S3
```

L'outil n'apparaît pas dans la première étape, et c'est volontaire. Une demande dont le but n'est pas clair ne devient pas acceptable parce que l'outil est performant.

## Un même outil, trois décisions

| Demande | Décision | Raison |
|---|---|---|
| Vérifier nos photos avant publication | Encadrer | But légitime, envoi extérieur à maîtriser |
| Dater une photo publique d'archives | Autoriser | Droits vérifiés, aucune personne visible |
| Trouver où habite une personne | Refuser | Pas d'accord, danger possible |

L'auteur de GeoSleuth fixe lui-même cette limite. Il demande d'utiliser l'outil sur ses propres photos ou avec une autorisation, jamais pour retrouver une personne qui n'a pas donné son accord.

## Suivre le trajet de la donnée

```mermaid
flowchart LR
  P[Photo] --> M{Métadonnées ?}
  M -->|Lues sur le poste| N[Copie nettoyée]
  N --> V{Décor révélateur ?}
  V -->|Oui| R[Recadrer ou remplacer]
  V -->|Non| X[Publication]
  P -.->|Recherche inversée| E[Services extérieurs]
```

Deux constats se dégagent. Une photo peut contenir le lieu, l'heure et le modèle de l'appareil : la CNIL le rappelle. Et le nettoyage du fichier ne modifie pas ce que l'image montre.

Le trait en pointillés est le plus important. La première étape de GeoSleuth prévoit une recherche inversée sur Baidu et Yandex. Pour une photo interne, ce simple envoi peut constituer l'incident que l'on voulait éviter.

## Le cas des skills qui reproduisent une application

Un autre projet, `replica-skill`, aide à reconstruire les fonctions d'une application existante. Son auteur distingue ce que fait une application de ce qu'elle possède : ni son code, ni son logo, ni ses textes, ni son contenu.

Cette distinction est utile, mais elle ne remplace pas une analyse. Vérifiez le droit d'auteur, la marque et les conditions d'utilisation du service étudié. En cas d'enjeu commercial, demandez un avis juridique.

## Relier la décision à des mesures concrètes

Les CIS Controls offrent un cadre pratique pour organiser les mesures :

| Domaine du CIS | Application aux skills |
|---|---|
| 2. Inventaire des logiciels | Liste des skills autorisés |
| 3. Protection des données | Classement des images et des fichiers |
| 6. Gestion des accès | Usage réservé aux personnes désignées |
| 8. Journaux | Trace du but et de l'utilisateur |
| 14. Sensibilisation | Exemples d'usages acceptés et refusés |

## Ce que l'architecte doit formaliser

1. Le but autorisé, en une phrase.
2. Les données interdites, avec des exemples.
3. Les services extérieurs contactés par l'outil.
4. La personne qui autorise et celle qui peut suspendre.
5. La date de la prochaine revue.

## Exemple de décision d'architecture

| Rubrique | Contenu |
|---|---|
| Contexte | Contrôle des photos avant publication |
| Décision | Lecture et nettoyage sur le poste, sans service extérieur |
| Raison | Le besoin est couvert avec moins de données exposées |
| Conséquence | Le contrôle du décor reste humain |
| Révision | À chaque nouvelle demande ou nouvelle version |

La solution retenue n'utilise pas GeoSleuth. C'est un résultat normal : une bonne évaluation conduit souvent à un outil plus simple.

## À retenir

Ce qui est techniquement possible n'est pas toujours acceptable. Commencez par le but, suivez la donnée, puis choisissez l'outil.

Pour pratiquer, suivez le lab 14 et complétez la grille de risque.

## Vidéos connexes

- Reel 31, **Transformer un site en API : possible, mais autorisé ?** (lire les conditions avant d'écrire le code)
- Reel 11, **Installer un skill Claude en toute confiance** (lire un skill avant de l'installer)

**Sources :** [dépôt GeoSleuth](https://github.com/Oldcircle/geo-sleuth), [dépôt replica-skill](https://github.com/Jakeschincariol/replica-skill), [CNIL, applications de retouche photo](https://cnil.fr/fr/applications-de-retouche-photo-les-conseils-de-la-cnil), [CNIL, recoupement d'informations](https://www.cnil.fr/fr/recoupement-dinformations-en-ligne-ce-que-vous-publiez-peut-devoiler-votre-vie-privee) et [CIS Controls v8.1](https://www.cisecurity.org/controls/v8-1). Cet article ne constitue pas un avis juridique.
