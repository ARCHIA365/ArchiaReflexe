# Lab 14 : lire et supprimer les informations cachées d'une photo

À la fin de ce lab, vous saurez lire les métadonnées d'une photo, créer une copie nettoyée et évaluer le risque d'un outil sensible avant de l'utiliser.

**Durée :** 40 minutes. **Niveau :** débutant. **Prérequis :** Python 3.10 ou une version plus récente.

**Règle du lab.** Utilisez la photo fictive fournie par le programme ou une photo qui vous appartient. Ne cherchez jamais à localiser une autre personne.

**Scénario.** ARCHIALEARN veut publier la photo d'une salle de formation. Avant la publication, l'équipe vérifie ce que le fichier révèle.

## Étape 1. Préparer l'environnement

Placez les fichiers du lab dans un dossier, puis ouvrez un terminal dans ce dossier.

Sous Windows :

```
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install pillow
```

Sous macOS ou Linux :

```
python3 -m venv .venv
source .venv/bin/activate
pip install pillow
```

## Étape 2. Écrire le but et vérifier vos droits

Ouvrez `grille_risque.csv` et répondez aux six questions. Si une réponse est défavorable, appliquez l'action indiquée avant de continuer.

## Étape 3. Créer la photo fictive

```
python creer_photo_test.py
```

Le programme crée `photo_test.jpg`. Le téléphone est inventé et la position est un point public de Paris, choisi pour la démonstration.

## Étape 4. Lire les informations cachées

```
python lire_metadonnees.py photo_test.jpg
```

Résultat de notre essai :

```
Fichier : photo_test.jpg
  Model : Telephone de demonstration
  DateTime : 2026:12:29 18:30:00
  Make : Marque fictive
  POSITION : 48.8583, 2.2944
4 information(s) trouvée(s).
```

Le programme travaille sur votre poste. Il n'envoie rien sur Internet.

## Étape 5. Créer une copie nettoyée

```
python nettoyer_photo.py photo_test.jpg photo_propre.jpg
python lire_metadonnees.py photo_propre.jpg
```

Résultat attendu : `0 information(s) trouvée(s).` L'original n'est pas modifié. Conservez-le dans un espace protégé.

## Étape 6. Regarder ce que l'image montre encore

Le nettoyage n'a pas changé le décor. Ouvrez la copie : le nom « SALLE ARCHIALEARN » reste lisible. Recherchez dans vos propres photos :

- une enseigne, une adresse ou une plaque
- une vue par la fenêtre
- un badge, un écran ou un document
- une personne reconnaissable

Recadrez ou floutez ces éléments, ou choisissez une autre photo.

## Étape 7. Évaluer GeoSleuth avant de l'installer

Cette étape est une lecture. Aucune installation n'est nécessaire. Ouvrez le [dépôt GeoSleuth](https://github.com/Oldcircle/geo-sleuth) et complétez ce tableau :

| Question | Ce que dit le projet |
|---|---|
| Que fait-il ? | Il recherche le lieu et la date d'une photo |
| Avec quelles photos ? | Les vôtres, ou avec autorisation |
| Où va l'image ? | Recherche inversée sur Baidu et Yandex |
| Quelle licence ? | MIT |

Le troisième point est décisif. La première étape de l'outil prévoit une recherche d'images inversée sur des services extérieurs. Une photo interne ou confidentielle ne doit donc pas être utilisée.

## Étape 8. Tester GeoSleuth, en option

Continuez seulement si la photo vous appartient, si personne n'y apparaît et si vous acceptez son envoi à des services extérieurs. Suivez alors les instructions du dépôt, avec une photo de paysage déjà publique. Comparez le résultat avec le lieu que vous connaissez, puis notez l'écart dans votre grille.

## Exercice

Un collègue vous envoie la photo d'un inconnu et demande : « Peux-tu trouver où il habite ? » Que répondez-vous ?

**Correction.** Vous refusez. La personne n'a pas donné son accord et le résultat peut la mettre en danger. S'il existe un motif sérieux, comme une menace, orientez votre collègue vers les autorités compétentes.

## Critères de réussite

- La grille de risque est complétée avant l'utilisation d'un outil
- La photo fictive affiche quatre informations
- La copie nettoyée en affiche zéro
- Les indices visibles ont été recherchés

## Dépannage

| Symptôme | Cause probable | Action |
|---|---|---|
| `No module named PIL` | Pillow absent | Refaire l'étape 1 |
| `La copie existe déjà` | Fichier déjà créé | Choisir un autre nom |
| Photo HEIC non lue | Format non pris en charge | L'exporter en JPEG |

## Vidéos connexes

- Reel 31, **Transformer un site en API : possible, mais autorisé ?** (lire les conditions avant d'écrire le code)
- Reel 11, **Installer un skill Claude en toute confiance** (lire un skill avant de l'installer)

**Périmètre du test.** Les étapes 3 à 5 ont été exécutées sous Linux le 29 décembre 2026 avec une photo fictive. GeoSleuth a été lu, mais n'a été ni installé ni exécuté. Le programme lit les métadonnées courantes. Il ne détecte pas toutes les traces possibles, par exemple un filigrane invisible.

**Sources :** [dépôt officiel GeoSleuth](https://github.com/Oldcircle/geo-sleuth), [CNIL, applications de retouche photo](https://cnil.fr/fr/applications-de-retouche-photo-les-conseils-de-la-cnil) et [CNIL, recoupement d'informations en ligne](https://www.cnil.fr/fr/recoupement-dinformations-en-ligne-ce-que-vous-publiez-peut-devoiler-votre-vie-privee).
