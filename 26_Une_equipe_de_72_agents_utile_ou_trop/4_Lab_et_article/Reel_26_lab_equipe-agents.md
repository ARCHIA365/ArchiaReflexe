# Lab 26 : choisir le bon nombre d'agents

À la fin de ce lab, vous saurez décider quand un second agent est utile et mesurer le coût de coordination.

**Durée :** 35 minutes. **Niveau :** débutant. **Prérequis :** Python 3.10 ou une version plus récente.

**Règle du lab.** N'installez pas une bibliothèque complète d'agents pour ce lab. Un seul agent et une tâche fictive suffisent.

**Scénario.** ARCHIALEARN veut corriger une faute dans une page, puis préparer une mise en ligne. L'équipe se demande combien d'agents utiliser.

## Étape 1. Préparer le poste

Placez les fichiers du lab dans un dossier, puis ouvrez un terminal dans ce dossier. Vérifiez que Python répond avec `python --version`. Sur macOS ou Linux, la commande peut être `python3`. Aucune bibliothèque supplémentaire n'est nécessaire.

## Étape 2. Décrire la tâche

Écrivez une phrase pour la tâche et une phrase pour le résultat attendu. Exemple : « Corriger le titre de la page. Le titre corrigé est visible et aucun autre texte ne change. »

## Étape 3. Calculer la coordination

```
python calcul_equipe.py 1 3 10 72
```

Résultat de notre essai :

```
Agents | Liaisons possibles | Jetons de coordination | Part de coordination
     1 |                  0 |                      0 |                  0%
     3 |                  3 |                 27 000 |                 57%
    10 |                 45 |                 90 000 |                 82%
    72 |               2556 |                648 000 |                 97%
```

Les trois constantes en haut du programme sont fictives. Remplacez-les par les jetons mesurés dans votre propre outil.

## Étape 4. Comprendre le calcul

Le nombre de liaisons possibles vaut n x (n - 1) / 2. Avec 72 agents, on obtient 2 556 liaisons possibles. Tous les agents ne parlent pas ensemble, mais chacun doit recevoir un contexte.

## Étape 5. Remplir la grille

Ouvrez `choisir_les_agents.csv` et ajoutez trois tâches de votre quotidien. Gardez un seul agent quand la compétence est la même.

## Étape 6. Comparer

Exécutez une tâche fictive avec un agent, puis avec deux. Notez la durée, le coût affiché et le nombre d'erreurs. Conservez la solution la plus simple si le résultat est identique.

## Exercice

Vous devez traduire un document de deux pages. Un collègue propose cinq agents. Que répondez-vous ?

**Correction.** Un agent suffit pour traduire. Un second peut relire si le document est important. La validation finale revient à une personne qui parle la langue.

## Critères de réussite

- La tâche et le résultat sont écrits
- Chaque agent ajouté possède une compétence différente
- Une personne valide le résultat

## Vidéos connexes

- Reel 3, **Faites réfléchir Claude Code avant qu'il code** (valider la conception avant le code)
- Reel 9, **DeepSeek Harness : tout est plugin** (comprendre l'architecture d'un assistant)

**Périmètre du test.** Les programmes ont été exécutés sous Linux le 30 décembre 2026 avec les fichiers fictifs fournis. Aucun agent d'ECC n'a été installé ni exécuté. La vidéo d'origine annonçait 63 agents, le dépôt en annonçait 72 le 30 décembre 2026.

**Sources :** [dépôt ECC](https://github.com/affaan-m/everything-claude-code).
