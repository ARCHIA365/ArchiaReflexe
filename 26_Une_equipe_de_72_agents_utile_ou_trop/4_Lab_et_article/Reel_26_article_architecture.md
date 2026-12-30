# Combien d'agents faut-il ? Commencer par la tâche

*Par Rodrigue Yengo, architecte et formateur, ARCHIA365*

Les bibliothèques d'agents proposent aujourd'hui des dizaines de rôles. Le catalogue impressionne. Il ne répond pourtant pas à la question principale : quelle organisation produit le meilleur résultat pour cette tâche ?

## Le problème à résoudre

ARCHIALEARN confie une correction simple à quatre agents. Chacun relit le projet, rédige un rapport et attend le précédent. Le résultat est correct, mais il a demandé plus de temps et de jetons qu'avec un seul agent.

## Le coût caché de la coordination

Avec n agents, il existe n x (n - 1) / 2 liaisons possibles. Trois agents forment 3 liaisons, dix en forment 45 et soixante-douze en forment 2 556. Toutes ne servent pas, mais chaque agent supplémentaire reçoit un contexte et produit un compte rendu.

## Trois organisations possibles

```mermaid
flowchart TB
  subgraph A[Un agent]
    A1[Tâche] --> A2[Agent] --> A3[Contrôle humain]
  end
  subgraph B[Un coordinateur]
    B1[Tâche] --> B2[Coordinateur]
    B2 --> B3[Développement]
    B2 --> B4[Sécurité]
    B3 --> B5[Contrôle humain]
    B4 --> B5
  end
  A ~~~ B
```

| Organisation | Convient à | Limite |
|---|---|---|
| Un agent | Tâche courte, une compétence | Un seul point de vue |
| Un agent et un relecteur | Résultat sensible | Double lecture |
| Un coordinateur et des spécialistes | Parties indépendantes | Coordination et coût |

## Une règle de décision

```mermaid
flowchart LR
  D[Tâche] --> Q1{Compétence différente ?}
  Q1 -->|Non| U[Un agent]
  Q1 -->|Oui| Q2{Travail indépendant ?}
  Q2 -->|Non| R[Agent puis relecteur]
  Q2 -->|Oui| C[Coordinateur et spécialistes]
```

## Ce que l'architecte doit formaliser

1. Le résultat attendu et son test.
2. Le rôle de chaque agent, en une phrase.
3. Le format des échanges entre agents.
4. Un budget maximal par tâche.
5. La personne qui valide.

## Exemple de décision d'architecture

| Rubrique | Contenu |
|---|---|
| Contexte | Corrections et petites évolutions |
| Décision | Un agent, puis un relecteur pour la sécurité |
| Raison | Le gain d'un troisième agent n'est pas démontré |
| Conséquence | Certaines tâches longues restent séquentielles |
| Révision | Après dix tâches mesurées |

## À retenir

Le nombre d'agents est un résultat de l'analyse, jamais son point de départ.

Pour pratiquer, suivez le lab 26.

## Vidéos connexes

- Reel 3, **Faites réfléchir Claude Code avant qu'il code** (valider la conception avant le code)
- Reel 9, **DeepSeek Harness : tout est plugin** (comprendre l'architecture d'un assistant)

**Sources :** [dépôt ECC](https://github.com/affaan-m/everything-claude-code), consulté le 30 décembre 2026. Il annonçait alors 72 agents.
