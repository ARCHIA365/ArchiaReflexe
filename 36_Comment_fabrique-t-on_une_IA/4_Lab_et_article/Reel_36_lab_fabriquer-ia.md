# Lab 36 : construire un très petit modèle de langage

À la fin de ce lab, vous saurez expliquer comment un modèle prédit un mot et pourquoi il peut se tromper.

**Durée :** 40 minutes. **Niveau :** débutant. **Prérequis :** Python 3.10 ou une version plus récente.

**Règle du lab.** Le texte fourni est fictif. Vous pouvez le remplacer par vos propres phrases.

**Scénario.** ARCHIALEARN prépare une démonstration simple pour expliquer l'IA à un public débutant.

## Étape 1. Préparer le poste

Placez les fichiers du lab dans un dossier, puis ouvrez un terminal dans ce dossier. Vérifiez que Python répond avec `python --version`. Sur macOS ou Linux, la commande peut être `python3`. Aucune bibliothèque supplémentaire n'est nécessaire.

## Étape 2. Relier les six étapes

| Étape | Dans un grand modèle | Dans ce lab |
|---|---|---|
| 1 | Rassembler des textes | `corpus.txt` |
| 2 | Découper en tokens | Un mot entier |
| 3 | Transformer en nombres | Un comptage |
| 4 | Utiliser un transformeur | Non reproduit |
| 5 | Pré-entraîner | Compter le mot suivant |
| 6 | Post-entraîner | Non reproduit |

## Étape 3. Observer les probabilités

```
python mini_modele.py corpus.txt le
```

Résultat de notre essai :

```
Apprentissage : 55 mots lus, 20 mots différents.
Après « le », le modèle propose :
  cours : 27%
  participant : 27%
  formateur : 20%
  quiz : 20%
Phrase produite : le cours .
```

## Étape 4. Changer le mot de départ

```
python mini_modele.py corpus.txt participant
```

Résultat de notre essai :

```
Apprentissage : 55 mots lus, 20 mots différents.
Après « participant », le modèle propose :
  lit : 25%
  passe : 25%
  pose : 25%
  . : 25%
Phrase produite : participant passe le quiz .
```

## Étape 5. Tester une limite

```
python mini_modele.py corpus.txt transformeur
```

Résultat de notre essai :

```
Apprentissage : 55 mots lus, 20 mots différents.
Mot inconnu : le modèle ne connaît que son corpus.
```

Ce petit modèle refuse un mot inconnu. Un grand modèle produit souvent une réponse, même lorsqu'il ne connaît pas le sujet.

## Étape 6. Modifier le texte

Ajoutez dix fois la phrase « Le quiz est facile. » Relancez avec `quiz`. Les probabilités changent : les données influencent la réponse.

## Exercice

Le modèle écrit « Le participant corrige le quiz ». La phrase est correcte en français. Est-elle vraie ?

**Correction.** On ne peut pas le savoir. Le modèle assemble des suites possibles. La vérité doit être vérifiée dans une source.

## Critères de réussite

- Vous savez expliquer un token avec vos mots
- Vous avez observé un changement de probabilité
- Vous distinguez une phrase probable d'une phrase vraie

## Vidéos connexes

- Reel 7, **Un modèle 27B dans moins de 6 Go** (comprendre la compression d'un modèle)
- Reel 21, **Ces mots magiques changent-ils la réponse ?** (tester une formule au lieu d'y croire)

**Périmètre du test.** Les programmes ont été exécutés sous Linux le 30 décembre 2026 avec les fichiers fictifs fournis. Ce programme compte des paires de mots. Il n'utilise ni réseau de neurones ni transformeur.

**Sources :** [LLM Course de Hugging Face](https://huggingface.co/learn/llm-course).
