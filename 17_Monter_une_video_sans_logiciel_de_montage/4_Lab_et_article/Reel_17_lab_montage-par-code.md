# Lab 17 : produire une vidéo de 20 secondes avec du code

À la fin de ce lab, vous saurez créer une vidéo à partir d'un tableau et tenir un registre des sons utilisés.

**Durée :** 40 minutes. **Niveau :** intermédiaire. **Prérequis :** Python 3.10 ou une version plus récente, FFmpeg et Pillow.

**Scénario.** ARCHIALEARN présente chaque formation avec une courte vidéo verticale. Seuls les textes changent.

## Étape 1. Préparer les outils

```
ffmpeg -version
pip install pillow
```

La première commande doit afficher un numéro de version.

## Étape 2. Créer la vidéo d'exemple

Placez `montage.py` et `scenes.csv` dans le même dossier, puis lancez :

```
python montage.py
```

Résultat de notre essai :

```
video.mp4 créée : 4 scènes, 20 secondes.
```

La vidéo mesure 1080 x 1920 pixels. Le son de test est produit par FFmpeg.

## Étape 3. Modifier le contenu

Ouvrez `scenes.csv`. Chaque ligne est une scène :

| Colonne | Contenu |
|---|---|
| `duree` | Secondes, avec un point décimal |
| `fond` | Couleur, par exemple `#14263a` |
| `titre` | Texte principal |
| `texte` | Texte secondaire |

Changez un titre, relancez le programme et regardez la vidéo.

## Étape 4. Choisir un son

Recherchez un son sur [Openverse](https://openverse.org/). Activez le filtre d'usage commercial si vous en avez besoin. Openverse ne garantit pas les licences affichées : ouvrez toujours la page d'origine.

Complétez ensuite `registre_des_sons.csv` : auteur, page, licence, mention à afficher et date de vérification.

## Étape 5. Ajouter le son

```
ffmpeg -i video.mp4 -i son.mp3 -map 0:v -map 1:a -c:v copy -c:a aac -shortest video_finale.mp4
```

## Étape 6. Aller plus loin avec HyperFrames

HyperFrames décrit une vidéo dans une page web, avec des animations plus riches. Il demande Node.js 22 et FFmpeg. Avant de l'installer, lisez ce point : la commande de création de projet ajoute aussi des skills à votre assistant, pour tous vos projets. L'option `--skip-skills` évite cet ajout.

```
npx hyperframes init ma-video --skip-skills
```

## Exercice

Une licence CC BY-NC accompagne un son. Pouvez-vous l'utiliser dans une vidéo qui vend une formation ?

**Correction.** Non, sauf accord de l'auteur. La mention NC interdit l'usage commercial.

## Critères de réussite

- La vidéo dure 20 secondes
- Un titre a été modifié sans toucher au programme
- Chaque son possède une ligne complète dans le registre

## Vidéos connexes

- Reel 40, **Brancher un logiciel de montage sur votre assistant** (protéger l'original avant d'automatiser)
- Reel 42, **Des présentations animées avec l'IA** (donner une raison à chaque animation)

**Périmètre du test.** Les étapes 2 et 3 ont été exécutées sous Linux le 29 décembre 2026. Pour HyperFrames, seule la création d'un projet d'exemple a été réalisée. Aucune vidéo n'a été produite avec cet outil.

**Sources :** [dépôt HyperFrames](https://github.com/heygen-com/hyperframes) et [À propos d'Openverse](https://openverse.org/about).
