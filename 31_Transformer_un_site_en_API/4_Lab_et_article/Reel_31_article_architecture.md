# D'un site à une API : l'autorisation avant l'intégration

*Par Rodrigue Yengo, architecte et formateur, ARCHIA365*

Observer les échanges d'un site et produire un client logiciel est devenu simple. Une intégration durable demande pourtant autre chose : un accord, une limite et une solution de remplacement.

## Le problème à résoudre

ARCHIALEARN recopie chaque lundi les tarifs d'un fournisseur. Le site ne présente aucune API publique. Un outil comme Reverse API Engineer peut analyser les échanges et écrire un programme. Mais ces échanges internes n'ont pas été conçus comme un contrat entre les deux entreprises.

## Choisir le bon chemin

```mermaid
flowchart TB
  B[Besoin de données] --> A{API officielle ?}
  A -->|Oui| U[Utiliser l'API]
  A -->|Non| D{Accord écrit ?}
  D -->|Oui| L[Accès limité et surveillé]
  D -->|Non| X[Export manuel ou autre source]
```

## Comparer les options

| Option | Stabilité | Risque |
|---|---|---|
| API officielle | Élevée | Faible si les conditions sont respectées |
| Export fourni par le partenaire | Moyenne | Faible |
| API interne avec accord | Faible | Changement sans préavis |
| API interne sans accord | Inconnue | Juridique, sécurité et image |

## Protéger la capture

Un fichier HAR enregistre les échanges du navigateur. Il peut contenir des cookies et des jetons qui donnent accès à un compte. Il doit être traité comme un secret, analysé sur le poste, puis supprimé.

## Prévoir la panne

```mermaid
flowchart LR
  P[Programme] --> T{Format attendu ?}
  T -->|Oui| S[Stockage]
  T -->|Non| N[Alerte et arrêt]
  N --> M[Procédure manuelle]
```

Une modification du site ne doit pas remplir votre base avec des valeurs fausses. Le programme doit vérifier le format et s'arrêter au premier doute.

## Ce que l'architecte doit formaliser

1. L'accord et sa durée.
2. Les données lues et leur usage.
3. La fréquence maximale.
4. Le responsable de l'alerte.
5. La solution manuelle.

## Exemple de décision d'architecture

| Rubrique | Contenu |
|---|---|
| Contexte | Lecture hebdomadaire de tarifs |
| Décision | Demande d'export officiel au fournisseur |
| Raison | Le besoin ne justifie pas une API interne |
| Conséquence | La mise à jour dépend du partenaire |
| Révision | Si une API officielle est publiée |

## À retenir

Une donnée visible peut rester soumise à des conditions. L'accord fait partie de l'architecture.

Pour pratiquer, suivez le lab 31.

## Vidéos connexes

- Reel 14, **Skills « presque illégaux » : les bons réflexes** (évaluer le risque avant l'outil)
- Reel 5, **Votre agent n'a pas besoin de Chrome** (lire le web sans obéir aux pages)

**Sources :** [dépôt Reverse API Engineer](https://github.com/kalil0321/reverse-api-engineer). Cet article ne constitue pas un avis juridique.
