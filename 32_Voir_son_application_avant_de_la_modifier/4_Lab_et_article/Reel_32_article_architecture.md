# Cartographier une application avant de la modifier

*Par Rodrigue Yengo, architecte et formateur, ARCHIA365*

Une IA peut construire vite une application que personne ne sait expliquer. Le problème apparaît au premier changement. Une carte simple redonne une vision commune et permet de choisir les bons tests.

## Le problème à résoudre

ARCHIA365 modifie un taux de TVA. Les factures sont justes, mais les courriels affichent un mauvais total. Le lien existait dans le code. Il n'était visible dans aucun document.

## La carte de notre exemple

```mermaid
flowchart LR
  application --> courriels
  application --> factures
  courriels --> factures
  factures --> tarifs
```

La flèche signifie « utilise ». Pour connaître l'effet d'un changement dans les tarifs, il faut suivre les flèches dans l'autre sens. Trois fichiers sont concernés.

## Trois cartes pour trois publics

| Carte | Public | Question |
|---|---|---|
| Contexte | Direction et métier | Avec quoi l'application échange-t-elle ? |
| Composants | Architecte | Quelles sont les grandes parties ? |
| Code | Développeur | Quel fichier dépend de quel autre ? |

## Générer sans perdre le contrôle

GitDiagram produit un schéma à partir d'un dépôt GitHub et utilise un modèle de langage. Cette aide convient à un dépôt public. Pour un projet confidentiel, vérifiez d'abord où le code est envoyé. Un programme local peut suffire pour les liens entre fichiers.

## Intégrer la carte au changement

```mermaid
flowchart TB
  D[Demande] --> C[Lire la carte]
  C --> I[Lister les effets]
  I --> T[Choisir les tests]
  T --> M[Modifier]
  M --> A[Mettre la carte à jour]
```

## Ce que l'architecte doit formaliser

1. Le niveau de carte attendu.
2. Les liens invisibles : base, fichiers et services.
3. Les tests obligatoires pour chaque partie.
4. Le responsable de la mise à jour.
5. L'emplacement de la carte, près du code.

## Exemple de décision d'architecture

| Rubrique | Contenu |
|---|---|
| Contexte | Application interne construite avec une IA |
| Décision | Carte produite localement à chaque version |
| Raison | Le code reste sur le poste et la carte suit le projet |
| Conséquence | Les liens externes sont ajoutés à la main |
| Révision | À chaque nouvelle dépendance externe |

## À retenir

On ne maîtrise pas un changement dont on ne voit pas les effets.

Pour pratiquer, suivez le lab 32.

## Vidéos connexes

- Reel 12, **REA : comprendre un logiciel que vous possédez** (documenter un ancien logiciel)
- Reel 3, **Faites réfléchir Claude Code avant qu'il code** (valider la conception avant le code)

**Sources :** [dépôt GitDiagram](https://github.com/ahmedkhaleel2004/gitdiagram).
