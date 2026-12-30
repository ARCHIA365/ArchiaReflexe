# Architecture d'une application IA à l'usage

*Par Rodrigue Yengo, architecte et formateur, ARCHIA365*

Payer à l'usage paraît prudent : pas d'utilisation, pas de dépense. L'inverse est aussi vrai. Une boucle, une erreur ou une clé volée peut dépenser très vite. Le plafond fait donc partie de l'architecture.

## Le problème à résoudre

ARCHIALEARN crée quelques vidéos courtes par mois. Une application sur mesure évite un abonnement peu utilisé. Elle doit cependant résoudre trois difficultés : protéger la clé, attendre un traitement long et maîtriser la dépense.

## L'architecture cible

```mermaid
flowchart TB
  subgraph S1[Navigateur : aucune clé]
    direction LR
    A[Description] --> B[Suivi] --> C[Lecture]
  end
  subgraph S2[Vercel : fonction serveur]
    direction LR
    D[Contrôle d'accès] --> E[Réservation] --> F[Demande]
  end
  subgraph S3[Services]
    direction LR
    G[(Supabase : budget)] ~~~ H[OpenRouter : vidéo]
  end
  S1 --> S2 --> S3
```

La fonction serveur s'exécute à la demande. L'équipe n'administre aucun serveur. En contrepartie, elle dépend de trois fournisseurs et doit suivre leurs tarifs, y compris ceux de l'hébergement et de la base.

## Protéger les clés

Tout ce qui arrive dans le navigateur peut être lu. Avec Next.js, une variable qui commence par `NEXT_PUBLIC_` est intégrée au code envoyé au visiteur. Une clé secrète ne doit donc jamais porter ce préfixe.

| Secret | Emplacement | Conséquence d'une fuite |
|---|---|---|
| Clé OpenRouter | Serveur | Dépenses à votre charge |
| Clé secrète Supabase | Serveur | Accès à toutes les données |
| Code d'accès | Saisi par l'utilisateur | Demandes non autorisées |

La clé secrète de Supabase contourne les règles de sécurité des lignes. Activer ces règles ne protège pas si cette clé est exposée.

## Réserver avant de dépenser

La création d'une vidéo est asynchrone. Le service rend un identifiant, puis le coût réel à la fin. Si l'application vérifie seulement les dépenses passées, plusieurs demandes simultanées peuvent toutes voir un budget disponible.

```mermaid
sequenceDiagram
  participant U as Utilisateur
  participant S as Serveur
  participant B as Budget
  participant V as Service vidéo
  U->>S: Demande de 5 secondes
  S->>B: Réserve le montant maximal
  B-->>S: Accord ou refus
  S->>V: Lance la vidéo
  V-->>S: Identifiant
  U->>S: Demande l'avancement
  S->>V: Lit l'état
  V-->>S: Terminé, coût réel
  S->>B: Remplace la réservation
```

Lors de notre essai avec un service fictif, dix demandes simultanées ont été envoyées avec un budget de 2 dollars et une réservation de 0,50 dollar. Quatre ont été acceptées et six refusées avant tout appel au service.

## Prévoir les fins incertaines

| Situation | Budget | Raison |
|---|---|---|
| Demande refusée | Libéré | Aucun travail créé |
| Vidéo terminée | Coût réel | Montant connu |
| Création échouée | Coût indiqué, ou zéro | Selon la réponse |
| Réponse perdue | Conservé | Dépense possible |

La dernière ligne est la plus importante. Dans le doute, l'application bloque de l'argent plutôt que de risquer une double dépense.

## Superposer les plafonds

Un seul contrôle peut échouer. Trois niveaux se complètent :

1. **L'application** réserve le montant de chaque demande.
2. **La clé** possède sa propre limite chez OpenRouter.
3. **Le compte** est approvisionné avec un montant modéré.

Le premier niveau donne un message clair à l'utilisateur. Les deux autres protègent si le premier contient une erreur.

## Ce que l'architecte doit formaliser

1. Le budget mensuel et la personne qui peut l'augmenter.
2. Le prix maximal par seconde et sa date de vérification.
3. Les données interdites dans une description.
4. Le traitement des réservations sans réponse.
5. La procédure de remplacement d'une clé.

Vérifiez aussi la conservation des données. OpenRouter indique que la création vidéo n'est pas compatible avec son option sans conservation : le fournisseur garde le résultat pendant une courte durée.

## Exemple de décision d'architecture

| Rubrique | Contenu |
|---|---|
| Contexte | Quelques vidéos de cinq secondes par mois |
| Décision | Fonction serveur, budget réservé, clé limitée |
| Raison | Volume faible et dépense maîtrisée |
| Conséquence | Trois fournisseurs et des tarifs à suivre |
| Révision | Si le volume dépasse le prix d'un abonnement |

## À retenir

Payer à l'usage n'a de sens qu'avec un plafond. Réservez d'abord, lancez ensuite, puis enregistrez le coût réel.

Pour pratiquer, suivez le lab 15 et lancez les contrôles sans dépense.

## Vidéos connexes

- Reel 43, **Surveiller sa consommation dans Claude Code** (afficher une barre d'état utile)
- Reel 35, **Publier une application mobile sans coder ?** (contrôler la sécurité avant la publication)

**Sources :** [OpenRouter, création vidéo](https://openrouter.ai/docs/guides/overview/multimodal/video-generation), [OpenRouter, limites](https://openrouter.ai/docs/api/reference/limits), [Supabase, clés d'accès](https://supabase.com/docs/guides/api/api-keys) et [Next.js, variables d'environnement](https://nextjs.org/docs/app/guides/environment-variables).
