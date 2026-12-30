# Lab 34 : contrôler un plan de maison produit par une IA

À la fin de ce lab, vous saurez vérifier les mesures d'un plan et préparer un échange avec un professionnel.

**Durée :** 40 minutes. **Niveau :** débutant. **Prérequis :** Python 3.10 ou une version plus récente.

**Règle du lab.** Ce lab sert à discuter d'un projet. N'utilisez pas son résultat pour construire.

**Scénario.** ARCHIA365 étudie une maison fictive de 95 m² avec trois chambres.

## Étape 1. Préparer le poste

Placez les fichiers du lab dans un dossier, puis ouvrez un terminal dans ce dossier. Vérifiez que Python répond avec `python --version`. Sur macOS ou Linux, la commande peut être `python3`. Aucune bibliothèque supplémentaire n'est nécessaire.

## Étape 2. Écrire vos règles

Ouvrez `regles_projet.json`. Les valeurs sont celles du projet fictif. Elles ne remplacent pas les règles légales ou techniques.

## Étape 3. Décrire les pièces

Ouvrez `pieces.csv`. Chaque ligne contient les dimensions, la largeur de la porte et la présence d'une fenêtre.

## Étape 4. Lancer le contrôle

```
python controler_plan.py pieces.csv regles_projet.json
```

Résultat de notre essai :

```
Chambre 2 : surface 8.5 m², minimum du projet 9 m²
Chambre 3 : fenêtre absente
Salle de bains : porte 70 cm, minimum du projet 80 cm
Surface calculée : 90.9 m². Écart avec l'annonce : -4.1 m².
3 alerte(s). Ce contrôle ne remplace pas la validation d'un professionnel.
```

## Étape 5. Corriger une pièce

Changez la largeur de la chambre 2 de 2,5 à 2,7 m, puis relancez. L'alerte de surface doit disparaître.

## Étape 6. Préparer vos questions

Notez le terrain, le plan local d'urbanisme, la structure, l'isolation et le budget. En France, un particulier doit recourir à un architecte lorsque la surface de plancher dépasse 150 m². Des règles particulières existent pour les extensions.

## Exercice

Le programme n'affiche plus aucune alerte. Le plan est-il constructible ?

**Correction.** Non. Il contrôle seulement les règles écrites dans le fichier. La structure, le terrain, les réseaux et la réglementation doivent être étudiés par des professionnels.

## Critères de réussite

- Les trois alertes sont comprises
- L'écart de surface est expliqué
- Une liste de questions est prête

## Vidéos connexes

- Reel 13, **Un agent qui prospecte sous votre contrôle** (vérifier une réponse avant d'écrire à un client)
- Reel 2, **Un PDF scanné lu sans carte graphique** (extraire le texte d'une facture et contrôler les montants)

**Périmètre du test.** Les programmes ont été exécutés sous Linux le 30 décembre 2026 avec les fichiers fictifs fournis. Aucun logiciel de dessin en trois dimensions n'a été utilisé. La surface calculée est une somme de rectangles et non une surface de plancher officielle.

**Sources :** [Service-Public, recours obligatoire à un architecte](https://www.service-public.fr/particuliers/vosdroits/F20568).
