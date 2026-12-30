# Agents web : navigateur, isolement et garde-fous

*Par Rodrigue Yengo, architecte et formateur, ARCHIA365*

Un agent qui lit le web reçoit des informations d'inconnus. La question principale n'est pas la vitesse du navigateur. C'est ce que l'agent peut faire après avoir lu.

## Le problème à résoudre

ARCHIALEARN veut surveiller des pages publiques. Lors de notre essai, un navigateur léger a lu deux petites pages bien plus vite que Chrome. Il a aussi transmis une fausse consigne, invisible à l'écran. Un agent doté de droits étendus aurait pu la suivre.

## L'architecture cible

```mermaid
flowchart TB
  subgraph S1[1. Zone exposée]
    direction LR
    A[Sites autorisés] --> B[Navigateur isolé] --> C[Texte extrait]
  end
  subgraph S2[2. Zone de contrôle]
    direction LR
    D[Marquer comme donnée] --> E[Agent sans secret] --> F{Action demandée ?}
  end
  subgraph S3[3. Zone interne]
    direction LR
    G[Validation humaine] --> H[Outil métier] --> I[(Journal)]
  end
  S1 --> S2 -->|Oui| S3
```

Le texte extrait ne donne jamais d'ordre. Il alimente une analyse, et chaque action passe par un contrôle.

## Choisir le navigateur

| Critère | Navigateur léger | Navigateur complet |
|---|---|---|
| Démarrage | Très rapide dans notre essai | Plus lent |
| Pages complexes | Prise en charge partielle | Référence |
| Fidélité de l'affichage | À vérifier | Élevée |
| Usage conseillé | Lecture de nombreuses pages simples | Parcours complexes et tests d'interface |

Prévoyez les deux. L'outil léger traite les cas simples. Le navigateur complet prend le relais quand le contenu est incomplet.

## Traiter le risque d'injection

```mermaid
sequenceDiagram
  participant P as Page web
  participant N as Navigateur
  participant A as Agent
  participant C as Contrôle
  participant H as Personne
  P->>N: Contenu et consigne cachée
  N->>A: Texte marqué « non fiable »
  A->>C: Demande une action
  alt Action de lecture autorisée
    C-->>A: Accepte
  else Envoi, achat ou suppression
    C->>H: Demande une validation
    H-->>C: Refuse ou accepte
  end
```

Quatre mesures se complètent :

- **Isoler.** Le navigateur n'atteint ni le réseau interne, ni les secrets.
- **Limiter.** Une liste précise les sites autorisés.
- **Séparer.** L'agent qui lit n'est pas celui qui agit.
- **Journaliser.** L'adresse, l'heure et l'action demandée sont conservées.

## Respecter les sites consultés

La lecture automatisée a un effet sur les autres. Appliquez les conditions d'utilisation et le fichier `robots.txt`, réduisez la fréquence des visites et préférez une API officielle quand elle existe. Ne contournez pas une protection.

## Ce que l'architecte doit formaliser

1. La liste des sites et la raison de la consultation.
2. Les actions interdites à l'agent.
3. Les cas qui exigent une validation humaine.
4. La règle de bascule vers un navigateur complet.
5. La durée de conservation des pages et des journaux.

## Exemple de décision d'architecture

| Rubrique | Contenu |
|---|---|
| Contexte | Lecture quotidienne de pages publiques simples |
| Décision | Navigateur léger isolé, agent sans secret, action validée par une personne |
| Raison | Rapidité et limitation des effets d'une injection |
| Conséquence | Une liste de sites et une bascule à maintenir |
| Révision | À chaque nouvelle action confiée à l'agent |

## À retenir

Aller vite ne dispense pas de se protéger. Une page web est une donnée, jamais une consigne.

Pour pratiquer, suivez le lab 5 et cherchez la phrase cachée.

## Vidéos connexes

- Reel 25, **Une IA qui pilote votre écran** (accorder des droits limités avant de confier la souris)
- Reel 31, **Transformer un site en API : possible, mais autorisé ?** (lire les conditions avant d'écrire le code)
