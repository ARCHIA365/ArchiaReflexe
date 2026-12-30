# Lab 9 : observer un agent de code modulaire

À la fin de ce lab, vous saurez lancer DeepSeek Harness, brancher un modèle local, limiter ses droits et repérer les demandes secondaires.

**Durée :** 60 minutes. **Niveau :** intermédiaire. **Prérequis :** Node.js 24.22.3 ou une version 24 plus récente, Python 3 et un ordinateur ou une machine virtuelle de test.

**Précaution.** L'éditeur présente cet outil comme une version préliminaire, sans audit de sécurité. Travaillez dans un dossier de test, sans donnée confidentielle ni mot de passe.

**Scénario.** ARCHIFRIDAYS veut comprendre comment fonctionne un agent avant d'en choisir un pour l'équipe.

## Étape 1. Préparer le dossier de test

Créez un dossier `essai-agent`. Copiez-y le fichier `notes.txt` fourni avec ce lab. Ouvrez un terminal dans ce dossier, puis vérifiez Node.js :

```
node --version
```

## Étape 2. Lancer l'interface

```
npx @deepseek-ai/dsh web
```

L'interface s'ouvre dans votre navigateur, à l'adresse `http://127.0.0.1:3080`. Laissez le terminal ouvert.

## Étape 3. Brancher un modèle local

Installez [Ollama](https://ollama.com), puis téléchargez un modèle capable d'utiliser des outils et adapté à votre machine. Relevez son nom exact :

```
ollama list
```

Dans DeepSeek Harness, ouvrez **Settings**, puis **Models** :

1. Choisissez **Add model provider**, puis **Custom model API**.
2. Saisissez l'identifiant `ollama-local`.
3. Saisissez l'adresse `http://127.0.0.1:11434/v1`.
4. Choisissez le protocole **OpenAI Chat Completions**.
5. Saisissez `local` comme clé, car Ollama n'en vérifie pas la valeur.
6. Ajoutez le nom exact du modèle, puis enregistrez.

## Étape 4. Demander un résumé en lecture seule

1. Ajoutez le dossier `essai-agent` avec **Choose workspace**, puis sélectionnez-le.
2. Sélectionnez votre modèle local.
3. Dans la zone de saisie, remplacez **Workspace Write** par le mode de lecture seule.
4. Envoyez :

```
Résume notes.txt en deux phrases. Ne modifie aucun fichier.
```

Contrôlez la réponse avec le contenu du fichier.

## Étape 5. Observer les demandes envoyées

Cette étape utilise un faux modèle, fourni avec le lab. Il répond toujours la même phrase et affiche ce qu'il reçoit.

Fermez Ollama, puis lancez dans un second terminal :

```
python fournisseur_factice.py LOCAL 11434
```

Copiez le fichier `cordis.patch.yml` fourni dans le dossier `essai-agent`. Il indique à l'agent d'utiliser ce faux modèle.

Dans un troisième terminal, ouvrez le dossier `essai-agent`. Sous Windows, dans PowerShell :

```
$env:CLE_LOCALE = "local"
npx @deepseek-ai/dsh --profile headless --patch ./cordis.patch.yml --permission-mode read-only "Résume notes.txt"
```

Sous macOS ou Linux :

```
export CLE_LOCALE=local
npx @deepseek-ai/dsh --profile headless --patch ./cordis.patch.yml --permission-mode read-only "Résume notes.txt"
```

Regardez le second terminal. Vous avez posé une question, mais le modèle a reçu deux demandes. La seconde contient cette phrase :

```
Generate the session title from this JSON array of human messages
```

L'outil crée ainsi le titre de la conversation, à partir de votre message.

## Étape 6. Vérifier où partent les tâches secondaires

Ouvrez **Settings**, **Models**, puis **Auxiliary models**. En mode automatique, l'outil cherche d'abord un modèle DeepSeek. S'il n'en trouve pas, il utilise le modèle principal.

Si vous avez enregistré une clé DeepSeek, deux réglages sont donc à contrôler :

- le modèle utilisé pour les titres
- l'envoi du journal de session, dans **Settings**, **General**, **Data management**

L'envoi du journal est activé par défaut pour les demandes adressées au service officiel de DeepSeek. Désactivez-le si votre politique l'exige.

## Étape 7. Lister les modules

```
npx @deepseek-ai/dsh --profile web --dump-config
```

Repérez dans la liste : `permission`, `sandbox`, `session-title`, `auxiliary-model` et `tool-fs`. Chaque ligne correspond à un module.

## Exercice

Vous utilisez un modèle local et vous avez aussi enregistré une clé DeepSeek. Peut-on écrire dans le registre des traitements : « aucune donnée ne sort du poste » ?

**Correction.** Non, pas sans vérification. Les titres peuvent être créés par le service en ligne, à partir de vos messages. Il faut imposer le modèle local aux tâches secondaires, ou retirer la clé, puis contrôler les demandes envoyées.

## Critères de réussite

- L'agent a résumé le fichier sans le modifier
- La seconde demande a été repérée
- Le réglage des tâches secondaires a été vérifié
- Cinq modules ont été retrouvés dans la liste

## Dépannage

| Symptôme | Cause probable | Action |
|---|---|---|
| Version de Node.js refusée | Version trop ancienne | Installer une version 24 récente |
| Le modèle n'apparaît pas | Nom ou adresse incorrects | Comparer avec `ollama list` |
| Port 11434 occupé | Ollama est encore lancé | Quitter Ollama avant l'étape 5 |
| L'agent ne lit pas le fichier | Modèle sans prise en charge des outils | Choisir un autre modèle |

## Vidéos connexes

- Reel 10, **Changer de modèle sans changer d'outil** (garder la liberté de changer de fournisseur)
- Reel 26, **Une équipe de 72 agents : utile ou trop ?** (choisir les agents selon la tâche)

**Périmètre du test.** Le 29 décembre 2026, sous Linux, nous avons testé la version 0.4.0-rc.2 : lancement de l'interface, branchement du faux modèle, demande en ligne de commande, deux demandes reçues et liste des modules. Les étapes 3 et 4 avec Ollama n'ont pas été exécutées. Les réglages de l'étape 6 proviennent de la documentation officielle.

**Sources :** [dépôt officiel DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness), licence MIT, et sa [notice de sécurité](https://github.com/deepseek-ai/deepseek-harness/blob/main/SAFETY.md).
