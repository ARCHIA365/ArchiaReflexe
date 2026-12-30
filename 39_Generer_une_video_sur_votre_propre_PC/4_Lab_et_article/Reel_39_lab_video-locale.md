# Lab 39 : décider si un modèle vidéo peut fonctionner sur votre PC

À la fin de ce lab, vous saurez lire une licence, comparer la mémoire et estimer le coût d'un essai.

**Durée :** 40 minutes. **Niveau :** débutant. **Prérequis :** Python 3.10 ou une version plus récente.

**Règle du lab.** Ne téléchargez aucun modèle avant d'avoir vérifié sa licence pour votre pays et votre usage.

**Scénario.** ARCHIA365 veut créer des séquences courtes pour ses formations, sur un ordinateur situé en France.

## Étape 1. Préparer le poste

Placez les fichiers du lab dans un dossier, puis ouvrez un terminal dans ce dossier. Vérifiez que Python répond avec `python --version`. Sur macOS ou Linux, la commande peut être `python3`. Aucune bibliothèque supplémentaire n'est nécessaire.

## Étape 2. Lire la licence

Ouvrez `licences_modeles.csv`. La page de MiniMax H3, consultée le 30 décembre 2026, exclut l'Union européenne pour l'usage local. Complétez la ligne de Wan à partir de sa fiche officielle, pour la version précise que vous étudiez.

## Étape 3. Connaître votre carte graphique

Sous Windows, ouvrez le Gestionnaire des tâches, puis Performance et GPU. Notez la mémoire dédiée. Comparez-la avec la mémoire demandée par le modèle.

## Étape 4. Estimer l'électricité

```
python estimer_local.py 12 5 450 0,20
```

Résultat de notre essai :

```
Temps de calcul : 1.0 h
Énergie : 0.45 kWh, soit 0.09 €
Ajoutez le prix du matériel et votre temps de contrôle.
```

Les valeurs sont : 12 minutes par essai, 5 essais, 450 watts et 0,20 € par kWh. Remplacez-les par vos mesures.

## Étape 5. Ajouter le vrai coût

Ajoutez le prix du matériel, le temps d'installation et le temps de contrôle. Comparez avec un service en ligne sur la même durée.

## Étape 6. Décider

Choisissez : continuer, louer une carte graphique ou utiliser un service. Écrivez la raison et la date.

## Exercice

Un site propose de télécharger MiniMax H3 sans parler du pays. Pouvez-vous l'utiliser en France ?

**Correction.** Pas sur cette seule base. La licence de l'éditeur s'applique, même si le fichier est disponible ailleurs. Demandez une autorisation écrite ou choisissez un autre modèle.

## Critères de réussite

- Le pays et l'usage commercial sont vérifiés
- La mémoire de la carte est connue
- Le coût comprend le matériel et le temps

## Vidéos connexes

- Reel 6, **Un GPU de 96 Go sans l'acheter** (louer une carte graphique et penser à l'éteindre)
- Reel 17, **Monter une vidéo sans logiciel de montage** (décrire une vidéo dans un tableau)

**Périmètre du test.** Les programmes ont été exécutés sous Linux le 30 décembre 2026 avec les fichiers fictifs fournis. Aucun modèle vidéo n'a été téléchargé et aucune vidéo n'a été générée. Ce lab ne constitue pas un avis juridique.

**Sources :** [page officielle de MiniMax H3](https://design.minimax.io/h3).
