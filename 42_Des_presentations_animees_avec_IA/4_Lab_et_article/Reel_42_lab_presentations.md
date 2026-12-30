# Lab 42 : créer une présentation animée et lisible

À la fin de ce lab, vous saurez créer un fichier HTML avec des transitions sobres et contrôler la longueur des textes.

**Durée :** 40 minutes. **Niveau :** débutant. **Prérequis :** Un navigateur et Python 3.10 ou une version plus récente.

**Règle du lab.** Commencez par le message. Ajoutez une animation seulement si elle aide à comprendre.

**Scénario.** ARCHIALEARN présente une décision fictive en trois diapositives.

## Étape 1. Préparer le poste

Placez les fichiers du lab dans un dossier, puis ouvrez un terminal dans ce dossier. Vérifiez que Python répond avec `python --version`. Sur macOS ou Linux, la commande peut être `python3`. Aucune bibliothèque supplémentaire n'est nécessaire.

## Étape 2. Écrire les idées

Ouvrez `diapos.csv`. Chaque ligne contient un titre et un texte. Gardez une idée par ligne.

## Étape 3. Créer la présentation

```
python creer_presentation.py diapos.csv presentation.html
```

Résultat de notre essai :

```
Diapositive 1 : 9 mots
Diapositive 2 : 10 mots
Diapositive 3 : 24 mots  [trop de texte]
presentation.html créé. Flèches ou clic pour avancer.
```

## Étape 4. Raccourcir

Réécrivez la troisième diapositive en moins de vingt mots. Exemple : « Contrôler chaque total pendant un mois, puis décider. » Relancez le programme.

## Étape 5. Présenter

Ouvrez `presentation.html`. Utilisez les flèches du clavier ou un clic.

## Étape 6. Tester sans animation

Activez la réduction des animations dans les réglages d'accessibilité de votre système. Rechargez la page : les transitions doivent disparaître.

## Étape 7. Comparer avec Kimi Slides, en option

Donnez le même contenu fictif au service. Comparez la clarté, la facilité de modification et l'export.

## Exercice

Un graphique apparaît barre par barre. Est-ce utile ?

**Correction.** Oui, si vous commentez chaque barre dans l'ordre. Sinon, affichez le graphique entier et mettez en valeur la donnée importante.

## Critères de réussite

- Chaque diapositive contient moins de vingt mots
- La présentation fonctionne au clavier
- Elle reste claire sans animation

## Vidéos connexes

- Reel 17, **Monter une vidéo sans logiciel de montage** (décrire une vidéo dans un tableau)
- Reel 23, **Quel outil pour une image ou une micro-série ?** (vérifier la licence avant le rendu)

**Périmètre du test.** Les programmes ont été exécutés sous Linux le 30 décembre 2026 avec les fichiers fictifs fournis. Kimi Slides n'a pas été testé.

**Sources :** [présentation de Kimi Slides](https://www.kimi.com/fr/features/slides).
