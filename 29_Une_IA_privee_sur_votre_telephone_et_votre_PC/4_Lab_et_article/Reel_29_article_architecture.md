# IA locale : une frontière à dessiner et à vérifier

*Par Rodrigue Yengo, architecte et formateur, ARCHIA365*

Installer un modèle sur un appareil semble régler la question de la confidentialité. En pratique, on déplace la frontière. Il faut encore vérifier ce qui la traverse et protéger ce qui reste à l'intérieur.

## Le problème à résoudre

ARCHIALEARN veut résumer des notes internes. Un service en ligne est exclu par sa règle de confidentialité. Un modèle local répond au besoin, à condition que l'application n'envoie pas les questions ailleurs.

## Tracer la frontière

```mermaid
flowchart LR
  subgraph P[Votre appareil]
    U[Question] --> A[Application]
    A --> M[Modèle local]
    A --> H[Historique]
  end
  A -.->|Si activé| W[Recherche web]
  A -.->|Si configuré| S[Serveur distant]
  D[Catalogue de modèles] -->|Téléchargement| M
```

Les traits en pointillés sont les points à contrôler. La documentation de LM Studio indique que la conversation, les documents et le serveur local fonctionnent sans Internet. Le téléchargement et les mises à jour demandent une connexion.

## Quatre contrôles complémentaires

| Contrôle | Ce qu'il prouve | Sa limite |
|---|---|---|
| Mode avion | Le modèle répond localement | Rien sur le retour du réseau |
| Adresse locale | Le serveur appelé est le poste | Rien sur les autres fonctions |
| Lecture des options | Les envois prévus sont connus | Dépend de la documentation |
| Analyse du trafic | Les échanges sont observés | Demande une compétence réseau |

## La protection de l'appareil

Un ordinateur perdu contient l'historique et les fichiers. Le chiffrement du disque, le verrouillage et les mises à jour font donc partie de la solution. Un serveur local ouvert à tout le réseau devient aussi un service à protéger.

## Ce que l'architecte doit formaliser

1. Les données autorisées.
2. Les modèles acceptés et leur licence.
3. Les fonctions en ligne désactivées.
4. Les règles de conservation.
5. Le contrôle à refaire après une mise à jour.

## Exemple de décision d'architecture

| Rubrique | Contenu |
|---|---|
| Contexte | Résumé de notes internes |
| Décision | Modèle local, fonctions en ligne désactivées |
| Raison | Les notes restent sur un appareil chiffré |
| Conséquence | Les réponses dépendent de la puissance du poste |
| Révision | À chaque version de l'application |

## À retenir

La confidentialité locale se démontre par un essai, une configuration et une protection du poste.

Pour pratiquer, suivez le lab 29.

## Vidéos connexes

- Reel 1, **Quelle IA votre PC peut-il faire tourner ?** (mesurer votre machine avant de télécharger un modèle)
- Reel 7, **Un modèle 27B dans moins de 6 Go** (comprendre la compression d'un modèle)

**Sources :** [LM Studio hors connexion](https://lmstudio.ai/docs/offline) et [dépôt PocketPal](https://github.com/a-ghorbani/pocketpal-ai).
