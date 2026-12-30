# Lab 31 : observer les échanges de votre propre site

À la fin de ce lab, vous saurez demander une autorisation, lister les appels d'un site et masquer les secrets.

**Durée :** 45 minutes. **Niveau :** intermédiaire. **Prérequis :** Un navigateur et Python 3.10 ou une version plus récente.

**Règle du lab.** Utilisez un site qui vous appartient ou une autorisation écrite. Ne partagez jamais un fichier HAR.

**Scénario.** ARCHIALEARN veut automatiser la lecture de son propre catalogue de formations.

## Étape 1. Préparer le poste

Placez les fichiers du lab dans un dossier, puis ouvrez un terminal dans ce dossier. Vérifiez que Python répond avec `python --version`. Sur macOS ou Linux, la commande peut être `python3`. Aucune bibliothèque supplémentaire n'est nécessaire.

## Étape 2. Répondre à la fiche d'autorisation

Ouvrez `autorisation.csv`. Si une API officielle existe, utilisez-la et arrêtez le lab ici.

## Étape 3. Enregistrer les échanges

Sur votre site, ouvrez les outils de développement du navigateur avec F12. Choisissez l'onglet Réseau, rechargez la page, puis exportez un fichier HAR. Vous pouvez aussi utiliser `capture_fictive.har`.

## Étape 4. Lister les appels

```
python inventaire_har.py capture_fictive.har
```

Résultat de notre essai :

```
GET    site-fictif.test/api/formations
GET    site-fictif.test/api/formations/{id}  [secret masqué : cookie]
POST   site-fictif.test/api/inscriptions  [secret masqué : authorization]
3 appel(s) distinct(s), 3 donnée(s) sensible(s). Ne partagez jamais le fichier HAR.
```

Le programme remplace les numéros par `{id}` et n'affiche jamais la valeur d'un secret.

## Étape 5. Supprimer la capture

Supprimez le fichier HAR après l'analyse. S'il a été partagé, déconnectez les sessions du compte et changez les clés concernées.

## Étape 6. Écrire une demande d'accès

Précisez le but, les données, la fréquence et la durée. Proposez une limite, par exemple un appel par heure.

## Exercice

Un site public ne demande aucun mot de passe. Pouvez-vous lire toutes ses pages chaque minute ?

**Correction.** Pas automatiquement. Les conditions du site, le droit des bases de données, les données personnelles et la charge créée doivent être examinés.

## Critères de réussite

- Les conditions ont été lues et datées
- Aucune valeur secrète n'est affichée
- Le fichier HAR a été supprimé

## Vidéos connexes

- Reel 14, **Skills « presque illégaux » : les bons réflexes** (évaluer le risque avant l'outil)
- Reel 5, **Votre agent n'a pas besoin de Chrome** (lire le web sans obéir aux pages)

**Périmètre du test.** Les programmes ont été exécutés sous Linux le 30 décembre 2026 avec les fichiers fictifs fournis. Reverse API Engineer a été lu, mais n'a pas été installé. La capture est fictive.

**Sources :** [dépôt Reverse API Engineer](https://github.com/kalil0321/reverse-api-engineer).
