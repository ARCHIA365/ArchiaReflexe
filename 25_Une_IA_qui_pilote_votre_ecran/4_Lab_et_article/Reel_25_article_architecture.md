# Agents qui pilotent un écran : placer le contrôle avant l'action

*Par Rodrigue Yengo, architecte et formateur, ARCHIA365*

Une IA qui utilise la souris peut travailler dans presque toute application, même sans connecteur. C'est sa force, et c'est aussi son principal risque : elle hérite de tout ce que la session ouverte permet de faire.

## Le problème à résoudre

ARCHIA365 veut recopier chaque semaine des chiffres d'un site vers un tableur. L'agent réussit la tâche. Mais la même session contient une messagerie, un gestionnaire de fichiers et un navigateur connecté. Le périmètre réel de l'agent est donc beaucoup plus large que son besoin.

## Une architecture en quatre zones

```mermaid
flowchart TB
  subgraph I[Espace isolé]
    E[Écran de test] --> M[Modèle]
    M --> P[Action proposée]
  end
  P --> F{Filtre de règles}
  F -->|Autorisée| X[Exécution]
  F -->|Sensible| H[Confirmation humaine]
  F -->|Interdite| R[Refus]
  H --> X
  X --> J[Journal]
  R --> J
```

Le filtre se trouve hors du modèle. Une consigne écrite dans la demande peut être ignorée ou contournée. Une règle appliquée par un programme reçoit la même action et donne la même décision.

## Pourquoi une page web peut donner un ordre

L'agent lit l'écran pour comprendre où cliquer. Une page peut contenir un texte destiné à le tromper. La documentation d'Anthropic décrit ce risque et recommande un environnement dédié, avec peu de droits et sans donnée sensible.

## Classer les actions

| Type d'action | Exemple | Décision |
|---|---|---|
| Lire | Ouvrir le tableur de test | Autoriser |
| Écrire, réversible | Remplir une cellule | Autoriser et tracer |
| Écrire, difficile à annuler | Envoyer, supprimer, payer | Confirmer |
| Accéder à un secret | Saisir un mot de passe | Refuser |

## Ce que l'architecte doit formaliser

1. La liste des applications autorisées.
2. Les actions qui exigent une confirmation.
3. Le compte technique utilisé et ses droits.
4. La durée de conservation du journal.
5. La personne qui peut arrêter l'agent.

## Exemple de décision d'architecture

| Rubrique | Contenu |
|---|---|
| Contexte | Recopie hebdomadaire de chiffres publics |
| Décision | Machine isolée, deux applications autorisées, filtre externe |
| Raison | L'effet d'une erreur reste limité |
| Conséquence | Une confirmation humaine ralentit certaines actions |
| Révision | À chaque nouvelle application autorisée |

## À retenir

L'agent doit recevoir les droits de la tâche, et non ceux de la personne qui le lance.

Pour pratiquer, suivez le lab 25.

## Vidéos connexes

- Reel 5, **Votre agent n'a pas besoin de Chrome** (lire le web sans obéir aux pages)
- Reel 33, **Quatre connecteurs pour votre assistant, et leurs droits** (donner le droit minimal à chaque connecteur)

**Sources :** [documentation Anthropic](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool) et [présentation de DeepSeek V4.1 Flash](https://appdevelopermagazine.com/deepseek-v4.1-flash-gets-computer-use/).
