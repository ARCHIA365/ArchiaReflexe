# Lab 10 : tester une passerelle et son plan de secours

À la fin de ce lab, vous saurez installer une passerelle de modèles, déclarer deux fournisseurs, simuler une panne et mesurer la reprise.

**Durée :** 60 minutes. **Niveau :** intermédiaire. **Prérequis :** Python 3, un ordinateur de test et Claude Code pour l'étape facultative.

**Précision.** Free Claude Code est un projet indépendant, sans lien avec Anthropic. Avec un autre fournisseur, ce ne sont pas les modèles Claude qui répondent. Respectez les conditions d'usage de chaque fournisseur.

**Scénario.** ARCHIALEARN veut que ses développeurs continuent à travailler si un fournisseur devient indisponible. Vous utilisez deux faux fournisseurs : aucune clé et aucun coût.

## Étape 1. Installer la passerelle

Utilisez uniquement le [dépôt officiel](https://github.com/Alishahryar1/free-claude-code). Lisez le script d'installation avant de l'exécuter.

Sous Windows, dans PowerShell :

```
& ([scriptblock]::Create((irm "https://raw.githubusercontent.com/Alishahryar1/free-claude-code/main/scripts/install.ps1")))
```

Sous macOS ou Linux :

```
curl -fsSL "https://raw.githubusercontent.com/Alishahryar1/free-claude-code/main/scripts/install.sh" | sh
```

## Étape 2. Démarrer deux faux fournisseurs

Ouvrez deux terminaux dans le dossier « Fichiers du lab ».

Terminal 1 :

```
python fournisseur_factice.py A 9001
```

Terminal 2 :

```
python fournisseur_factice.py B 9002
```

Chaque programme affiche les messages reçus et répond avec son nom.

## Étape 3. Démarrer la passerelle

Sous Windows et macOS, ouvrez l'application **Free Claude Code**. Sous Linux, saisissez `fcc-server`. La page d'administration s'ouvre à l'adresse `http://127.0.0.1:8082/admin`.

## Étape 4. Déclarer les deux fournisseurs

Dans **Providers**, descendez jusqu'à **Local providers** :

1. Modifiez **LLaMA.cpp** et saisissez l'adresse `http://127.0.0.1:9001/v1`.
2. Modifiez **LM Studio** et saisissez l'adresse `http://127.0.0.1:9002/v1`.
3. Dans **Model Config**, choisissez `llamacpp/modele-test` comme modèle par défaut.
4. Dans **Fallback Models**, ajoutez `lmstudio/modele-test`.
5. Cliquez sur **Apply**.

## Étape 5. Envoyer une première demande

```
python demande.py
```

Résultat attendu : `Réponse du fournisseur A.`

## Étape 6. Simuler une panne

Dans le terminal 1, arrêtez le fournisseur A avec Ctrl+C. Relancez-le en mode panne :

```
python fournisseur_factice.py A 9001 panne
```

Relancez `demande.py`. Regardez les deux terminaux et notez la durée.

Résultats de notre test :

| Situation | Réponse | Durée | Messages reçus |
|---|---|---|---|
| A fonctionne | A | Immédiate | A : 1, B : 0 |
| A renvoie une erreur 503 | B | 32 s | A : 5, B : 1 |
| A est arrêté | B | 2 s | A : 0, B : 1 |

La passerelle a essayé cinq fois avant de changer de fournisseur. Le message est donc arrivé chez A et chez B.

## Étape 7. Utiliser Claude Code (facultatif)

Remplacez les faux fournisseurs par un fournisseur réel et un modèle capable d'utiliser des outils. Travaillez dans un dossier de test, puis lancez :

```
fcc-claude
```

Vérifiez dans la page d'administration quel modèle répond.

## Étape 8. Remettre le poste en état

1. Retirez les deux adresses de test et le modèle de secours.
2. Supprimez les clés dont vous n'avez plus besoin.
3. Fermez la passerelle.

## Exercice

Le fournisseur principal est hébergé en Europe. Le fournisseur de secours est gratuit et hébergé ailleurs. Peut-on activer le secours pour des documents internes ?

**Correction.** Pas avant une validation. Pendant une panne, les documents partent chez le second fournisseur. Son contrat, son lieu de traitement et l'usage des données doivent être acceptés au même titre que ceux du premier.

## Critères de réussite

- Le fournisseur A répond en situation normale
- Le fournisseur B prend le relais pendant la panne
- La durée de reprise est mesurée
- Vous pouvez dire quels fournisseurs ont reçu le message

## Dépannage

| Symptôme | Cause probable | Action |
|---|---|---|
| Connexion refusée sur le port 8082 | Passerelle arrêtée | Refaire l'étape 3 |
| Modèle absent de la liste | Faux fournisseur arrêté | Le relancer, puis **Refresh models** |
| Adresse déjà utilisée | Port 9001 ou 9002 occupé | Fermer l'ancien terminal |
| Durée différente | Réglage ou version différents | Noter votre propre mesure |

## Vidéos connexes

- Reel 9, **DeepSeek Harness : tout est plugin** (comprendre l'architecture d'un assistant)
- Reel 30, **Confier sa comptabilité à une IA ?** (contrôler les montants et prévoir la sortie)

**Périmètre du test.** Le 29 décembre 2026, sous Linux, nous avons testé la version du 26 décembre 2026 avec deux faux fournisseurs, dans les trois situations du tableau. Nous avons configuré la passerelle par son fichier de réglages et contrôlé les libellés de la page d'administration. L'installation sous Windows et l'étape 7 n'ont pas été exécutées.

**Source :** [dépôt officiel Free Claude Code](https://github.com/Alishahryar1/free-claude-code), licence AGPL 3.0.
