# Lab 37 : comparer des clients simulés et de vrais entretiens

À la fin de ce lab, vous saurez préparer des entretiens avec l'IA et mesurer ce que la simulation oublie.

**Durée :** 60 minutes. **Niveau :** débutant. **Prérequis :** Un assistant d'IA et Python 3.10 ou une version plus récente.

**Règle du lab.** Ne présentez jamais une réponse simulée comme un vrai témoignage.

**Scénario.** ARCHIALEARN veut tester l'idée d'une formation d'une journée sur les agents d'IA.

## Étape 1. Préparer le poste

Placez les fichiers du lab dans un dossier, puis ouvrez un terminal dans ce dossier. Vérifiez que Python répond avec `python --version`. Sur macOS ou Linux, la commande peut être `python3`. Aucune bibliothèque supplémentaire n'est nécessaire.

## Étape 2. Simuler cinq profils

```
Joue cinq responsables de formation aux besoins différents.
Pour chacun, donne une raison d'acheter, une raison de refuser
et une question précise. Ne donne aucun taux de vente.
```

## Étape 3. Interroger de vraies personnes

Posez les mêmes questions à cinq personnes. Demandez leur accord avant de noter leurs réponses et n'écrivez pas leur nom.

## Étape 4. Comparer

```
python comparer_panels.py reponses_fictives.csv
```

Résultat de notre essai :

```
Panel simulé : 4 achat(s) sur 5. Objections : prix (3), manque de temps (2)
Panel réel : 1 achat(s) sur 5. Objections : accord du manager (2), prix (1), certification absente (1), manque de temps (1)
Objections oubliées par la simulation : accord du manager, certification absente
```

## Étape 5. Décider

Ajoutez les objections oubliées à votre offre. Fixez ensuite un essai réel, par exemple une inscription ou une précommande.

## Exercice

Quatre clients simulés sur cinq achètent. Pouvez-vous annoncer 80 % d'intérêt ?

**Correction.** Non. Ce chiffre décrit une simulation. Il ne mesure ni un marché ni une vente.

## Critères de réussite

- Les réponses simulées et réelles sont séparées
- Deux objections oubliées sont trouvées
- La prochaine preuve attendue est écrite

## Vidéos connexes

- Reel 21, **Ces mots magiques changent-ils la réponse ?** (tester une formule au lieu d'y croire)
- Reel 13, **Un agent qui prospecte sous votre contrôle** (vérifier une réponse avant d'écrire à un client)

**Périmètre du test.** Les programmes ont été exécutés sous Linux le 30 décembre 2026 avec les fichiers fictifs fournis. Toutes les réponses sont fictives, y compris celles du type « réel ». Aucun panel n'a été interrogé.

**Sources :** [dépôt skill-founder-consumer](https://github.com/alinvarat/skill-founder-consumer).
