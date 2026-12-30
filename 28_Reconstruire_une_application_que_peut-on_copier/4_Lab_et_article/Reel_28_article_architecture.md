# Reconstruire une application : fonction, expression et marque

*Par Rodrigue Yengo, architecte et formateur, ARCHIA365*

L'IA réduit fortement l'effort nécessaire pour recréer un logiciel. La décision ne dépend donc plus seulement de la faisabilité. Elle dépend du droit, du coût de maintenance et de la valeur réelle du besoin.

## Le problème à résoudre

ARCHIA365 paie un outil de rendez-vous dont elle utilise deux fonctions. Un prototype est possible en une journée. Avant de commencer, l'équipe doit savoir ce qu'elle peut reproduire et ce qu'elle devra entretenir.

## Séparer trois niveaux

```mermaid
flowchart TB
  L[Logiciel observé] --> F[Fonction]
  L --> E[Expression]
  L --> M[Marque]
  F --> F1[Refaire avec notre code]
  E --> E1[Ne pas reprendre le code, les textes et les images]
  M --> M1[Ne pas reprendre le nom et le logo]
```

Dans l'affaire SAS Institute, la Cour de justice de l'Union européenne a jugé le 2 mai 2012 que la fonctionnalité d'un programme et le langage de programmation ne sont pas protégés par le droit d'auteur. Le code reste protégé. D'autres droits peuvent s'ajouter : contrat, brevet, marque ou dessin.

## Organiser une reconstruction propre

```mermaid
flowchart TB
  O[Équipe qui observe] --> S[Description du besoin]
  S --> C[Contrôle juridique]
  C --> B[Équipe qui construit]
  B --> V[Contrôle des éléments copiés]
```

Cette séparation aide à prouver que l'équipe de développement n'a pas travaillé à partir du code original. Craft Anything propose un mode proche, appelé « clean room », comme choix par défaut.

## Comparer le coût complet

| Poste | Abonnement | Reconstruction |
|---|---|---|
| Départ | Faible | Conception et développement |
| Chaque année | Licence | Hébergement, corrections, sécurité |
| Assistance | Fournisseur | Votre équipe |
| Liberté | Limitée | Élevée |

## Ce que l'architecte doit formaliser

1. Le besoin, sans référence à un écran existant.
2. Les éléments interdits.
3. L'origine de chaque image, texte et bibliothèque.
4. L'avis juridique avant une vente.
5. Le coût sur deux ou trois ans.

## Exemple de décision d'architecture

| Rubrique | Contenu |
|---|---|
| Contexte | Deux fonctions de réservation |
| Décision | Version interne écrite à partir du besoin |
| Raison | Usage limité et maintenance acceptée |
| Conséquence | L'équipe assure les mises à jour |
| Révision | Avant tout usage commercial |

## À retenir

Reproduire une fonction peut être légitime. Reprendre un produit ne l'est pas.

Pour pratiquer, suivez le lab 28.

## Vidéos connexes

- Reel 12, **REA : comprendre un logiciel que vous possédez** (documenter un ancien logiciel)
- Reel 14, **Skills « presque illégaux » : les bons réflexes** (évaluer le risque avant l'outil)

**Sources :** [communiqué de la Cour de justice, affaire C-406/10](https://lexing.law/wp-content/uploads/22698473.pdf), [dépôt Craft Anything](https://github.com/storytold/craft-anything) et [dépôt Replica](https://github.com/Jakeschincariol/replica-skill). Cet article ne constitue pas un avis juridique.
