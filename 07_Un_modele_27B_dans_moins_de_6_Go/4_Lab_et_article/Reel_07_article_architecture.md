# Quantification : le compromis qualité, mémoire, vitesse

*Par Rodrigue Yengo, architecte et formateur, ARCHIA365*

Quantifier un modèle, c'est écrire ses paramètres avec moins de précision. La taille diminue. La décision d'architecture consiste à vérifier ce que l'on perd pour son propre usage.

## Le problème à résoudre

ARCHIALEARN veut un assistant local sur une machine courante. Un modèle de 27 milliards de paramètres occupe environ 54 Go en 16 bits. L'éditeur de Ternary Bonsai 2.5 annonce 5,93 Go pour sa version la plus compacte. Cette valeur décrit un fichier, pas le système en fonctionnement.

## D'où vient la taille ?

```
taille = nombre de paramètres x bits par paramètre / 8
```

| Bits par paramètre | Taille pour 27 milliards |
|---|---|
| 16 | 54,0 Go |
| 8 | 27,0 Go |
| 4 | 13,5 Go |
| 1,76 | 5,9 Go |

## La mémoire réelle

```mermaid
flowchart LR
  A[Fichier du modèle] --> M[Mémoire nécessaire]
  B[Conversation] --> M
  C[Calcul en cours] --> M
  D[Module d'image, si utilisé] --> M
  M --> E{Capacité de la carte}
  E -->|Suffisante| F[Exécution sur la carte]
  E -->|Insuffisante| G[Partage avec la mémoire centrale]
```

Quand la carte est trop petite, une partie du travail passe par la mémoire centrale. Le modèle peut encore répondre, mais plus lentement.

## Un triangle de compromis

| Priorité | Choix possible | Contrepartie |
|---|---|---|
| Qualité | Moins de compression ou plus de mémoire | Coût du matériel |
| Mémoire | Forte compression | Risque sur les tâches difficiles |
| Vitesse | Modèle plus petit | Capacités plus limitées |

L'éditeur illustre ce compromis. Il annonce un niveau proche de la version 16 bits pour l'appel d'outils, et 90 % de son score en programmation avec outils. La perte dépend donc de la tâche. Ces résultats proviennent de l'éditeur et doivent être vérifiés sur vos cas.

## Définir l'acceptation avant le test

```mermaid
flowchart TB
  subgraph S1[1. Préparer]
    direction LR
    A[Tâches réelles] --> B[Questions identiques] --> C[Seuil fixé]
  end
  subgraph S2[2. Mesurer]
    direction LR
    D[Qualité] --> E[Mémoire] --> F[Délai de réponse]
  end
  subgraph S3[3. Décider]
    direction LR
    G[Accepter] --- H[Restreindre l'usage] --- I[Refuser]
  end
  S1 --> S2 --> S3
```

Fixer le seuil après le test conduit à justifier le résultat obtenu. Fixez-le avant.

## Ce que l'architecte doit formaliser

1. Les tâches autorisées pour chaque modèle.
2. Le seuil de qualité et les erreurs éliminatoires.
3. La mémoire mesurée pendant une utilisation réaliste.
4. La version exacte du fichier et du programme d'exécution.
5. Le test à refaire à chaque changement de version.

## Exemple de décision d'architecture

| Rubrique | Contenu |
|---|---|
| Contexte | Préparation de quiz sur des postes courants |
| Décision | Modèle compressé autorisé pour les brouillons, relecture obligatoire |
| Raison | Traitement local et coût maîtrisé |
| Conséquence | Tâches sensibles exclues, tests à maintenir |
| Révision | À chaque nouvelle version du modèle |

## À retenir

Un modèle qui tient en mémoire n'est pas forcément un modèle qui convient. Comparez des résultats, pas seulement des tailles.

Pour pratiquer, suivez le lab 7 et notez vos cinq réponses.

**Source des valeurs annoncées :** [fiche officielle du modèle](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF).

## Vidéos connexes

- Reel 29, **Une IA privée sur votre téléphone et votre PC** (vérifier que rien ne sort de l'appareil)
- Reel 36, **Comment fabrique-t-on une IA comme ChatGPT ?** (comprendre les six étapes avec un mini modèle)
