# Lab 27 : créer un skill sans recopier la source

À la fin de ce lab, vous saurez transformer une méthode en skill et repérer les passages copiés.

**Durée :** 45 minutes. **Niveau :** débutant. **Prérequis :** Python 3.10 ou une version plus récente.

**Règle du lab.** Utilisez vos propres notes ou un document autorisé. Ne chargez pas un livre protégé dans un service en ligne sans droit.

**Scénario.** ARCHIALEARN veut créer un skill pour préparer ses réunions à partir d'un document interne fictif.

## Étape 1. Préparer le poste

Placez les fichiers du lab dans un dossier, puis ouvrez un terminal dans ce dossier. Vérifiez que Python répond avec `python --version`. Sur macOS ou Linux, la commande peut être `python3`. Aucune bibliothèque supplémentaire n'est nécessaire.

## Étape 2. Vérifier vos droits

Notez le titre, l'auteur, la licence et la date de consultation. Pour une vidéo, vérifiez aussi les conditions de la plateforme. Sans droit clair, demandez une autorisation.

## Étape 3. Contrôler un skill trop proche

```
python controler_copie.py source_fictive.txt skill_copie.md
```

Résultat de notre essai :

```
PASSAGE COPIÉ (15 mots) : réunion l animateur écrit une question précise puis il envoie les documents deux jours avant
PASSAGE COPIÉ (17 mots) : pendant l échange il donne la parole à chaque personne et note les décisions jamais les discussions
2 passage(s) identique(s), 82% du skill.
```

Le programme signale toute suite de huit mots identiques.

## Étape 4. Réécrire la méthode

Fermez la source. Écrivez les étapes de mémoire, sous forme d'actions. Commencez par un verbe et ajoutez un résultat vérifiable.

## Étape 5. Contrôler la nouvelle version

```
python controler_copie.py source_fictive.txt skill_reformule.md
```

Résultat de notre essai :

```
0 passage(s) identique(s), 0% du skill.
```

## Étape 6. Tester le skill

Ouvrez `skill_reformule.md`. Il contient un nom, une description et quatre étapes. Pour l'utiliser, copiez-le sous le nom `SKILL.md` dans un dossier de skill, puis testez-le avec une réunion fictive.

## Exercice

Le programme affiche 0 %. Pouvez-vous publier le skill sans autre vérification ?

**Correction.** Non. Le programme trouve seulement les suites de mots identiques. Une traduction, une paraphrase très proche ou la reprise d'un tableau peut encore poser un problème.

## Critères de réussite

- La source et les droits sont notés
- Le skill décrit des actions et ne contient aucun extrait
- Un cas réel ou fictif a été testé

## Vidéos connexes

- Reel 11, **Installer un skill Claude en toute confiance** (lire un skill avant de l'installer)
- Reel 14, **Skills « presque illégaux » : les bons réflexes** (évaluer le risque avant l'outil)

**Périmètre du test.** Les programmes ont été exécutés sous Linux le 30 décembre 2026 avec les fichiers fictifs fournis. Le skill n'a pas été chargé dans un assistant. Ce lab ne constitue pas un avis juridique.

**Sources :** document source fictif rédigé par ARCHIA365.
