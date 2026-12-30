# Lab 32 : dessiner les liens d'une application avant de la modifier

À la fin de ce lab, vous saurez créer une carte du projet et lister les fichiers touchés par un changement.

**Durée :** 40 minutes. **Niveau :** intermédiaire. **Prérequis :** Python 3.10 ou une version plus récente.

**Règle du lab.** Travaillez sur une copie. Un service en ligne qui dessine votre code peut le lire : ne lui confiez pas un projet confidentiel.

**Scénario.** ARCHIA365 doit modifier un taux de TVA dans une petite application fictive.

## Étape 1. Préparer le poste

Placez les fichiers du lab dans un dossier, puis ouvrez un terminal dans ce dossier. Vérifiez que Python répond avec `python --version`. Sur macOS ou Linux, la commande peut être `python3`. Aucune bibliothèque supplémentaire n'est nécessaire.

## Étape 2. Dessiner la carte

```
python carte_projet.py projet_fictif
```

Résultat de notre essai :

```
```mermaid
flowchart LR
  application --> courriels
  application --> factures
  courriels --> factures
  factures --> tarifs
```
```

Collez ce texte dans un éditeur compatible avec Mermaid pour voir le schéma.

## Étape 3. Mesurer l'effet

```
python carte_projet.py projet_fictif tarifs
```

Résultat de notre essai :

```
```mermaid
flowchart LR
  application --> courriels
  application --> factures
  courriels --> factures
  factures --> tarifs
```
Modifier « tarifs » peut toucher : application, courriels, factures
```

## Étape 4. Tester avant et après

```
python projet_fictif/application.py
```

Le programme affiche `Total : 120.0 euros`. Changez `TAUX` en `0.10` dans `tarifs.py`, puis relancez. Vous devez obtenir `Total : 110.0 euros`.

## Étape 5. Rechercher les liens invisibles

Listez les bases de données, les fichiers et les services appelés. Ajoutez-les à la main sur le schéma.

## Étape 6. Comparer avec GitDiagram, en option

Utilisez uniquement un dépôt public que vous pouvez partager. Comparez le schéma produit avec le vôtre et notez les différences.

## Exercice

Le programme indique que `outils` ne touche aucun autre fichier. Pouvez-vous le supprimer ?

**Correction.** Pas encore. Un autre programme, une tâche planifiée ou un chargement dynamique peut l'utiliser. Recherchez son nom et testez l'application sur une copie.

## Critères de réussite

- La carte contient quatre liens
- Trois fichiers touchés sont trouvés
- Le test est fait avant et après le changement

## Vidéos connexes

- Reel 12, **REA : comprendre un logiciel que vous possédez** (documenter un ancien logiciel)
- Reel 3, **Faites réfléchir Claude Code avant qu'il code** (valider la conception avant le code)

**Périmètre du test.** Les programmes ont été exécutés sous Linux le 30 décembre 2026 avec les fichiers fictifs fournis. Le programme lit les liens entre fichiers Python d'un même dossier. GitDiagram a été lu, mais n'a pas été utilisé.

**Sources :** [dépôt GitDiagram](https://github.com/ahmedkhaleel2004/gitdiagram).
