# Lab 24 : adapter un CV avec l'IA, sans rien inventer

À la fin de ce lab, vous saurez adapter un CV à une offre et repérer chaque élément ajouté par l'IA.

**Durée :** 30 minutes. **Niveau :** débutant. **Prérequis :** Python 3.10 et un assistant d'IA.

**Règle du lab.** Commencez avec le CV fictif. Pour votre vrai CV, retirez le nom, l'adresse, le téléphone, l'e-mail, la photo et la date de naissance.

**Scénario.** Camille Exemple est un personnage fictif. Camille souhaite répondre à une offre de coordination de formation.

## Étape 1. Lire l'offre et le CV

Ouvrez `offre_fictive.txt` et `cv_original.txt`. L'offre demande Power BI et un anglais courant. Le CV mentionne Excel et un anglais intermédiaire.

## Étape 2. Donner une consigne stricte

```
Voici un CV et une offre. Reformule le CV pour mettre en valeur
les expériences utiles à cette offre.
N'ajoute aucun chiffre, logiciel, diplôme, titre ou niveau de langue.
Si une compétence demandée manque, écris-la dans une liste séparée.
```

Enregistrez la réponse dans un fichier texte.

## Étape 3. Comparer les deux versions

Le fichier `cv_adapte.txt` contient volontairement des erreurs. Lancez :

```
python comparer_cv.py cv_original.txt cv_adapte.txt
```

Résultat de notre essai :

| Ligne | Ajout repéré |
|---|---|
| 2 | Coordinatrice |
| 3 | 120 |
| 4 | Power BI |
| 6 | courant |

## Étape 4. Justifier ou supprimer

Pour chaque ajout, posez une question : « Puis-je le prouver et l'expliquer pendant l'entretien ? » Si la réponse est non, revenez à la version d'origine.

Le programme compare des mots. Il ne comprend pas le sens. Relisez donc aussi les phrases qui n'ont pas été signalées.

## Étape 5. Valoriser sans mentir

| Phrase risquée | Phrase honnête |
|---|---|
| Maîtrise de Power BI | Excel, découverte de Power BI en cours |
| Anglais courant | Anglais intermédiaire, en progression |

La deuxième colonne n'est valable que si elle est vraie.

## Étape 6. Relire une dernière fois

Lisez le CV à voix haute. Remplacez les mots que vous n'utiliseriez jamais. Le CV doit vous ressembler.

## Exercice

L'IA transforme « réponse aux questions des participants » en « gestion du service client ». Est-ce acceptable ?

**Correction.** Pas sans vérification. La nouvelle phrase suppose une responsabilité plus large. Gardez la formulation exacte ou précisez le nombre réel de demandes, si vous pouvez le prouver.

## Critères de réussite

- Aucune donnée personnelle n'a été envoyée
- Les quatre ajouts ont été repérés
- Chaque ligne finale peut être expliquée

## Vidéos connexes

- Reel 41, **Retrouver votre style dans un texte assisté par l'IA** (mesurer votre style et guider l'assistant)
- Reel 44, **Bien commencer avec Claude en quatre étapes** (poser les règles avant le premier usage)

**Périmètre du test.** Le programme a été exécuté le 29 décembre 2026 avec un CV fictif. Aucun assistant d'IA n'a été testé.

**Source :** [France Travail, utiliser l'IA dans sa recherche d'emploi](https://www.francetravail.fr/candidat/vos-recherches/bien-vous-organiser/comment-utiliser-l%27ia-pour-optim.html).
