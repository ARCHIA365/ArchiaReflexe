# Lab 7 : évaluer un modèle très compressé

À la fin de ce lab, vous saurez expliquer la quantification, installer Ternary Bonsai et comparer ses réponses avec un modèle de référence.

**Durée :** 60 à 90 minutes, téléchargement compris. **Niveau :** intermédiaire. **Prérequis :** Python 3 avec NumPy, Git, environ 20 Go d'espace libre. Une carte graphique est conseillée.

**Scénario.** ARCHIALEARN veut un assistant local pour préparer des quiz. Le modèle de 27 milliards de paramètres est trop lourd dans sa version d'origine.

## Étape 1. Comprendre par un petit calcul

Le programme `quantifier.py` est fourni avec ce lab. Il crée des poids au hasard, les simplifie, puis mesure l'écart sur un calcul.

```
pip install numpy
python quantifier.py
```

Résultat de notre test :

| Écriture des poids | Taille pour 27 milliards | Écart sur le calcul |
|---|---|---|
| 16 bits | 54,0 Go | 0,0 % |
| 4 bits | 13,9 Go | 11,2 % |
| Trois valeurs | 5,8 Go | 42,2 % |

Cet écart concerne une simplification directe, sur des poids fictifs. Un modèle comme Bonsai utilise des techniques destinées à compenser cette perte. Le tableau explique le problème, il ne note pas Bonsai.

## Étape 2. Lire la fiche du modèle

Ouvrez la [fiche officielle](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF) et relevez trois informations.

| Information | Valeur annoncée par l'éditeur |
|---|---|
| Version la plus compacte (PTQ1_0) | 5,93 Go |
| Version d'origine en 16 bits | 53,8 Go |
| Score en programmation avec outils | 90 % de celui de la version 16 bits |

La version compacte vise surtout les cartes NVIDIA. Pour la plupart des autres matériels, l'installation prévoit environ 7,6 Go avec le module d'image.

## Étape 3. Installer le projet officiel

Sous Windows, dans PowerShell :

```
git clone https://github.com/PrismML-Eng/Bonsai-demo.git
cd Bonsai-demo
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\setup.ps1
```

La commande `Set-ExecutionPolicy` ne vaut que pour cette fenêtre. Lisez `setup.ps1` avant de l'exécuter.

Sous macOS ou Linux :

```
git clone https://github.com/PrismML-Eng/Bonsai-demo.git
cd Bonsai-demo
BONSAI_OPENWEBUI=0 BONSAI_CODE_INTERPRETER=0 ./setup.sh
```

## Étape 4. Démarrer avec une mémoire limitée

Sous Windows :

```
$env:BONSAI_CTX = "8192"
.\scripts\start_llama_server.ps1
```

Sous macOS ou Linux :

```
BONSAI_CTX=8192 ./scripts/start_llama_server.sh
```

Ouvrez `http://localhost:8080`. La valeur 8192 limite la longueur de la conversation, donc la mémoire utilisée.

## Étape 5. Mesurer la mémoire

Avec une carte NVIDIA, dans un autre terminal :

```
nvidia-smi
```

Sinon, utilisez le Gestionnaire des tâches ou le Moniteur d'activité. Relevez la mémoire avant le démarrage, après le chargement, puis pendant une réponse.

## Étape 6. Poser cinq questions de votre métier

Posez exactement les mêmes questions à un modèle de référence que vous utilisez déjà. N'utilisez pas de donnée confidentielle avec un service en ligne.

| Question | Bonsai, note sur 2 | Référence, note sur 2 | Erreur constatée |
|---|---|---|---|
| Résumer un texte de cours | À compléter | À compléter | À compléter |
| Rédiger une question à choix multiple | À compléter | À compléter | À compléter |
| Repérer une réponse fausse | À compléter | À compléter | À compléter |
| Calculer une durée | À compléter | À compléter | À compléter |
| Suivre un format imposé | À compléter | À compléter | À compléter |

Barème : 0 pour une réponse inutilisable, 1 pour une réponse à corriger, 2 pour une réponse utilisable.

## Étape 7. Décider

Fixez le seuil avant de regarder les totaux. Par exemple : 8 sur 10, sans erreur grave. Notez votre décision et sa raison.

## Exercice

Le fichier du modèle pèse 5,93 Go et votre carte dispose de 6 Go. Peut-on conclure que le modèle fonctionnera sur la carte ?

**Correction.** Non. Il faut ajouter la mémoire de la conversation, celle du calcul et celle déjà utilisée par l'écran. Une partie du modèle devra probablement rester en mémoire centrale, avec une réponse plus lente.

## Critères de réussite

- L'effet de la simplification a été observé
- La mémoire a été relevée pendant une réponse
- Les mêmes questions ont été posées aux deux modèles
- Le seuil a été fixé avant la comparaison

## Dépannage

| Symptôme | Cause probable | Action |
|---|---|---|
| Machine figée au démarrage | Conversation trop longue | Réduire `BONSAI_CTX` |
| Réponse incompréhensible | Version trop ancienne de llama.cpp | Utiliser les programmes installés par le projet |
| Réponse coupée | Limite de longueur trop basse | Augmenter la longueur maximale |
| Réponse très lente | Calcul sur le processeur | Essayer un modèle plus petit avec `BONSAI_MODEL=4B` |

## Vidéos connexes

- Reel 29, **Une IA privée sur votre téléphone et votre PC** (vérifier que rien ne sort de l'appareil)
- Reel 36, **Comment fabrique-t-on une IA comme ChatGPT ?** (comprendre les six étapes avec un mini modèle)

**Périmètre du test.** L'étape 1 a été exécutée le 29 décembre 2026. Les étapes 3 à 7 n'ont pas été exécutées : le modèle ne pouvait pas être téléchargé depuis notre environnement. Les valeurs de l'étape 2 sont celles de l'éditeur.

**Sources :** [projet officiel Bonsai](https://github.com/PrismML-Eng/Bonsai-demo) et fiche du modèle, licence Apache 2.0.
