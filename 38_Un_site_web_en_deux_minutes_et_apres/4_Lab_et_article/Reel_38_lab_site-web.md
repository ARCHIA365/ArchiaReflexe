# Lab 38 : contrôler une page web créée par une IA

À la fin de ce lab, vous saurez repérer les oublis d'une page avant de la publier.

**Durée :** 35 minutes. **Niveau :** débutant. **Prérequis :** Un navigateur et Python 3.10 ou une version plus récente.

**Règle du lab.** Contrôlez une page qui vous appartient.

**Scénario.** Une IA a créé une page pour l'atelier ARCHIFRIDAYS. L'équipe la vérifie avant la mise en ligne.

## Étape 1. Préparer le poste

Placez les fichiers du lab dans un dossier, puis ouvrez un terminal dans ce dossier. Vérifiez que Python répond avec `python --version`. Sur macOS ou Linux, la commande peut être `python3`. Aucune bibliothèque supplémentaire n'est nécessaire.

## Étape 2. Lancer le contrôle

```
python verifier_page.py page_fictive.html
```

Résultat de notre essai :

```
À vérifier : langue de la page absente
À vérifier : affichage sur téléphone non prévu
À vérifier : image sans texte de remplacement : salle.jpg
À vérifier : champ sans étiquette : email
À vérifier : lien vers les mentions légales introuvable
À vérifier : formulaire sans information sur les données
À vérifier : contenus chargés depuis : animations.exemple.test
7 point(s) à vérifier.
```

## Étape 3. Corriger la page

Ajoutez `lang="fr"`, la balise `viewport`, un texte pour l'image et une étiquette pour le champ. Relancez le contrôle après chaque correction.

## Étape 4. Compléter les informations

Ajoutez les mentions légales et expliquez l'usage de l'adresse électronique. Pour un site professionnel en France, les mentions légales sont obligatoires.

## Étape 5. Tester sur un téléphone

Ouvrez la page en mode portrait. Lisez-la sans zoomer, puis parcourez-la avec la touche Tabulation sur un ordinateur.

## Étape 6. Nommer un responsable

Écrivez qui met à jour le site, qui répond aux demandes et à quelle date le contenu sera revu.

## Exercice

Le programme n'affiche plus aucun point. Le site est-il accessible à tous ?

**Correction.** Pas forcément. Le contraste, l'ordre de lecture et la clarté des textes demandent un contrôle humain, si possible avec des personnes concernées.

## Critères de réussite

- Les sept points sont traités
- La page est lisible sur un téléphone
- Un responsable est nommé

## Vidéos connexes

- Reel 3, **Faites réfléchir Claude Code avant qu'il code** (valider la conception avant le code)
- Reel 35, **Publier une application mobile sans coder ?** (contrôler la sécurité avant la publication)

**Périmètre du test.** Les programmes ont été exécutés sous Linux le 30 décembre 2026 avec les fichiers fictifs fournis. Aucun générateur de site n'a été testé.

**Sources :** [Service-Public Entreprendre, mentions obligatoires d'un site](https://entreprendre.service-public.gouv.fr/vosdroits/F37351).
