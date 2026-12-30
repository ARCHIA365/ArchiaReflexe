# Lab 41 : retrouver votre style dans un texte assisté par l'IA

À la fin de ce lab, vous saurez mesurer votre façon d'écrire et la transformer en règles simples.

**Durée :** 35 minutes. **Niveau :** débutant. **Prérequis :** Python 3.10 ou une version plus récente.

**Règle du lab.** Le but est d'écrire clairement. Respectez toujours une règle qui demande de signaler l'usage de l'IA.

**Scénario.** Une formatrice d'ARCHIALEARN trouve que ses messages assistés par l'IA ne lui ressemblent plus.

## Étape 1. Préparer le poste

Placez les fichiers du lab dans un dossier, puis ouvrez un terminal dans ce dossier. Vérifiez que Python répond avec `python --version`. Sur macOS ou Linux, la commande peut être `python3`. Aucune bibliothèque supplémentaire n'est nécessaire.

## Étape 2. Rassembler vos textes

Copiez trois messages que vous avez écrits dans `mes_textes.txt`. Retirez les noms et les informations confidentielles.

## Étape 3. Mesurer

```
python empreinte_style.py mes_textes.txt texte_assiste.txt
```

Résultat de notre essai :

```
Mesure                        Vos textes   Texte assisté
Mots par phrase                      6.2            16.7
Questions pour 10 phrases            2.0             0.0
Formules toutes faites               0.0             5.0
Tirets longs                         0.0             0.0
```

## Étape 4. Écrire vos règles

```
Phrases courtes, douze mots en moyenne au maximum.
Commence par le résultat, puis donne la raison.
Pose une question précise si une décision est attendue.
N'utilise pas : « en constante évolution », « de plus ».
```

## Étape 5. Demander une nouvelle version

Donnez vos règles et un exemple à l'assistant. Relancez la mesure, puis lisez le texte à voix haute.

## Étape 6. Vérifier le fond

Contrôlez les noms, les dates et les chiffres. Supprimez toute phrase que vous ne pourriez pas expliquer.

## Exercice

Un étudiant veut utiliser cette méthode pour cacher l'aide de l'IA dans un devoir qui l'interdit. Que répondez-vous ?

**Correction.** Il doit respecter la consigne. Il peut utiliser les mesures pour relire un texte qu'il a écrit lui-même, si l'établissement l'autorise.

## Critères de réussite

- Trois règles de style sont écrites
- Les formules vides ont été retirées
- Les faits sont vérifiés

## Vidéos connexes

- Reel 18, **Votre chaîne YouTube avec les skills Claude** (choisir une accroche avec vos critères)
- Reel 24, **Adapter son CV avec l'IA, sans mentir** (repérer chaque ajout de l'IA)

**Périmètre du test.** Les programmes ont été exécutés sous Linux le 30 décembre 2026 avec les fichiers fictifs fournis. Les textes sont fictifs. Quatre mesures simples ne décrivent pas tout un style et ne permettent pas de savoir si un texte vient d'une IA.

**Sources :** exemples rédigés par ARCHIA365.
