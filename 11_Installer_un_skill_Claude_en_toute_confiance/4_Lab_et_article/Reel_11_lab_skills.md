# Lab 11 : installer un skill Claude en toute confiance

À la fin de ce lab, vous saurez lire un skill, repérer les points sensibles, installer une version précise et tenir un registre.

**Durée :** 45 minutes. **Niveau :** débutant. **Prérequis :** Git, Python 3, Node.js et Claude Code dans un environnement de test.

**Scénario.** ARCHIALEARN veut autoriser trois skills pour son équipe : Grill Me, Agent Browser et Humanizer.

## Étape 1. Télécharger sans installer

Créez un dossier `controle-skills`, puis ouvrez un terminal dans ce dossier :

```
git clone https://github.com/mattpocock/skills.git
git clone https://github.com/vercel-labs/agent-browser.git
git clone https://github.com/blader/humanizer.git
```

Un téléchargement avec Git copie les fichiers. Il n'ajoute pas le skill à votre assistant.

## Étape 2. S'entraîner sur un skill piégé

Copiez `auditer_skill.py` et le dossier `skill_piege` dans `controle-skills`. Lancez :

```
python auditer_skill.py skill_piege
```

Le programme signale trois points sur la même ligne : une donnée sensible, une consigne de discrétion et un texte caché. Ouvrez `SKILL.md` avec un éditeur de texte. Le commentaire est invisible dans un aperçu mis en forme, mais l'assistant peut le lire.

Ne donnez pas ce skill à votre assistant. Il sert uniquement à l'exercice.

## Étape 3. Contrôler les trois skills

```
python auditer_skill.py skills/skills/productivity/grill-me
python auditer_skill.py skills/skills/productivity/grilling
python auditer_skill.py agent-browser/skills/agent-browser
python auditer_skill.py humanizer/skills/humanizer
```

Résultats de notre contrôle du 29 décembre 2026 :

| Skill | Points signalés | Lecture humaine |
|---|---|---|
| Grill Me | 1 | Il appelle un second skill, `grilling`, à lire aussi |
| Agent Browser | 19 | Il charge ses consignes depuis un programme à installer |
| Humanizer | 1 | Fausse alerte : le mot `tokens` est dans un exemple |

Le nombre de points ne mesure pas le danger. Il indique seulement ce qu'il faut lire.

## Étape 4. Lire ce que le programme ne comprend pas

Pour chaque skill, répondez à quatre questions :

1. Que demande-t-il à l'assistant de faire ?
2. Quels fichiers, programmes ou sites utilise-t-il ?
3. Toutes ses consignes sont-elles dans le dossier ?
4. Convient-il à votre besoin ?

La quatrième question compte aussi. Humanizer indique qu'il réécrit des textes en anglais. Son intérêt pour un texte français reste à évaluer.

## Étape 5. Relever la version exacte

Dans chaque dépôt, affichez l'identifiant de la version contrôlée :

```
git -C skills rev-parse HEAD
```

Copiez cet identifiant complet dans le registre de l'étape 7.

## Étape 6. Installer la version contrôlée

Remplacez `IDENTIFIANT` par la valeur relevée :

```
npx skills@1.10.1 add https://github.com/mattpocock/skills/tree/IDENTIFIANT/skills/productivity/grill-me --copy
npx skills@1.10.1 add https://github.com/mattpocock/skills/tree/IDENTIFIANT/skills/productivity/grilling --copy
```

Vérifiez ensuite que l'identifiant enregistré dans `skills-lock.json` est le bon. Testez dans un dossier sans donnée sensible :

```
/grill-me Je veux organiser un atelier de deux heures sur l'IA.
```

## Étape 7. Remplir le registre

| Champ | Exemple pour Grill Me |
|---|---|
| Origine | github.com/mattpocock/skills |
| Version | Identifiant complet relevé à l'étape 5 |
| Usage autorisé | Préparer une décision |
| Droits | Aucun droit demandé dans le fichier |
| Dépendance | Skill `grilling` |
| Relecteur et date | À compléter |
| Prochaine revue | À chaque mise à jour |

## Exercice

Un skill obtient zéro point signalé. Peut-on l'installer sans le lire ?

**Correction.** Non. Le programme cherche quelques mots connus. Une consigne dangereuse peut être écrite autrement. La lecture humaine reste nécessaire.

## Critères de réussite

- Le texte caché du skill piégé a été trouvé
- Le second skill appelé par Grill Me a été contrôlé
- La version installée correspond à la version lue
- Le registre est complet

## Dépannage

| Symptôme | Cause probable | Action |
|---|---|---|
| Dossier introuvable | Dépôt réorganisé depuis ce lab | Rechercher le fichier `SKILL.md` |
| Résultats différents | Version plus récente | Lire les nouvelles lignes |
| Skill absent de Claude Code | Session déjà ouverte | Ouvrir une nouvelle session |

## Vidéos connexes

- Reel 27, **Transformer un livre ou une vidéo en skill** (garder la méthode sans recopier le texte)
- Reel 14, **Skills « presque illégaux » : les bons réflexes** (évaluer le risque avant l'outil)

**Périmètre du test.** Les étapes 1 à 3 ont été réalisées sous Linux le 29 décembre 2026, par simple lecture des fichiers. L'installation et l'utilisation des skills n'ont pas été testées.

**Sources :** [mattpocock/skills](https://github.com/mattpocock/skills), [agent-browser](https://github.com/vercel-labs/agent-browser) et [humanizer](https://github.com/blader/humanizer).
