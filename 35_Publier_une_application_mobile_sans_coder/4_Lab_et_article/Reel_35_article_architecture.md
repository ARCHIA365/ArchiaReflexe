# Application créée avec l'IA : construire une porte de publication

*Par Rodrigue Yengo, architecte et formateur, ARCHIA365*

Une application qui fonctionne sur un téléphone n'est pas forcément prête pour le public. Entre les deux, il faut une étape de contrôle, courte et répétable.

## Le problème à résoudre

ARCHIALEARN a créé Archi Quiz avec un assistant. Le quiz fonctionne. Le code contient pourtant une clé, la caméra est demandée sans explication et l'utilisateur ne peut pas supprimer son compte.

## Ajouter une porte de contrôle

```mermaid
flowchart TB
  C[Code] --> S[Contrôle des secrets]
  S --> D[Contrôle des données]
  D --> T[Test par une personne]
  T --> G{Prêt ?}
  G -->|Non| C
  G -->|Oui| M[Envoi aux magasins]
  M --> O[Surveillance]
```

La porte s'applique à chaque version, y compris pour une petite correction. Une partie peut être automatisée. Le test d'usage et la décision restent humains.

## Où placer un secret ?

```mermaid
flowchart LR
  A[Application mobile] -->|Demande authentifiée| B[Votre serveur]
  B -->|Clé protégée| X[Service d'IA]
```

Une clé incluse dans l'application peut être retrouvée par une personne qui l'analyse. Elle doit rester sur un serveur, avec une limite d'utilisation et un suivi des coûts.

## Les contrôles prioritaires

| Sujet | Question | Preuve |
|---|---|---|
| Secrets | Une clé est-elle dans le code ? | Résultat du contrôle |
| Autorisations | La caméra est-elle nécessaire ? | Explication claire |
| Compte | Peut-on le supprimer ? | Test complet |
| Confidentialité | Le lien est-il accessible ? | Page publiée |

Apple demande qu'une application qui permet de créer un compte permette aussi d'en demander la suppression dans l'application.

## Ce que l'architecte doit formaliser

1. Les données collectées et leur durée.
2. Les autorisations acceptées.
3. L'emplacement des secrets.
4. Les critères de publication.
5. Le responsable d'une correction urgente.

## Exemple de décision d'architecture

| Rubrique | Contenu |
|---|---|
| Contexte | Première version d'Archi Quiz |
| Décision | Publication bloquée jusqu'à la correction des cinq points |
| Raison | Le risque concerne les données et les coûts |
| Conséquence | La date de sortie est repoussée |
| Révision | À chaque version et à chaque nouvelle règle des magasins |

## À retenir

Coder plus vite est utile si l'on contrôle aussi plus régulièrement.

Pour pratiquer, suivez le lab 35.

## Vidéos connexes

- Reel 15, **Votre générateur vidéo sur mesure** (fixer un budget avant de générer)
- Reel 3, **Faites réfléchir Claude Code avant qu'il code** (valider la conception avant le code)

**Sources :** [règles d'examen d'Apple](https://developer.apple.com/app-store/review/guidelines/) et [documentation d'Expo](https://docs.expo.dev/distribution/app-stores/).
