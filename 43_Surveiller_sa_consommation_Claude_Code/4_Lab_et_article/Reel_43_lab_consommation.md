# Lab 43 : afficher la consommation de Claude Code

À la fin de ce lab, vous saurez installer une barre d'état et fixer un seuil d'alerte.

**Durée :** 30 minutes. **Niveau :** intermédiaire. **Prérequis :** Claude Code et Python 3.10 ou une version plus récente.

**Règle du lab.** Lisez le programme avant de l'installer : Claude Code l'exécute sur votre poste.

**Scénario.** ARCHIA365 veut éviter les interruptions pendant les longues sessions.

## Étape 1. Préparer le poste

Placez les fichiers du lab dans un dossier, puis ouvrez un terminal dans ce dossier. Vérifiez que Python répond avec `python --version`. Sur macOS ou Linux, la commande peut être `python3`. Aucune bibliothèque supplémentaire n'est nécessaire.

## Étape 2. Tester avec une session fictive

Sous Windows :

```
Get-Content session_fictive.json | python barre_etat.py
```

Sous macOS ou Linux :

```
python3 barre_etat.py < session_fictive.json
```

Résultat de notre essai :

```
Modèle de test | contexte 76 % À RÉDUIRE | coût estimé 0.42 $ | limite 5 h 31 %
```

## Étape 3. Copier le programme

Placez `barre_etat.py` dans le dossier `.claude` de votre répertoire personnel.

## Étape 4. Régler Claude Code

Ouvrez `settings.json` dans ce même dossier. Faites une copie de sauvegarde, puis ajoutez le contenu de `reglage.json` sans supprimer vos autres réglages. Sous Windows, si la commande n'est pas trouvée, écrivez le chemin complet avec des barres obliques, par exemple `python C:/Users/VotreNom/.claude/barre_etat.py`.

## Étape 5. Lire la barre

Ouvrez une session. Certaines valeurs apparaissent après la première réponse. Les limites d'utilisation dépendent de votre abonnement.

## Étape 6. Fixer un seuil

Le programme affiche « À RÉDUIRE » à partir de 70 % de contexte. Modifiez cette valeur, puis notez les tâches qui la dépassent.

## Exercice

La barre affiche un coût estimé de 2 $. Votre facture sera-t-elle de 2 $ ?

**Correction.** Pas forcément. La documentation présente cette valeur comme une estimation. Vérifiez votre page de facturation.

## Critères de réussite

- La barre fonctionne avec la session fictive
- Les autres réglages sont conservés
- Un seuil est noté

## Vidéos connexes

- Reel 15, **Votre générateur vidéo sur mesure** (fixer un budget avant de générer)
- Reel 16, **14 outils IA payants, 14 alternatives** (comparer le coût total sur un an)

**Périmètre du test.** Les programmes ont été exécutés sous Linux le 30 décembre 2026 avec les fichiers fictifs fournis. La barre n'a pas été installée dans une vraie session Claude Code. La commande Windows n'a pas été testée.

**Sources :** [documentation officielle de la barre d'état](https://code.claude.com/docs/en/statusline).
