# Lab 1 : choisir un modèle d’IA adapté à sa machine

À la fin de ce lab, vous saurez mesurer votre poste, simuler une autre machine et choisir un modèle dans une liste approuvée.

**Durée :** 30 minutes. **Niveau :** débutant. **Prérequis :** un terminal et une connexion Internet.

**Scénario.** ARCHIALEARN veut installer un assistant local sur les postes de ses formateurs. Vous devez recommander un modèle pour un portable de 32 Go de RAM avec une carte graphique de 12 Go.

## Étape 1. Installer llmfit

Windows :

winget install --exact --id AlexsJones.llmfit

macOS ou Linux avec Homebrew :

brew install llmfit

Avec Python :

pip install llmfit

Fermez puis rouvrez le terminal, et vérifiez l’installation :

llmfit --version

## Étape 2. Mesurer votre machine

llmfit system

Notez trois valeurs : la RAM disponible, la carte graphique et sa mémoire. La mémoire disponible compte plus que la mémoire totale.

## Étape 3. Observer le classement brut

llmfit recommend --use-case general --limit 3

Lors de notre test sur une machine sans carte graphique, la première place revenait à un modèle de 0,18 milliard de paramètres. Il est rapide et compatible, mais peu connu. Le score aide à trier, il ne valide pas un usage.

## Étape 4. Tester une liste approuvée sur la machine cible

Les options --ram et --memory simulent un autre matériel. L’option --models limite la comparaison à votre liste.

llmfit --ram 32G --memory 12G recommend --models "Qwen/Qwen3.5-4B,Qwen/Qwen3-8B,google/gemma-4-12B-it"

Résultat obtenu avec la version 1.1.28 :

| Modèle      | Quantification | Mémoire estimée | Verdict de llmfit |
|-------------|----------------|-----------------|-------------------|
| Qwen3.5 4B  | Q8_0           | 5,3 Go          | Perfect           |
| Qwen3 8B    | Q8_0           | 9,0 Go          | Good              |
| Gemma 4 12B | Q5_K_M         | 11,1 Go         | Marginal          |

**Lecture.** Gemma 4 12B entre dans les 12 Go, mais laisse moins de 1 Go libre. Qwen3 8B garde environ 3 Go de marge. Vos valeurs peuvent changer avec la version de l’outil.

## Étape 5. Prévoir le matériel nécessaire

llmfit plan "Qwen/Qwen3-8B" --context 8192

L’outil affiche le minimum, la recommandation et les chemins d’exécution : carte graphique, répartition ou processeur seul. Ces vitesses sont des estimations, pas des mesures.

## Étape 6. Ouvrir le tableau de bord local

llmfit serve --port 8787

Ouvrez http://127.0.0.1:8787 dans votre navigateur. L’adresse http://127.0.0.1:8787/api/v1/system renvoie les mêmes informations en JSON. Arrêtez le service avec Ctrl + C.

N’utilisez pas --host 0.0.0.0 sur un réseau partagé : le service deviendrait accessible aux autres machines.

## Étape 7. Lancer le modèle retenu

Installez [Ollama](https://ollama.com), puis lancez :

ollama run qwen3:8b

Posez trois questions de votre métier. Notez la qualité de la réponse, la vitesse et la mémoire utilisée. Cette étape dépend de votre matériel et n’a pas été exécutée lors de notre test.

## Exercice

ARCHIFRIDAYS dispose de portables de 16 Go de RAM sans carte graphique. Recommandez un modèle et justifiez en trois phrases.

- Voir la correction

Commande : llmfit --ram 16G recommend --models "Qwen/Qwen3.5-4B,Qwen/Qwen3-8B,google/gemma-4-12B-it"

Lors de notre test, Qwen3.5 4B demandait 5,3 Go, Qwen3 8B 9,6 Go et Gemma 4 12B 12,4 Go. Qwen3.5 4B est le choix prudent : il laisse plus de 10 Go au système et aux applications. Qwen3 8B reste possible si la qualité le justifie. Gemma 4 12B obtient le meilleur score mais un verdict Marginal.

## Critères de réussite

- [ ] La machine cible est décrite avec sa RAM et sa mémoire graphique

- [ ] La comparaison porte sur une liste approuvée

- [ ] Le modèle retenu laisse une marge de mémoire

- [ ] Le choix a été vérifié sur trois questions métier

## Dépannage

| Symptôme                     | Cause probable                       | Action                                           |
|------------------------------|--------------------------------------|--------------------------------------------------|
| Commande introuvable         | Terminal ouvert avant l’installation | Rouvrir le terminal                              |
| Carte graphique non détectée | Pilote absent ou non reconnu         | Lancer llmfit doctor, puis simuler avec --memory |
| Réponses très lentes         | Exécution sur le processeur          | Choisir un modèle plus petit                     |
| Port 8787 occupé             | Autre service actif                  | Utiliser --port 8790                             |

**Périmètre du test.** Les étapes 2 à 6 ont été exécutées sous Linux le 29 décembre 2026, après une installation avec pip. Les commandes Windows et Homebrew viennent de la [documentation officielle](https://github.com/AlexsJones/llmfit) : testez-les avant de filmer.

## Vidéos connexes

- Reel 29, **Une IA privée sur votre téléphone et votre PC** (vérifier que rien ne sort de l'appareil)
- Reel 7, **Un modèle 27B dans moins de 6 Go** (comprendre la compression d'un modèle)
