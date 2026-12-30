# Lab 21 : tester un mot magique à l'aveugle

À la fin de ce lab, vous saurez comparer deux demandes sans vous laisser influencer et mesurer la part du hasard.

**Durée :** 45 minutes. **Niveau :** débutant. **Prérequis :** Python 3.10 et un assistant d'IA.

**Scénario.** Un membre d'ARCHIFRIDAYS affirme que le mot « L99 » améliore toutes les réponses. L'équipe veut le vérifier.

## Étape 1. Comprendre ces mots

OODA désigne une méthode de décision : observer, s'orienter, décider, agir. L99 et `/godmode` circulent sur les réseaux. Des vérifications indépendantes indiquent que ces mots ne sont pas des fonctions officielles de Claude. Un modèle peut tout de même réagir au sens d'un mot.

## Étape 2. Préparer cinq questions

Choisissez cinq questions de votre métier, avec une réponse que vous savez juger. Exemple : « Explique la différence entre une sauvegarde et un archivage à un débutant. »

## Étape 3. Obtenir les réponses

Pour chaque question, ouvrez deux nouvelles conversations avec le même modèle. Posez la question seule, puis avec le mot. Enregistrez les réponses :

```
sans_mot/1.txt    avec_mot/1.txt
sans_mot/2.txt    avec_mot/2.txt
```

Désactivez la mémoire ou utilisez une conversation temporaire si votre outil le permet. Remplacez les deux réponses fictives fournies.

## Étape 4. Comparer à l'aveugle

```
python test_aveugle.py
```

Le programme mélange les réponses et les appelle A et B. Tapez A, B ou E pour égalité. L'origine n'apparaît qu'à la fin, dans le total.

Si le mot est répété dans une réponse, retirez-le avant la comparaison. Sinon, vous sauriez laquelle vous lisez.

## Étape 5. Mesurer le hasard

```
python test_aveugle.py hasard 5
python test_aveugle.py hasard 20
```

| Comparaisons | Victoires d'une version | Probabilité due au hasard |
|---|---|---|
| 5 | 4 ou plus | 37,5 % |
| 20 | 15 ou plus | 4,1 % |

Avec cinq essais, un score de quatre à un ne prouve presque rien. Avec vingt essais, quinze victoires deviennent un signal sérieux.

## Étape 6. Essayer une demande précise

Comparez maintenant la question simple avec une version qui précise le public, le format et la longueur. Ces consignes sont utiles, car vous pouvez vérifier si elles sont respectées.

## Exercice

Une vidéo montre une seule réponse, très réussie, avec un mot magique. Quelle information manque-t-il ?

**Correction.** La réponse obtenue sans le mot, le nombre d'essais et les cas où la méthode a échoué.

## Critères de réussite

- Le même modèle a été utilisé pour les deux versions
- Les choix ont été faits sans connaître l'origine
- La conclusion mentionne le nombre d'essais

## Vidéos connexes

- Reel 44, **Bien commencer avec Claude en quatre étapes** (poser les règles avant le premier usage)
- Reel 37, **Tester une idée avec des clients simulés** (simuler pour préparer, interroger pour décider)

**Périmètre du test.** Le programme a été exécuté le 29 décembre 2026 avec des réponses fictives. Aucun modèle d'IA n'a été évalué. Les probabilités supposent deux versions de même qualité et aucune égalité.

**Sources :** [vérification d'Amit Kothari](https://amitkoth.com/claude-cheat-codes-tested) et [conseils officiels d'Anthropic](https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/overview).
