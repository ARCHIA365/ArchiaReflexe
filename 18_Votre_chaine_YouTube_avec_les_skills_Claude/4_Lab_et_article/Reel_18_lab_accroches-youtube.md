# Lab 18 : comparer cinq accroches avec un assistant

À la fin de ce lab, vous saurez produire cinq accroches avec un pack de skills et choisir la meilleure avec vos propres critères.

**Durée :** 40 minutes. **Niveau :** débutant. **Prérequis :** Claude Code et Git.

**Scénario.** ARCHIFRIDAYS prépare une vidéo sur la lecture des factures scannées. L'équipe hésite entre plusieurs premières phrases.

## Étape 1. Lire avant d'installer

Ouvrez le [dépôt YouTube Agent Skill](https://github.com/Jakeschincariol/youtube-agent-skill). Il contient onze skills sous licence MIT. Selon son auteur, aucun ne publie de vidéo à votre place. Contrôlez le contenu avec la méthode du lab 11.

## Étape 2. Installer dans un projet de test

```
git clone https://github.com/Jakeschincariol/youtube-agent-skill.git
mkdir -p test-youtube/.claude/skills
cp -r youtube-agent-skill/skills/yt-script test-youtube/.claude/skills/
```

Sous Windows, copiez le dossier `yt-script` avec l'Explorateur. L'installation reste limitée à ce projet.

## Étape 3. Décrire votre ton

Remplissez le modèle `templates/voice.md` : public, vocabulaire, phrases à éviter. Trois lignes précises suffisent pour commencer.

## Étape 4. Demander cinq accroches

Ouvrez Claude Code dans le dossier `test-youtube`, puis saisissez :

```
/yt-script Propose cinq accroches en français pour une vidéo sur la lecture
des factures scannées. N'invente aucun chiffre. Utilise le vouvoiement.
```

## Étape 5. Noter avec votre grille

Ouvrez `grille_accroches.csv`. Notez chaque accroche de 0 à 2 sur quatre critères : claire, tenue par la vidéo, concrète et fidèle à votre ton.

Le pack contient aussi un outil de notation, `hookscore.py`. Son code recherche des mots anglais comme « you », « why » ou « before ». Sa note n'est donc pas adaptée à une phrase française. Son auteur précise qu'une bonne note ne garantit pas le succès.

## Étape 6. Décider à deux

Faites lire les deux meilleures accroches à une personne qui ne connaît pas le sujet. Demandez-lui ce qu'elle attend de la vidéo. Si sa réponse ne correspond pas au contenu, changez l'accroche.

## Exercice

L'assistant propose : « 90 % des factures contiennent une erreur. » Que faites-vous ?

**Correction.** Supprimez cette phrase, sauf si vous possédez une source fiable. Une accroche ne justifie pas un chiffre inventé.

## Critères de réussite

- Les cinq accroches sont notées avec la même grille
- Aucun chiffre sans source
- La décision finale est prise par une personne

## Vidéos connexes

- Reel 41, **Retrouver votre style dans un texte assisté par l'IA** (mesurer votre style et guider l'assistant)
- Reel 17, **Monter une vidéo sans logiciel de montage** (décrire une vidéo dans un tableau)

**Périmètre du test.** Le dépôt et le code de notation ont été lus le 29 décembre 2026. Les skills n'ont pas été exécutés.

**Source :** [dépôt YouTube Agent Skill](https://github.com/Jakeschincariol/youtube-agent-skill).
