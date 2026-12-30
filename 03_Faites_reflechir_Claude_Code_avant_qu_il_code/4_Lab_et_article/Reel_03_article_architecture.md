# Du prompt à la spécification : le cycle de développement avec agents

*Par Rodrigue Yengo, architecte et formateur, ARCHIA365*

Quand un agent écrit le code, la valeur se déplace vers ce qui le précède et ce qui le suit : l'exigence et le contrôle.

## Le problème à résoudre

Un prompt décrit une intention. Une spécification décrit un résultat vérifiable. Entre les deux, l'agent complète ce qui manque avec ses propres hypothèses. Pour une application de rendez-vous, l'oubli d'une seule règle permet deux réservations sur le même créneau.

## Le cycle cible

```mermaid
flowchart TB
  subgraph S1[1. Cadrer]
    direction LR
    A[Besoin métier] --> B[Questions] --> C[Conception écrite] --> D{Accord humain ?}
    D -->|Non| B
  end
  subgraph S2[2. Construire]
    direction LR
    E[Petites tâches] --> F[Test qui échoue] --> G[Code minimal] --> H[Test qui réussit]
  end
  subgraph S3[3. Livrer]
    direction LR
    I[Revue] --> J{Fusion décidée par une personne} --> K[Livraison]
  end
  S1 -->|Oui| S2 --> S3
```

Superpowers est un exemple d'outil qui organise ce cycle. Le principe reste valable avec un autre assistant.

## Répartir les responsabilités

| Étape | Agent | Personne responsable |
|---|---|---|
| Questions | Propose et reformule | Répond et arbitre |
| Conception | Rédige | Valide |
| Plan | Découpe | Contrôle le périmètre |
| Tests et code | Écrit et exécute | Vérifie les règles métier |
| Revue | Signale les écarts | Décide |
| Mise en production | Prépare | Autorise |

Une étape sans responsable humain nommé devient une zone grise.

## Tracer de l'exigence au test

```mermaid
flowchart LR
  R1[Exigence : un créneau, un client] --> T1[Test : même heure refusée]
  R1 --> T2[Test : chevauchement refusé]
  R2[Exigence : créneaux consécutifs] --> T3[Test : heure de fin acceptée]
  T1 --> C[Module de réservation]
  T2 --> C
  T3 --> C
```

Cette traçabilité répond à une question simple : si je change cette règle, quels tests doivent changer ?

## Adapter l'effort au risque

| Situation | Démarche conseillée |
|---|---|
| Correction d'un texte | Modification directe et relecture |
| Nouvelle règle métier | Conception courte, test, revue |
| Donnée personnelle ou paiement | Cycle complet et revue de sécurité |
| Prototype jetable | Exploration, sans mise en production |

Un cycle complet consomme plus de temps et de ressources. Il se justifie quand l'erreur coûte cher.

## Ce que l'architecte doit formaliser

1. Le format minimal d'une conception.
2. Les décisions réservées à une personne.
3. Les tests exigés avant une fusion.
4. Les droits accordés à l'agent sur le poste et les dépôts.
5. La version des extensions utilisées par l'équipe.

## Exemple de décision d'architecture

| Rubrique | Contenu |
|---|---|
| Contexte | Plusieurs équipes utilisent des agents de code |
| Décision | Conception validée et tests obligatoires pour toute règle métier |
| Raison | Réduire les hypothèses cachées et garder une trace |
| Conséquence | Démarrage plus lent, revue plus simple |
| Révision | Après trois projets, ou à chaque version majeure de l'extension |

## À retenir

Un test ne vérifie que ce que vous avez pensé à exiger. La vitesse de l'agent ne remplace pas la clarté du besoin.

Pour pratiquer, suivez le lab 3 et écrivez votre première règle avant le code.

## Vidéos connexes

- Reel 32, **Voir son application avant de la modifier** (mesurer l'effet d'un changement)
- Reel 38, **Un site web en deux minutes : et après ?** (contrôler une page avant de la publier)
