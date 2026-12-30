# Lab 40 : protéger un projet vidéo avant de l'automatiser

À la fin de ce lab, vous saurez créer une copie de travail et prouver que l'original n'a pas changé.

**Durée :** 40 minutes. **Niveau :** intermédiaire. **Prérequis :** Python 3.10. DaVinci Resolve Studio pour l'étape facultative.

**Règle du lab.** N'autorisez jamais un assistant à travailler directement sur l'original.

**Scénario.** ARCHIALEARN veut automatiser une coupe identique sur plusieurs vidéos.

## Étape 1. Préparer le poste

Placez les fichiers du lab dans un dossier, puis ouvrez un terminal dans ce dossier. Vérifiez que Python répond avec `python --version`. Sur macOS ou Linux, la commande peut être `python3`. Aucune bibliothèque supplémentaire n'est nécessaire. Créez un dossier `projet` avec deux fichiers fictifs.

## Étape 2. Créer une copie

```
python proteger_projet.py copier projet copie
```

Résultat attendu : `Copie créée : copie. Travaillez uniquement dans la copie.` Le programme enregistre aussi l'empreinte de chaque fichier original.

## Étape 3. Vérifier l'original

```
python proteger_projet.py verifier projet
```

Résultat de notre essai : `Original intact.` Modifiez ensuite un fichier de `projet` et relancez. Le programme indique son nom.

## Étape 4. Préparer DaVinci Resolve, en option

Dans la version Studio, ouvrez Preferences, System, General. Réglez External scripting using sur Local. N'activez pas l'accès réseau.

## Étape 5. Tester une seule action, en option

Suivez le dépôt officiel du connecteur. Demandez d'abord une lecture : « Donne le nom de la timeline active. » Essayez ensuite une seule modification dans la copie.

## Étape 6. Contrôler

Regardez la vidéo entière, écoutez le son et relancez la vérification de l'original.

## Exercice

L'assistant propose de traiter vingt vidéos après un seul essai réussi. Acceptez-vous ?

**Correction.** Pas encore. Testez trois vidéos différentes, contrôlez les résultats, puis traitez un petit lot. Gardez toujours les originaux.

## Critères de réussite

- La copie est séparée de l'original
- Une modification volontaire est détectée
- Une personne a regardé le résultat entier

## Vidéos connexes

- Reel 17, **Monter une vidéo sans logiciel de montage** (décrire une vidéo dans un tableau)
- Reel 33, **Quatre connecteurs pour votre assistant, et leurs droits** (donner le droit minimal à chaque connecteur)

**Périmètre du test.** Les programmes ont été exécutés sous Linux le 30 décembre 2026 avec les fichiers fictifs fournis. Le connecteur DaVinci Resolve MCP et DaVinci Resolve n'ont pas été installés.

**Sources :** [dépôt DaVinci Resolve MCP](https://github.com/samuelgursky/davinci-resolve-mcp).
