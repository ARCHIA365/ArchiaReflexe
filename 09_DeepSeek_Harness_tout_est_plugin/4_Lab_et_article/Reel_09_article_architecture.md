# Anatomie d'un agent de code : modèle, outils, boucle, journal

*Par Rodrigue Yengo, architecte et formateur, ARCHIA365*

Comparer deux agents en comparant leurs modèles ne suffit pas. Les droits, les outils et le journal font autant la différence.

## Le problème à résoudre

ARCHIFRIDAYS veut choisir un agent de code. Trois questions reviennent : pourra-t-on changer de modèle, que peut faire l'agent sur le poste, et comment prouver ce qu'il a fait ?

## Les quatre organes

```mermaid
flowchart LR
  U[Demande] --> B[Boucle]
  B --> M[Modèle]
  M -->|Action proposée| P{Autorisée ?}
  P -->|Oui| O[Outils]
  P -->|Non| H[Personne]
  O -->|Résultat| B
  B --> J[(Journal)]
```

| Organe | Rôle | Question à poser |
|---|---|---|
| Modèle | Propose la suite | Peut-on le remplacer ? |
| Outils | Lisent, écrivent, exécutent | Lesquels sont actifs ? |
| Boucle | Enchaîne les étapes | Quand s'arrête-t-elle ? |
| Journal | Garde la trace | Où est-il conservé, et qui le reçoit ? |

DeepSeek Harness rend ce découpage visible. Dans ce projet, chaque organe est un module remplaçable par configuration.

## Le chemin discret des données

Lors de notre essai, une seule question a produit deux demandes au modèle. La seconde servait à créer le titre de la conversation.

```mermaid
sequenceDiagram
  actor U as Utilisateur
  participant A as Agent
  participant L as Modèle principal
  participant X as Modèle secondaire
  U->>A: Résume notes.txt
  A->>L: Demande et contexte
  L-->>A: Réponse
  A->>X: Crée un titre avec ce message
  X-->>A: Titre
  A-->>U: Réponse et titre
```

Le modèle secondaire peut être le même que le principal, ou celui d'un autre fournisseur. Un schéma d'architecture qui montre seulement le modèle principal est donc incomplet.

## Architecture modulaire : avantages et contreparties

| Avantage | Contrepartie | Mesure |
|---|---|---|
| Changer de modèle | Comportement différent | Rejouer un jeu de tests |
| Ajouter un module | Code tiers exécuté | Vérifier l'origine et la version |
| Adapter les droits | Configurations divergentes | Conserver la configuration dans Git |
| Remplacer le journal | Trace incomplète | Contrôler les champs obligatoires |

## Régler les droits

Trois niveaux suffisent pour commencer :

1. **Lecture seule** pour découvrir un projet ou relire du code.
2. **Écriture dans le dossier de travail** pour le développement courant.
3. **Accès complet** à éviter, sauf dans une machine jetable.

L'éditeur rappelle que le bac à sable réduit le risque sans garantir l'isolement. Une machine virtuelle ou un conteneur ajoute une seconde barrière.

## Ce que l'architecte doit formaliser

1. La liste des modules actifs et leur version.
2. Le modèle utilisé par chaque tâche, y compris les titres et les résumés.
3. Les dossiers accessibles et les actions soumises à validation.
4. La durée de conservation du journal et ses destinataires.
5. La procédure de retour arrière après une mise à jour.

## Exemple de décision d'architecture

| Rubrique | Contenu |
|---|---|
| Contexte | Étude d'un agent modulaire en version préliminaire |
| Décision | Usage limité à une machine de test, modèle local pour toutes les tâches |
| Raison | Comprendre l'architecture sans exposer de données |
| Conséquence | Pas d'utilisation sur les projets clients |
| Révision | À la publication d'une version stable |

## À retenir

Changer de modèle est simple. Savoir où vont les données demande une vérification. Dessinez toutes les flèches, même les plus discrètes.

Pour pratiquer, suivez le lab 9 et comptez les demandes reçues.

## Vidéos connexes

- Reel 10, **Changer de modèle sans changer d'outil** (garder la liberté de changer de fournisseur)
- Reel 26, **Une équipe de 72 agents : utile ou trop ?** (choisir les agents selon la tâche)

**Sources :** [architecture de DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness/blob/main/docs/architecture.md) et [configuration des modèles](https://github.com/deepseek-ai/deepseek-harness/blob/main/docs/user/guide/providers.md).
