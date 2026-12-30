# Lab 28 : reconstruire une fonction sans copier un produit

À la fin de ce lab, vous saurez séparer la fonction, l'expression et la marque, puis contrôler votre propre version.

**Durée :** 50 minutes. **Niveau :** intermédiaire. **Prérequis :** Python 3.10 ou une version plus récente.

**Règle du lab.** N'ouvrez pas le code du logiciel étudié et ne contournez aucune protection. Vérifiez aussi votre contrat.

**Scénario.** ARCHIA365 utilise un outil fictif, AgendaPlus. L'équipe veut créer PlaniFacile, avec deux fonctions seulement.

## Étape 1. Préparer le poste

Placez les fichiers du lab dans un dossier, puis ouvrez un terminal dans ce dossier. Vérifiez que Python répond avec `python --version`. Sur macOS ou Linux, la commande peut être `python3`. Aucune bibliothèque supplémentaire n'est nécessaire.

## Étape 2. Observer le besoin

Notez ce que fait l'utilisateur : choisir un créneau et recevoir une confirmation. Ne copiez ni écran, ni texte, ni logo.

## Étape 3. Classer les éléments

Ouvrez `tri_des_elements.csv`. Pour chaque élément, choisissez : fonction, expression ou marque. Ajoutez la preuve de votre décision.

## Étape 4. Lister les éléments interdits

Écrivez dans `interdits.txt` le nom du produit, ses slogans et ses noms de fichiers. Utilisez une ligne par élément.

## Étape 5. Contrôler votre projet

```
python controler_marque.py mon_projet interdits.txt
```

Résultat de notre essai :

```
index.html, ligne 2 : « agendaplus »
index.html, ligne 2 : « réservez avec »
index.html, ligne 3 : « agendaplus »
style.css, ligne 1 : « agendaplus »
4 élément(s) à remplacer.
```

## Étape 6. Corriger

Remplacez les quatre éléments dans `mon_projet`, puis relancez le programme. Le résultat attendu est `0 élément(s) à remplacer.`

## Étape 7. Comparer les coûts

Ajoutez au coût de création les mises à jour, l'hébergement, la sécurité et l'assistance. Comparez le total sur deux ans avec l'abonnement.

## Exercice

Un développeur propose de reprendre le code JavaScript visible dans le navigateur. Est-ce acceptable ?

**Correction.** Non. Un code visible reste protégé. L'équipe doit écrire sa propre version à partir du besoin observé.

## Critères de réussite

- Chaque élément est classé
- Le contrôle affiche zéro élément
- La preuve du travail original est conservée

## Vidéos connexes

- Reel 12, **REA : comprendre un logiciel que vous possédez** (documenter un ancien logiciel)
- Reel 14, **Skills « presque illégaux » : les bons réflexes** (évaluer le risque avant l'outil)

**Périmètre du test.** Les programmes ont été exécutés sous Linux le 30 décembre 2026 avec les fichiers fictifs fournis. Replica et Craft Anything ont été lus, mais n'ont pas été exécutés. Le contrôle recherche des mots exacts : il ne remplace ni une comparaison visuelle ni un avis juridique.

**Sources :** [communiqué de la Cour de justice, affaire C-406/10](https://lexing.law/wp-content/uploads/22698473.pdf), [dépôt Craft Anything](https://github.com/storytold/craft-anything) et [dépôt Replica](https://github.com/Jakeschincariol/replica-skill).
