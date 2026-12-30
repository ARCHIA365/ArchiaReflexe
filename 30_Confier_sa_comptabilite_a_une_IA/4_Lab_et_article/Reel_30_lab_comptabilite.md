# Lab 30 : contrôler un rapprochement bancaire préparé par une IA

À la fin de ce lab, vous saurez comparer la réponse d'une IA avec un contrôle simple et reproductible.

**Durée :** 45 minutes. **Niveau :** débutant. **Prérequis :** Python 3.10 ou une version plus récente.

**Règle du lab.** Les fichiers sont fictifs. N'envoyez pas un relevé réel à une IA sans l'accord de l'entreprise.

**Scénario.** ARCHIA365 prépare la fin du mois de novembre. Le relevé contient cinq lignes et le journal quatre.

## Étape 1. Préparer le poste

Placez les fichiers du lab dans un dossier, puis ouvrez un terminal dans ce dossier. Vérifiez que Python répond avec `python --version`. Sur macOS ou Linux, la commande peut être `python3`. Aucune bibliothèque supplémentaire n'est nécessaire.

## Étape 2. Regarder les données

Ouvrez `banque.csv` et `journal.csv`. Les colonnes sont : date, libellé et montant. Cherchez vous-même les écarts pendant deux minutes.

## Étape 3. Demander à l'IA

Donnez les deux fichiers fictifs à votre assistant et écrivez :

```
Rapproche ces deux fichiers. Donne les lignes rapprochées,
les lignes sans écriture et les écarts. N'invente aucun montant.
```

## Étape 4. Lancer le contrôle

```
python rapprocher.py banque.csv journal.csv
```

Résultat de notre essai :

```
SANS ÉCRITURE : 2026-11-18 Virement client B 850,00
SANS ÉCRITURE : 2026-11-28 Frais bancaires -12,50
SANS MOUVEMENT BANCAIRE : 2026-11-17 Facture client B 805,00
3 ligne(s) rapprochée(s). Écart total : 32.50 €
```

## Étape 5. Interpréter les écarts

Les frais bancaires de 12,50 € ne sont pas dans le journal. Le montant du client B est inversé : 850 € à la banque et 805 € dans le journal. L'écart total vaut 45 - 12,50 = 32,50 €.

## Étape 6. Prévoir la sortie

Écrivez vos règles comptables dans un document. Vérifiez que l'outil exporte les écritures, les pièces et l'historique dans un format lisible.

## Exercice

L'IA annonce : « Tout est rapproché. » Le programme signale trois lignes. Que faites-vous ?

**Correction.** Vous ouvrez les pièces d'origine pour les trois lignes. Vous corrigez le journal si nécessaire, puis vous relancez le contrôle. La décision reste humaine.

## Critères de réussite

- Trois lignes sont rapprochées
- L'écart de 32,50 € est expliqué
- Une personne a validé chaque correction

## Vidéos connexes

- Reel 2, **Un PDF scanné lu sans carte graphique** (extraire le texte d'une facture et contrôler les montants)
- Reel 10, **Changer de modèle sans changer d'outil** (garder la liberté de changer de fournisseur)

**Périmètre du test.** Les programmes ont été exécutés sous Linux le 30 décembre 2026 avec les fichiers fictifs fournis. Le module de comptabilité d'OpenAI n'a pas été testé. Le programme compare le montant et une date proche de cinq jours. Il ne traite ni la TVA ni les paiements groupés.

**Sources :** [annonce de ChatGPT for Accounting, Dataconomy](https://dataconomy.com/2026/11/19/openai-launches-chatgpt-for-accounting-with-finance/).
