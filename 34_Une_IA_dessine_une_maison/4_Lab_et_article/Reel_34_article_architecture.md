# Conception assistée par IA : distinguer l'image et le plan validé

*Par Rodrigue Yengo, architecte et formateur, ARCHIA365*

Un modèle en trois dimensions produit par une IA peut convaincre en quelques secondes. Cette qualité visuelle crée un risque : on peut croire que le projet est vérifié parce qu'il est bien dessiné.

## Le problème à résoudre

Un plan fictif annonce 95 m². La somme des pièces donne 90,9 m². Une chambre est sans fenêtre, une autre trop petite et une porte trop étroite selon les règles du projet. Aucun de ces écarts ne se voit clairement sur une belle image.

## Trois niveaux de confiance

```mermaid
flowchart TB
  I[Image produite par l'IA] --> C[Contrôle des données]
  C --> P[Étude professionnelle]
  P --> A[Autorisations]
  A --> T[Travaux]
  C -.->|Écart| I
  P -.->|Correction| C
```

Chaque niveau répond à une question différente : le besoin est-il compris, les mesures sont-elles cohérentes, et le projet est-il réalisable ?

## Qui vérifie quoi ?

| Sujet | IA | Programme | Professionnel |
|---|---|---|---|
| Explorer une idée | Oui | Non | Conseil |
| Additionner les surfaces | Possible | Oui | Validation |
| Structure et terrain | Non | Aide au calcul | Responsable |
| Règles locales | Recherche à vérifier | Non | Responsable |

## Le cadre français

Pour une personne qui construit pour elle-même, le recours à un architecte est obligatoire lorsque la surface de plancher dépasse 150 m². Au-dessous, il reste possible et souvent utile. Une extension peut suivre des règles particulières. La situation doit être vérifiée auprès de la mairie et sur Service-Public.

## Appliquer la leçon à d'autres domaines

Le même principe vaut pour un schéma informatique, un plan de financement ou une étude médicale. Plus la conséquence d'une erreur est forte, plus la validation doit être indépendante de l'outil qui a produit la proposition.

## Ce que l'architecte doit formaliser

1. L'usage autorisé de l'image.
2. Les règles contrôlées par programme.
3. Les règles réservées à un professionnel.
4. La personne qui signe.
5. La version du plan validée.

## Exemple de décision d'architecture

| Rubrique | Contenu |
|---|---|
| Contexte | Exploration d'une maison fictive |
| Décision | IA pour les variantes, programme pour les mesures, professionnel pour la validation |
| Raison | Chaque contrôle correspond à une compétence |
| Conséquence | Le plan produit par l'IA n'est pas transmis au chantier |
| Révision | À chaque changement de surface |

## À retenir

Une image aide à discuter. Un plan validé engage une responsabilité.

Pour pratiquer, suivez le lab 34.

## Vidéos connexes

- Reel 13, **Un agent qui prospecte sous votre contrôle** (vérifier une réponse avant d'écrire à un client)
- Reel 2, **Un PDF scanné lu sans carte graphique** (extraire le texte d'une facture et contrôler les montants)

**Sources :** [Service-Public, recours à un architecte](https://www.service-public.fr/particuliers/vosdroits/F20568). Cet article ne remplace pas l'étude d'un professionnel du bâtiment.
