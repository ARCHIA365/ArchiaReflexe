# Lab 19 : transformer un logo flou en fichier vectoriel

À la fin de ce lab, vous saurez convertir un logo simple en SVG et contrôler le résultat avant de l'imprimer.

**Durée :** 30 minutes. **Niveau :** débutant. **Prérequis :** Python 3.10 ou une version plus récente.

**Règle du lab.** Utilisez le logo fictif fourni, votre propre logo ou un logo pour lequel vous avez une autorisation écrite.

**Scénario.** ARCHIALEARN retrouve un ancien logo de 160 pixels de large. L'équipe doit l'imprimer sur une affiche.

## Étape 1. Rechercher la source

Avant toute conversion, demandez le fichier d'origine à la personne qui a créé le logo. Un fichier SVG, AI ou EPS sera toujours plus fidèle qu'une conversion.

## Étape 2. Installer les bibliothèques

```
pip install pillow numpy opencv-python
```

## Étape 3. Créer le logo de test

```
python creer_logo_test.py
```

Agrandissez `logo_flou.png` : les bords deviennent flous.

## Étape 4. Convertir

```
python vectoriser.py logo_flou.png logo.svg 3
```

Le chiffre 3 correspond au nombre de couleurs, fond compris. Résultat de notre essai :

```
logo.svg créé : 2 zone(s) de couleur, image d'origine 160 x 80 pixels.
```

## Étape 5. Contrôler

Ouvrez `logo.svg` dans votre navigateur et agrandissez-le fortement :

| Contrôle | Ce qu'il faut regarder |
|---|---|
| Netteté | Aucun bord flou |
| Lettres | Angles et espaces fidèles |
| Couleurs | Codes de votre charte |
| Fond | Blanc ou transparent |

Dans notre essai, les formes sont nettes, mais certains angles des lettres sont arrondis. Pour un usage officiel, remplacez les lettres par la police d'origine ou confiez la reprise à un graphiste.

## Étape 6. Corriger une couleur

Ouvrez `logo.svg` dans un éditeur de texte. Remplacez la valeur de `fill`, par exemple `#14263a`, par le code exact de votre charte.

## Exercice

Vous convertissez la photo d'un paysage avec trois couleurs. Le résultat vous déçoit. Pourquoi ?

**Correction.** Une photo contient de très nombreuses nuances. La vectorisation convient aux formes simples et aux aplats de couleur.

## Critères de réussite

- Les droits sur le logo sont vérifiés
- Le SVG reste net après un fort agrandissement
- Les couleurs correspondent à la charte
- Une personne a validé les lettres

## Dépannage

| Symptôme | Cause probable | Action |
|---|---|---|
| Une couleur manque | Nombre trop faible | Ajouter 1 |
| Petites taches | Image très compressée | Partir d'une meilleure image |
| `Image illisible` | Nom ou format incorrect | Vérifier le fichier |

## Vidéos connexes

- Reel 42, **Des présentations animées avec l'IA** (donner une raison à chaque animation)
- Reel 23, **Quel outil pour une image ou une micro-série ?** (vérifier la licence avant le rendu)

**Périmètre du test.** Les étapes 3 à 5 ont été exécutées sous Linux le 29 décembre 2026 avec un logo fictif. Les sites de conversion en ligne n'ont pas été testés. N'y déposez pas un logo confidentiel.

**Source :** [documentation SVG de MDN](https://developer.mozilla.org/fr/docs/Web/SVG).
