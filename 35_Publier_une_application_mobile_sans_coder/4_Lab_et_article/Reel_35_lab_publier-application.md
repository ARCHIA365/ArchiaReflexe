# Lab 35 : contrôler une application mobile avant sa publication

À la fin de ce lab, vous saurez repérer les secrets, les autorisations et les informations manquantes.

**Durée :** 50 minutes. **Niveau :** intermédiaire. **Prérequis :** Python 3.10 ou une version plus récente.

**Règle du lab.** Utilisez l'application fictive. Si une vraie clé a été publiée, il faut la révoquer : la supprimer du code ne suffit pas.

**Scénario.** ARCHIALEARN prépare Archi Quiz, une application créée avec l'aide d'une IA.

## Étape 1. Préparer le poste

Placez les fichiers du lab dans un dossier, puis ouvrez un terminal dans ce dossier. Vérifiez que Python répond avec `python --version`. Sur macOS ou Linux, la commande peut être `python3`. Aucune bibliothèque supplémentaire n'est nécessaire.

## Étape 2. Lancer le contrôle

```
python avant_publication.py application_fictive
```

Résultat de notre essai :

```
À corriger : identifiant iOS absent ou encore en exemple
À corriger : NSCameraUsageDescription : explication trop courte pour l'utilisateur
À corriger : secret possible dans App.js, ligne 1
À corriger : lien vers la politique de confidentialité introuvable
À corriger : création de compte sans suppression de compte
5 point(s) à corriger avant l'envoi.
```

## Étape 3. Corriger les autorisations

Dans `app.json`, remplacez l'explication de la caméra par une phrase utile : « La caméra sert à photographier votre badge de participant. » Si la caméra est inutile, retirez l'autorisation.

## Étape 4. Retirer le secret

Une clé placée dans une application mobile peut être extraite. Déplacez l'appel vers un serveur que vous contrôlez.

## Étape 5. Ajouter les informations manquantes

Créez une fonction `supprimerCompte`, une adresse vers la politique de confidentialité, par exemple `https://votre-site/confidentialite`, et un identifiant qui correspond à votre organisation. Relancez ensuite le contrôle.

## Étape 6. Faire tester

Demandez à une personne qui ne connaît pas l'application de créer un compte, de terminer un quiz et de supprimer son compte. Notez chaque hésitation.

## Étape 7. Préparer l'envoi

Suivez la documentation d'Expo, puis relisez les règles d'Apple et de Google à la date de votre envoi.

## Exercice

Votre application ne crée pas de compte. Devez-vous prévoir une suppression de compte ?

**Correction.** La règle Apple citée concerne les applications qui permettent d'en créer un. Vous devez tout de même expliquer quelles données sont traitées.

## Critères de réussite

- Les cinq points sont corrigés
- Aucun secret ne reste dans l'application
- Une personne extérieure a terminé le test

## Vidéos connexes

- Reel 15, **Votre générateur vidéo sur mesure** (fixer un budget avant de générer)
- Reel 3, **Faites réfléchir Claude Code avant qu'il code** (valider la conception avant le code)

**Périmètre du test.** Les programmes ont été exécutés sous Linux le 30 décembre 2026 avec les fichiers fictifs fournis. Aucune application n'a été envoyée à Apple ou à Google. Le contrôle ne couvre pas toutes leurs règles.

**Sources :** [règles d'examen d'Apple](https://developer.apple.com/app-store/review/guidelines/) et [documentation d'Expo](https://docs.expo.dev/distribution/app-stores/).
