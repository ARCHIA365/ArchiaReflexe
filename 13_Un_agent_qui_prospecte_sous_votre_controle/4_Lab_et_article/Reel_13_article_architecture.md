# L'humain dans la boucle : concevoir une prospection conforme

*Par Rodrigue Yengo, architecte et formateur, ARCHIA365*

Ajouter un bouton « Valider » ne suffit pas à placer une personne dans la boucle. Elle doit disposer des bonnes informations, du temps nécessaire et du pouvoir de dire non.

## Le problème à résoudre

ARCHIALEARN veut présenter ses formations à des entreprises. Un agent peut rechercher, trier et rédiger. Mais une erreur de destinataire, une affirmation fausse ou un refus ignoré touche une personne réelle et engage l'entreprise.

## L'architecture cible

```mermaid
flowchart TB
  subgraph S1[1. L'agent prépare]
    direction LR
    A[Recherche] --> B[Origine notée] --> C[Brouillon]
  end
  subgraph S2[2. Les règles filtrent]
    direction LR
    D[Liste de refus] --> E[Adresse vérifiée] --> F[Pays et statut]
  end
  subgraph S3[3. Une personne décide]
    direction LR
    G[Lecture] --> H{Accord ?} -->|Oui| I[Envoi et journal]
  end
  S1 --> S2 --> S3
```

L'ordre compte. Les règles filtrent avant la lecture humaine. Le relecteur se concentre alors sur la pertinence, et non sur des contrôles qu'une machine réalise mieux.

## Concevoir le refus en premier

```mermaid
sequenceDiagram
  participant P as Personne contactée
  participant B as Boîte de réception
  participant R as Liste de refus
  participant A as Agent
  P->>B: Non merci
  B->>R: Ajoute l'adresse
  R-->>A: Bloque les prochains envois
  A->>R: Contrôle à chaque import
  R-->>A: Refus toujours actif
```

Lors de notre essai avec Sellbird, un contact inscrit sur la liste de refus a bien été écarté à l'import. Testez ce scénario avant le premier message, pas après la première plainte.

## Les règles changent avec le destinataire

| Destinataire en France | Principe rappelé par la CNIL | Conséquence technique |
|---|---|---|
| Professionnel | Information et droit de s'opposer | Moyen de refus dans chaque message |
| Particulier | Accord préalable, sauf exceptions | Preuve de l'accord avant l'envoi |

Une adresse nominative professionnelle reste une donnée personnelle. Notez son origine, la raison du message et la durée de conservation. Pour un autre pays, vérifiez la règle locale. Un outil conçu aux États-Unis peut mettre en avant ses propres obligations.

## Éviter la validation automatique déguisée

Une personne qui approuve cent messages en une minute ne contrôle plus rien. Quelques mesures utiles :

- présenter un message à la fois, avec la raison du choix
- afficher la preuve de chaque affirmation sur l'entreprise
- limiter le nombre de validations par jour
- mesurer le taux de correction : proche de zéro, il doit alerter

## Ce que l'architecte doit formaliser

1. L'origine autorisée des données et leur durée de conservation.
2. Les critères qui interdisent un envoi.
3. La personne qui valide et celle qui peut tout arrêter.
4. Le contenu du journal : qui, quand, pourquoi.
5. Le délai de traitement d'une opposition.

## Exemple de décision d'architecture

| Rubrique | Contenu |
|---|---|
| Contexte | Présentation de formations à des professionnels |
| Décision | Agent limité à la préparation, validation individuelle, liste de refus commune |
| Raison | Pertinence des messages et respect des personnes |
| Conséquence | Volume réduit et temps de relecture à prévoir |
| Révision | Chaque mois, selon les refus et les corrections |

## À retenir

L'agent prépare, une personne décide, et votre entreprise reste responsable. Un bon système rend le refus aussi simple que l'envoi.

Pour pratiquer, suivez le lab 13 et testez la liste de refus.

## Vidéos connexes

- Reel 37, **Tester une idée avec des clients simulés** (simuler pour préparer, interroger pour décider)
- Reel 34, **Une IA dessine une maison : qui valide le plan ?** (contrôler les mesures et consulter un professionnel)

**Sources :** [CNIL, prospection commerciale](https://cnil.fr/fr/la-prospection-commerciale) et [documentation de Sellbird](https://github.com/ethanplusai/sellbird/blob/main/docs/deliverability.md). Cet article ne constitue pas un avis juridique.
