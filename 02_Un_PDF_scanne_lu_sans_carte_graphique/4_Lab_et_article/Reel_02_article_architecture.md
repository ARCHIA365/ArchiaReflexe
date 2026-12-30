# La chaîne d'ingestion documentaire d'un RAG

*Par Rodrigue Yengo, architecte et formateur, ARCHIA365*

La qualité d'un assistant documentaire se joue avant le modèle de langage. Un document mal lu produit une réponse fausse, même avec le meilleur modèle.

Un RAG est un système qui cherche des passages dans vos documents, puis les donne à un modèle pour qu'il rédige sa réponse.

## Le problème à résoudre

ARCHIALEARN souhaite interroger ses factures, contrats et supports de cours. Certains sont des PDF numériques, d'autres des scans. Lors de notre essai sur une facture fictive, tous les montants étaient lus correctement, mais le tableau disparaissait en Markdown. Le texte était juste. La donnée ne l'était plus.

## La chaîne cible

```mermaid
flowchart TB
  subgraph S1[1. Préparer]
    direction LR
    A[Dépôt du document] --> B[Classer la sensibilité] --> C{Scan ?}
  end
  subgraph S2[2. Lire]
    direction LR
    D[PDF numérique : extraction directe] --> F[Contrôles de qualité]
    E[Scan : lecture OCR locale] --> F
  end
  subgraph S3[3. Indexer]
    direction LR
    K[Contrôle conforme] --> G[Découpage] --> I[(Index de recherche)]
    H[Écart : relecture humaine] --> G
  end
  S1 --> S2 --> S3
```

Trois principes guident ce schéma :

- **Trier avant de traiter.** L'OCR n'est utile que pour les images.
- **Contrôler avant d'indexer.** Une erreur indexée se répète dans chaque réponse.
- **Garder l'original.** Il reste la seule preuve en cas de doute.

## Choisir le mode de lecture

| Critère | OCR local | Service en ligne | Saisie humaine |
|---|---|---|---|
| Confidentialité | Le document reste sur place | Transmis à un fournisseur | Selon l'organisation |
| Documents complexes | Limité | Souvent meilleur | Bon, mais lent |
| Coût | Matériel et maintenance | Paiement à l'usage | Temps humain |
| Volume | Bon | Élevé | Faible |

La bonne réponse est souvent mixte : local par défaut, service en ligne pour les documents non sensibles et difficiles, personne pour les cas douteux.

## Les contrôles à placer dans la chaîne

```mermaid
sequenceDiagram
  participant C as Chaîne
  participant O as OCR
  participant Q as Contrôle
  participant H as Relecteur
  participant I as Index
  C->>O: Page scannée
  O-->>C: Texte et positions
  C->>Q: Vérifier totaux, dates, langue
  alt Contrôle conforme
    Q->>I: Indexer avec la source et la page
  else Écart détecté
    Q->>H: Demander une relecture
    H->>I: Indexer la version corrigée
  end
```

Un contrôle utile est vérifiable par une règle : quantité multipliée par prix, somme des lignes, TVA, date plausible, nombre de pages. Un score de confiance seul ne suffit pas.

## Ce que l'architecte doit formaliser

1. Les catégories de documents et leur sensibilité.
2. Le format de sortie attendu pour chaque usage.
3. Les règles de contrôle et leur seuil de rejet.
4. La durée de conservation de l'original et du texte extrait.
5. La version de l'outil utilisée pour chaque document.

## Exemple de décision d'architecture

| Rubrique | Contenu |
|---|---|
| Contexte | Factures et contrats scannés, données non exportables |
| Décision | OCR local, contrôle par le calcul, relecture des écarts |
| Raison | Confidentialité et détection des erreurs avant indexation |
| Conséquence | Un poste de relecture à organiser et à mesurer |
| Révision | À chaque changement d'outil ou de type de document |

## À retenir

Un texte bien lu n'est pas forcément une donnée juste. L'architecte ne choisit pas seulement un outil de lecture. Il conçoit la preuve que le résultat est exploitable.

Pour pratiquer, suivez le lab 2 et construisez votre premier contrôle.

## Vidéos connexes

- Reel 30, **Confier sa comptabilité à une IA ?** (contrôler les montants et prévoir la sortie)
- Reel 1, **Quelle IA votre PC peut-il faire tourner ?** (mesurer votre machine avant de télécharger un modèle)
