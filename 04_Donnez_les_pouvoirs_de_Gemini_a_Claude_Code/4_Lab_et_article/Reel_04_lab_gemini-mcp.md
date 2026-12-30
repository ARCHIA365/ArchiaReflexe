# Lab 4 : relier Gemini à Claude Code avec MCP

À la fin de ce lab, vous saurez ajouter un connecteur MCP à Claude Code, choisir un modèle encore disponible et interroger une vidéo publique.

**Durée :** 30 minutes. **Niveau :** intermédiaire. **Prérequis :** Claude Code connecté à votre compte, Node.js 18 ou plus, un compte Google.

**Scénario.** ARCHIALEARN veut retrouver un passage précis dans une conférence publiée sur YouTube. Choisissez une vidéo publique, sans donnée confidentielle.

## Étape 1. Créer une clé dédiée

1. Ouvrez [Google AI Studio](https://aistudio.google.com/apikey).
2. Créez une clé dans un projet réservé à ce lab.
3. Conservez-la dans un gestionnaire de mots de passe.

Ne placez jamais la clé dans un document, une capture d'écran ou un dépôt Git.

## Étape 2. Ajouter le connecteur

Sous Windows, dans PowerShell :

```
claude mcp add gemini -s user -e GEMINI_API_KEY=VOTRE_CLE -e GEMINI_PRO_MODEL=gemini-3.8-flash -e GEMINI_FLASH_MODEL=gemini-3.8-flash -- cmd /c npx -y @rlabs-inc/gemini-mcp
```

Sous macOS ou Linux :

```
claude mcp add gemini -s user -e GEMINI_API_KEY=VOTRE_CLE -e GEMINI_PRO_MODEL=gemini-3.8-flash -e GEMINI_FLASH_MODEL=gemini-3.8-flash -- npx -y @rlabs-inc/gemini-mcp
```

Remplacez `VOTRE_CLE` par votre clé. Elle est enregistrée dans le fichier `.claude.json` de votre profil : protégez l'accès à votre session.

**Pourquoi préciser le modèle ?** La version 0.8.1 du connecteur utilise par défaut `gemini-3-pro-preview` pour les vidéos. Google indique que ce modèle a été arrêté le 9 mars 2026. Vérifiez le nom actuel dans la [liste officielle](https://ai.google.dev/gemini-api/docs/deprecations) avant de commencer.

## Étape 3. Vérifier la connexion

```
claude mcp list
```

Le connecteur interroge Gemini dès son démarrage. Si la clé est absente, il s'arrête avec un message d'erreur.

## Étape 4. Interroger une vidéo

Lancez `claude`, puis saisissez :

```
Utilise l'outil gemini-youtube sur cette vidéo publique : ADRESSE_DE_LA_VIDEO
Question : à quel moment l'intervenant parle-t-il de sécurité ?
Donne le minutage et un résumé en deux phrases.
```

Claude Code demande votre autorisation avant d'utiliser l'outil. Lisez les paramètres envoyés, puis acceptez.

## Étape 5. Limiter la durée analysée

```
Utilise gemini-youtube sur la même vidéo, de 10m00s à 15m00s.
Quels sont les trois arguments présentés ?
```

## Étape 6. Vérifier la réponse

1. Ouvrez la vidéo au minutage indiqué.
2. Comparez la réponse et les propos de l'intervenant.
3. Notez les écarts.

| Question | Minutage annoncé | Exact ? | Remarque |
|---|---|---|---|
| Passage sur la sécurité | À compléter | À compléter | À compléter |
| Premier argument | À compléter | À compléter | À compléter |

## Étape 7. Retirer le connecteur

```
claude mcp remove gemini -s user
```

Supprimez aussi la clé dans Google AI Studio si vous n'en avez plus besoin.

## Exercice

Listez les données que votre question transmet à Google. Que changeriez-vous pour une réunion interne ?

**Correction.** La question, l'adresse de la vidéo et l'extrait analysé sont transmis. Une réunion interne ne doit pas être publiée pour être analysée. Il faut un service validé par votre organisation.

## Critères de réussite

- La clé n'apparaît dans aucun fichier partagé
- Le modèle indiqué est encore disponible
- Le minutage a été vérifié dans la vidéo
- Le connecteur est retiré après le lab

## Dépannage

| Symptôme | Cause probable | Action |
|---|---|---|
| Connexion fermée | Clé refusée ou réseau filtré | Vérifier la clé et l'accès à l'API Google |
| Modèle introuvable | Modèle retiré | Remplacer `gemini-3.8-flash` par un modèle actuel |
| Vidéo refusée | Vidéo privée ou non répertoriée | Utiliser une vidéo publique |
| Erreur 429 | Limite d'usage atteinte | Attendre ou vérifier votre quota |

À savoir : la documentation du dépôt décrit le réglage `GEMINI_TOOL_PRESET` pour réduire le nombre d'outils. Il est absent de la version 0.8.1 publiée. Les 37 outils sont donc chargés.

## Vidéos connexes

- Reel 33, **Quatre connecteurs pour votre assistant, et leurs droits** (donner le droit minimal à chaque connecteur)
- Reel 20, **Les nouveautés Claude à retenir** (choisir une nouveauté selon le besoin)

**Périmètre du test.** L'ajout du connecteur et la liste des outils ont été testés sous Linux le 29 décembre 2026, avec une clé fictive et une réponse Google simulée. Les étapes 4 et 5 demandent une vraie clé et n'ont pas été exécutées. La commande Windows n'a pas été testée.

**Sources :** [dépôt officiel gemini-mcp](https://github.com/RLabs-Inc/gemini-mcp), licence MIT ; [analyse de vidéos avec Gemini](https://ai.google.dev/gemini-api/docs/video-understanding).
