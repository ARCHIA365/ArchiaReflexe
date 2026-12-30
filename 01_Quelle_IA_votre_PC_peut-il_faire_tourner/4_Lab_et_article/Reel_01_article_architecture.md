# Local, cloud ou hybride : où exécuter vos modèles d’IA ?

*Par Rodrigue Yengo, architecte et formateur, ARCHIA365*

Le bon emplacement d’un modèle dépend d’abord de la sensibilité des données, puis de la qualité attendue et de la charge. La taille du modèle vient après.

## Le problème à résoudre

ARCHIALEARN souhaite un assistant qui résume des supports de cours et répond aux apprenants. Certains documents contiennent des données personnelles. D’autres sont publics. Un seul mode d’exécution pour tous les cas serait soit trop risqué, soit trop limité.

## La décision en trois questions

```mermaid
flowchart TD
  A[Nouveau cas d'usage] --> B{Données sensibles ?}
  B -->|Oui| C{Un modèle local atteint-il la qualité requise ?}
  B -->|Non| D{Charge forte ou irrégulière ?}
  C -->|Oui| E[Exécution locale]
  C -->|Non| F[Cloud maîtrisé : contrat, région, chiffrement]
  D -->|Oui| G[Service cloud]
  D -->|Non| H[Local ou cloud selon le coût total]
```

Ce schéma donne une première orientation. La validation du responsable de la sécurité et du délégué à la protection des données reste nécessaire pour les cas sensibles.

## Trois options, trois compromis

| Critère          | Local                                                 | Cloud                         | Hybride                      |
|------------------|-------------------------------------------------------|-------------------------------|------------------------------|
| Données          | Restent sur le poste si l’outil fonctionne hors ligne | Transmises à un fournisseur   | Routage selon la sensibilité |
| Qualité          | Limitée par la mémoire                                | Accès aux plus grands modèles | Adaptée au cas               |
| Coût             | Matériel, énergie, maintenance                        | Paiement à l’usage            | Deux modèles à suivre        |
| Montée en charge | Faible sur un poste                                   | Élevée                        | Bonne avec une passerelle    |
| Exploitation     | À votre charge                                        | Partagée                      | La plus exigeante            |

## L’architecture cible : une passerelle au centre

L’application ne doit pas connaître le fournisseur du modèle. Elle appelle une passerelle, qui applique les règles et choisit la destination.

```mermaid
flowchart TD
  U[Formateur ou apprenant] --> A[Assistant ARCHIALEARN] --> P[Passerelle de modèles]
  C[(Catalogue de modèles approuvés)] --> P
  R[Règles : sensibilité, budget, qualité] --> P
  P --> L[Modèle local]
  P --> K[Modèle cloud]
  P --> J[(Journal d'usage)]
```

Cette séparation apporte trois bénéfices :

- **Réversibilité.** Changer de fournisseur ne modifie pas l’application.

- **Gouvernance.** Seuls les modèles du catalogue sont appelés.

- **Traçabilité.** Chaque appel est journalisé, sans enregistrer le contenu sensible.

La passerelle devient aussi un point critique. Prévoyez sa redondance, sa supervision et une gestion stricte des secrets.

## Le parcours d’une demande

```mermaid
sequenceDiagram
  actor F as Formateur
  participant A as Assistant
  participant G as Passerelle
  participant L as Modèle local
  participant C as Modèle cloud
  F->>A: Demande de résumé
  A->>G: Texte et niveau de sensibilité
  alt Données sensibles
    G->>L: Traitement local
    L-->>G: Résumé
  else Données publiques
    G->>C: Traitement cloud
    C-->>G: Résumé
  end
  G-->>A: Réponse et modèle utilisé
  A-->>F: Résumé à relire
```

Si le modèle local est indisponible, une demande sensible doit échouer proprement. Elle ne doit jamais basculer en silence vers le cloud.

## Dimensionner sans se tromper

La quantification réduit la précision des poids d’un modèle pour économiser la mémoire. Elle rend possible l’usage local, avec une perte de qualité variable.

Notre test avec llmfit simulait un poste de 32 Go de RAM et une carte graphique de 12 Go. Qwen3 8B demandait environ 9,0 Go, Gemma 4 12B environ 11,1 Go. Les deux tiennent, mais seul le premier garde une marge confortable.

Le contexte consomme lui aussi de la mémoire. Dimensionnez avec la longueur réelle de vos documents, pas avec une question courte.

## Ce que l’architecte doit formaliser

1.  Classer les données par niveau de sensibilité.

2.  Établir un catalogue court de modèles approuvés, avec leur licence et leur version.

3.  Fixer des critères d’acceptation : qualité, délai de réponse, coût.

4.  Décrire le comportement en cas de panne.

5.  Consigner la décision et sa date de révision.

## Exemple de décision d’architecture

| Rubrique    | Contenu                                                                   |
|-------------|---------------------------------------------------------------------------|
| Contexte    | Supports de cours publics et dossiers d’apprenants dans le même assistant |
| Décision    | Mode hybride avec passerelle et catalogue de modèles                      |
| Raison      | Garder les dossiers en local et réserver le cloud aux contenus publics    |
| Conséquence | Une passerelle supplémentaire à exploiter et à sécuriser                  |
| Révision    | Tous les six mois, ou à chaque changement de modèle                       |

## À retenir

Un outil comme llmfit répond à la question « est-ce que cela tient ? ». L’architecture répond à une autre question : « est-ce le bon endroit pour ces données et cet usage ? »

Pour pratiquer, suivez le lab 1 et comparez trois modèles sur votre propre machine.

## Vidéos connexes

- Reel 29, **Une IA privée sur votre téléphone et votre PC** (vérifier que rien ne sort de l'appareil)
- Reel 7, **Un modèle 27B dans moins de 6 Go** (comprendre la compression d'un modèle)
