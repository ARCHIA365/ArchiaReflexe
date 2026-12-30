# Lab 6 : utiliser un GPU Colab depuis Claude Code

À la fin de ce lab, vous saurez relier Claude Code à un carnet Colab, vérifier la carte graphique obtenue, mesurer un calcul et arrêter la session.

**Durée :** 45 minutes. **Niveau :** intermédiaire. **Prérequis :** Claude Code installé sur votre poste, un compte Google, l'outil `uv` et un navigateur.

**Budget.** Fixez un montant maximal avant de commencer. Une carte haut de gamme demande un abonnement ou un crédit payant. Le lab peut se faire avec la carte gratuite proposée par Colab.

**Scénario.** ARCHIFRIDAYS veut savoir si un calcul ponctuel justifie l'achat d'une carte graphique. Utilisez des données fictives.

## Étape 1. Préparer votre poste

```
pip install uv
uvx --version
```

## Étape 2. Ajouter le connecteur

Sous Windows, macOS ou Linux :

```
claude mcp add colab-mcp -s user -- uvx git+https://github.com/googlecolab/colab-mcp
```

Vérifiez l'ajout :

```
claude mcp list
```

Le connecteur demande Python 3.13 ou plus récent. `uvx` peut l'installer s'il manque. Git doit être présent sur votre poste.

## Étape 3. Ouvrir la connexion

Lancez `claude`, puis saisissez :

```
Ouvre la connexion au carnet Colab avec colab-mcp.
```

Un carnet Colab s'ouvre dans votre navigateur. Connectez-vous à votre compte Google et acceptez la connexion dans les 60 secondes. Au départ, un seul outil est disponible. Les outils du carnet apparaissent après la connexion.

## Étape 4. Choisir la machine

Dans Colab, ouvrez le menu « Exécution », puis « Modifier le type d'exécution ». Choisissez la carte graphique adaptée à votre essai.

La carte de 96 Go est la NVIDIA RTX PRO 6000. Colab la nomme G4. Elle n'est visible que si votre abonnement y donne accès et si une machine est disponible.

## Étape 5. Vérifier ce que vous avez obtenu

Demandez à Claude Code :

```
Dans le carnet Colab, ajoute et exécute une cellule contenant : !nvidia-smi
Indique le nom de la carte et sa mémoire.
```

Notez le résultat. Ne supposez jamais que la carte obtenue est celle demandée.

## Étape 6. Lancer un calcul court

```
Ajoute et exécute cette cellule, puis donne-moi la durée affichée.
```

```python
import time
import torch

assert torch.cuda.is_available(), "Aucune carte graphique active"
a = torch.randn(8000, 8000, device="cuda")
torch.cuda.synchronize()
debut = time.perf_counter()
b = a @ a
torch.cuda.synchronize()
print(f"{torch.cuda.get_device_name()} : {time.perf_counter() - debut:.3f} s")
```

## Étape 7. Arrêter la session

1. Dans Colab, ouvrez « Exécution », puis « Déconnecter et supprimer l'environnement d'exécution ».
2. Vérifiez votre solde d'unités de calcul.
3. Retirez le connecteur si vous n'en avez plus besoin :

```
claude mcp remove colab-mcp -s user
```

## Étape 8. Comparer location et achat

Relevez les prix du jour, puis utilisez le programme fourni :

```
python seuil.py PRIX_ACHAT PRIX_LOCATION_PAR_HEURE HEURES_PAR_SEMAINE
```

Exemple avec des montants fictifs, à remplacer par les vôtres :

```
python seuil.py 9000 2 2
```

```
Seuil : 4500 heures de location
Au rythme de 2 h par semaine : 43.3 ans
```

Le programme ignore l'électricité, la maintenance et la revente. Il donne un ordre de grandeur.

## Exercice

À partir de combien d'heures par semaine le seuil passe-t-il sous trois ans, avec les montants de l'exemple ?

**Correction.** Trois ans représentent 156 semaines. Il faut donc environ 29 heures par semaine (4 500 divisé par 156).

## Critères de réussite

- La carte obtenue a été vérifiée
- Le calcul a affiché une durée
- La session est supprimée
- Le seuil a été calculé avec des prix relevés le jour même

## Dépannage

| Symptôme | Cause probable | Action |
|---|---|---|
| `uvx` introuvable | `uv` absent ou terminal ancien | Refaire l'étape 1, puis rouvrir le terminal |
| La connexion expire | Délai de 60 secondes dépassé | Relancer l'étape 3 |
| Pas de carte de 96 Go | Abonnement ou disponibilité | Prendre une autre carte ou réessayer plus tard |
| « Aucune carte graphique active » | Machine sans GPU | Refaire l'étape 4 |

## Vidéos connexes

- Reel 39, **Générer une vidéo sur votre propre PC** (lire la licence avant la fiche technique)
- Reel 8, **Magnitude : le SSD au secours de la mémoire** (faire fonctionner un modèle plus grand que la mémoire)

**Périmètre du test.** Le 29 décembre 2026, sous Linux, nous avons testé l'ajout du connecteur, son démarrage et la présence de son outil de connexion. Le programme `seuil.py` a été exécuté. Les étapes 3 à 7 demandent un compte Google et n'ont pas été exécutées. Vérifiez les libellés des menus.

**Sources :** [dépôt officiel colab-mcp](https://github.com/googlecolab/colab-mcp), licence Apache 2.0 ; [questions fréquentes de Colab](https://research.google.com/colaboratory/faq.html).
