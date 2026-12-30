# Lab 8 : utiliser un modèle plus grand que la mémoire

À la fin de ce lab, vous saurez expliquer le rôle de chaque mémoire, installer Magnitude, lire l'emplacement d'un modèle et mesurer son temps de réponse.

**Durée :** 60 à 90 minutes, téléchargement compris. **Niveau :** intermédiaire. **Prérequis :** Python 3 et un ordinateur sous Windows, macOS ou Linux. Un disque NVMe et plusieurs dizaines de Go libres sont conseillés.

**Scénario.** ARCHIALEARN veut résumer des supports de cours sur ses propres postes. Le modèle souhaité est plus grand que la mémoire disponible.

## Étape 1. Estimer avant d'installer

Le programme `paliers.py` est fourni avec ce lab. Il estime le temps de lecture des données pour produire un fragment de texte.

```
python paliers.py 60 5 50 5
```

Les valeurs représentent, dans l'ordre : un modèle de 60 Go, 5 % du modèle utilisé à chaque fragment, une mémoire vive à 50 Go par seconde et un disque à 5 Go par seconde.

| Part des données déjà en mémoire vive | Temps de lecture |
|---|---|
| 0 % | 0,60 s |
| 50 % | 0,33 s |
| 80 % | 0,17 s |
| 95 % | 0,09 s |
| 100 % | 0,06 s |

Le calcul ignore le préchargement et le temps de calcul. Il montre un principe : moins le modèle lit le disque, plus il répond vite.

## Étape 2. Mesurer votre disque

Sous Windows, ouvrez un terminal en tant qu'administrateur :

```
winsat disk -drive c -seq -read
```

Relevez le débit en Mo par seconde. Divisez par 1 000 pour obtenir des Go par seconde, puis relancez l'étape 1 avec votre valeur.

## Étape 3. Installer Magnitude

1. Ouvrez la [page officielle de téléchargement](https://magnitude.dev/download).
2. Choisissez la version adaptée à votre système.
3. Lancez l'installation, puis ouvrez l'application.

Au premier démarrage, Magnitude analyse votre machine et recommande des modèles.

## Étape 4. Lire l'analyse de la machine

Dans l'application, ouvrez **Settings**, **General**, puis **Your machine**. Dans un nouveau terminal, vous pouvez aussi saisir :

```
magnitude hardware
magnitude models recommend
```

Notez la mémoire de la carte graphique et la mémoire vive détectées.

## Étape 5. Réserver de la mémoire

Gardez de la place pour vos autres applications :

```
magnitude memory set --ram-reserve 8G
magnitude memory show
```

Adaptez la valeur. Pour revenir au réglage automatique :

```
magnitude memory reset
```

## Étape 6. Choisir deux modèles

Choisissez dans les recommandations :

- le modèle A, qui tient entièrement en mémoire
- le modèle B, dont une partie est lue depuis la mémoire vive ou le disque

Avant de télécharger, affichez l'emplacement prévu :

```
magnitude models show IDENTIFIANT_DU_MODELE
```

Vérifiez aussi la taille et la licence. Téléchargez ensuite chaque modèle :

```
magnitude models pull IDENTIFIANT_DU_MODELE
```

Si aucune recommandation ne correspond au modèle B, réalisez la suite avec le modèle A.

## Étape 7. Comparer sur la même demande

Dans l'écran **Chat**, posez exactement la même question aux deux modèles. Répétez trois fois, car la première réponse comprend le chargement.

```
Résume ce texte en cinq points : [collez un texte sans donnée confidentielle]
```

| Mesure | Modèle A | Modèle B |
|---|---|---|
| Emplacement annoncé | À compléter | À compléter |
| Début de la réponse, 2e essai | À compléter | À compléter |
| Fin de la réponse, 2e essai | À compléter | À compléter |
| Fin de la réponse, 3e essai | À compléter | À compléter |
| Qualité, sur 2 | À compléter | À compléter |

## Étape 8. Libérer l'espace

```
magnitude models list
magnitude models rm IDENTIFIANT_DU_MODELE
```

La seconde commande supprime un modèle téléchargé par Magnitude. Vérifiez l'identifiant avant de la lancer.

## Exercice

Un modèle classique de 60 Go n'est pas composé d'experts. Votre poste dispose de 32 Go de mémoire. Le disque peut-il prendre le relais avec cette méthode ?

**Correction.** Non. La méthode repose sur le fait qu'une petite partie du modèle travaille à chaque instant. Un modèle classique utilise l'ensemble de ses paramètres. Choisissez une version plus compacte ou un modèle plus petit.

## Critères de réussite

- L'effet du disque sur le temps de lecture a été estimé
- Une réserve de mémoire a été fixée
- L'emplacement de chaque modèle a été relevé avant le téléchargement
- Les deux modèles ont reçu la même question

## Dépannage

| Symptôme | Cause probable | Action |
|---|---|---|
| Commande `magnitude` introuvable | Terminal ouvert avant l'installation | Ouvrir un nouveau terminal |
| Mention « Doesn't fit » | Modèle trop grand pour la machine | Choisir un modèle recommandé |
| Carte graphique non détectée | Pilote ancien ou carte non prise en charge | Mettre le pilote à jour, puis relancer |
| Première réponse très lente | Chargement du modèle | Mesurer à partir du deuxième essai |

## Vidéos connexes

- Reel 7, **Un modèle 27B dans moins de 6 Go** (comprendre la compression d'un modèle)
- Reel 1, **Quelle IA votre PC peut-il faire tourner ?** (mesurer votre machine avant de télécharger un modèle)

**Périmètre du test.** Le programme `paliers.py` a été exécuté le 29 décembre 2026. Magnitude n'a pas été exécuté pendant la préparation : l'application et ses modèles n'étaient pas téléchargeables depuis notre environnement. Les commandes proviennent de sa documentation officielle à cette date.

**Sources :** [dépôt officiel Magnitude](https://github.com/magnitudedev/magnitude), licence Apache 2.0, et [documentation](https://docs.magnitude.dev).
