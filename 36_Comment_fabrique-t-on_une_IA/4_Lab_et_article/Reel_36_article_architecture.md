# Comment fabrique-t-on une IA conversationnelle ? Six étapes pour mieux choisir

*Par Rodrigue Yengo, architecte et formateur, ARCHIA365*

Il n'est pas nécessaire de savoir entraîner un grand modèle pour bien l'utiliser. Comprendre sa fabrication aide pourtant à poser les bonnes questions sur les données, les limites et la vérification.

## Le problème à résoudre

Une équipe d'ARCHIALEARN pense que l'assistant recherche chaque réponse dans une base de vérités. Elle recopie donc ses réponses sans les vérifier. Cette mauvaise représentation conduit à une mauvaise utilisation.

## Les six étapes

```mermaid
flowchart TB
  A[1. Textes] --> B[2. Tokens]
  B --> C[3. Nombres]
  C --> D[4. Transformeur]
  D --> E[5. Pré-entraînement]
  E --> F[6. Post-entraînement]
  F --> G[Assistant]
```

1. On rassemble et on trie des textes.
2. On les découpe en tokens, qui peuvent être des mots ou des morceaux de mots.
3. Chaque token devient une suite de nombres.
4. Le transformeur calcule les relations entre ces tokens.
5. Le pré-entraînement ajuste le modèle pour prédire la suite.
6. Le post-entraînement lui apprend à suivre une demande et à respecter des règles.

## Ce que montre un très petit modèle

Notre programme compte les mots qui se suivent. Après « le », il propose « cours » et « participant » dans 27 % des cas chacun. Ces valeurs viennent uniquement de ses 55 mots d'apprentissage, ponctuation comprise. Changez le texte, et les probabilités changent.

## Traduire la technique en questions

| Étape | Question à poser au fournisseur |
|---|---|
| Données | De quelle période et de quelles langues viennent-elles ? |
| Tokens | Comment le prix et la longueur sont-ils comptés ? |
| Pré-entraînement | Quelle est la date limite des connaissances ? |
| Post-entraînement | Quels comportements sont limités ? |
| Utilisation | Mes données servent-elles à l'amélioration ? |

## Ajouter une source fiable

```mermaid
flowchart TB
  Q[Question] --> R[Recherche dans vos documents]
  R --> M[Modèle]
  Q --> M
  M --> S[Réponse avec sources]
  S --> V[Vérification]
```

Un modèle seul prédit une suite de texte. Relié à des documents, il peut s'appuyer sur une source. Cette architecture améliore la vérification, mais ne garantit pas une réponse juste.

## Ce que l'architecte doit formaliser

1. Les usages qui demandent une source.
2. Les cas de test propres au métier.
3. Les réponses qui exigent une validation.
4. Les données exclues.
5. La date de la prochaine évaluation.

## Exemple de décision d'architecture

| Rubrique | Contenu |
|---|---|
| Contexte | Assistant pour les questions des participants |
| Décision | Modèle existant relié à des documents validés |
| Raison | Entraîner un modèle n'est pas nécessaire |
| Conséquence | Les documents doivent rester à jour |
| Révision | À chaque changement de modèle |

## À retenir

Un modèle calcule ce qui est probable. Votre architecture doit vérifier ce qui est vrai.

Pour pratiquer, suivez le lab 36.

## Vidéos connexes

- Reel 7, **Un modèle 27B dans moins de 6 Go** (comprendre la compression d'un modèle)
- Reel 21, **Ces mots magiques changent-ils la réponse ?** (tester une formule au lieu d'y croire)

**Sources :** [LLM Course de Hugging Face](https://huggingface.co/learn/llm-course).
