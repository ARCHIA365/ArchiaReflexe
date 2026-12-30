# Lab 29 : vérifier qu'une IA reste sur votre appareil

À la fin de ce lab, vous saurez installer un modèle local et vérifier que vos questions ne sortent pas du poste.

**Durée :** 60 minutes. **Niveau :** débutant. **Prérequis :** un ordinateur ou un téléphone récent, LM Studio ou PocketPal, et Python 3.10 pour l'étape 5.

**Règle du lab.** Utilisez uniquement des questions fictives jusqu'à la fin des contrôles.

**Scénario.** ARCHIALEARN veut résumer des notes internes sans les envoyer à un service extérieur.

## Étape 1. Choisir l'application

Sur ordinateur, installez [LM Studio](https://lmstudio.ai/). Sur téléphone, installez [PocketPal](https://github.com/a-ghorbani/pocketpal-ai) depuis le magasin officiel.

## Étape 2. Télécharger un petit modèle

Choisissez un modèle recommandé pour votre mémoire. Notez son nom, sa taille et sa licence. Cette étape demande Internet.

## Étape 3. Passer hors connexion

Activez le mode avion. Envoyez : « Résume en deux phrases : la réunion ARCHIALEARN est reportée à jeudi. » La réponse doit arriver.

## Étape 4. Contrôler les options

Ouvrez `controle_hors_ligne.csv` et répondez aux cinq questions. Recherchez les fonctions qui utilisent un serveur distant ou une recherche web.

## Étape 5. Vérifier l'adresse du serveur

Dans LM Studio, démarrez le serveur local, puis lancez :

```
python verifier_local.py http://127.0.0.1:1234/v1
```

Résultat de notre essai avec un service fictif :

```
Adresse locale confirmée. Modèle : modele-fictif
Réponse : prêt.
```

Avec une adresse extérieure, le programme s'arrête avant l'envoi :

```
REFUS : 93.184.215.14 n'est pas votre poste. Aucune question n'a été envoyée.
```

## Étape 6. Protéger l'appareil

Activez le verrouillage automatique et le chiffrement du disque. Supprimez les conversations qui ne sont plus utiles.

## Exercice

L'assistant répond en mode avion. Pouvez-vous affirmer qu'il n'envoie jamais rien ?

**Correction.** Non. Il peut envoyer des informations lorsque la connexion revient, si une option le permet. Contrôlez les réglages et, en entreprise, demandez une analyse du trafic réseau.

## Critères de réussite

- Le modèle répond en mode avion
- Le programme refuse une adresse extérieure
- La licence et les options sont notées

## Vidéos connexes

- Reel 1, **Quelle IA votre PC peut-il faire tourner ?** (mesurer votre machine avant de télécharger un modèle)
- Reel 7, **Un modèle 27B dans moins de 6 Go** (comprendre la compression d'un modèle)

**Périmètre du test.** Le programme de l'étape 5 a été testé sous Linux le 30 décembre 2026 avec un service fictif. LM Studio et PocketPal n'ont pas été installés pendant la préparation.

**Sources :** [LM Studio hors connexion](https://lmstudio.ai/docs/offline) et [dépôt PocketPal](https://github.com/a-ghorbani/pocketpal-ai).
