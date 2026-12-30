# Rétro-ingénierie et modernisation du patrimoine applicatif

*Par Rodrigue Yengo, architecte et formateur, ARCHIA365*

Moderniser un logiciel sans le comprendre revient à déplacer ses défauts. L'analyse du programme livré aide à retrouver ses règles, à condition de distinguer ce qui est prouvé de ce qui est supposé.

## Le problème à résoudre

ARCHIALEARN dépend d'une application de devis dont le code source est perdu. Trois options existent : la garder, la remplacer ou la reconstruire. Aucune ne peut être choisie sérieusement sans connaître les règles qu'elle applique.

## La démarche

```mermaid
flowchart TB
  subgraph S1[1. Cadrer]
    direction LR
    A[Droit d'analyser] --> B[Question précise] --> C[Copie isolée]
  end
  subgraph S2[2. Comprendre]
    direction LR
    D[Analyse du programme] --> E[Règle candidate] --> F[Comparaison avec l'original]
  end
  subgraph S3[3. Décider]
    direction LR
    G[Validation par le métier] --> H[Documentation] --> I[Garder, remplacer ou reconstruire]
  end
  S1 --> S2 --> S3
```

Une question précise évite d'analyser tout le logiciel. « Comment la remise est-elle calculée ? » est une meilleure question que « Comment fonctionne l'application ? ».

## Trois niveaux de certitude

| Niveau | Définition | Exemple de notre essai |
|---|---|---|
| Fait | Prouvé dans le programme et vérifié | 8 % à partir de 5 sessions |
| Hypothèse | Plausible, non prouvé | Une remise de fidélité |
| Inconnue | Aucune information | Exceptions par client |

Lors de notre essai, le programme livré contenait encore les seuils et l'adresse du service d'envoi. L'intention, elle, avait disparu. Le code montre ce que fait un logiciel, pas toujours pourquoi.

## Du programme à la règle documentée

```mermaid
sequenceDiagram
  participant A as Architecte
  participant O as Outil d'analyse
  participant L as Logiciel d'origine
  participant M as Métier
  A->>O: Question précise
  O-->>A: Preuves et inconnues
  A->>L: Cas de vérification
  L-->>A: Résultats
  A->>M: Règle et preuves
  M-->>A: Valide, corrige ou abandonne
```

L'étape avec le métier est indispensable. Une règle retrouvée peut être une ancienne erreur que personne ne souhaite conserver.

## Le miroir : que révèlent vos propres logiciels ?

La même technique s'applique à ce que vous livrez. Un fichier de mise au point oublié rend le code d'origine lisible, commentaires compris. Ajoutez un contrôle avant chaque livraison :

- absence de fichier de mise au point dans le livrable
- absence de clé ou de mot de passe
- règles sensibles exécutées sur le serveur, et non chez l'utilisateur

## Respecter le cadre

L'analyse d'un logiciel est encadrée par sa licence, le contrat et le droit applicable. Faites valider trois points : le droit d'analyser, le but poursuivi et l'usage du résultat. L'analyse ne donne pas le droit de copier un logiciel protégé.

## Ce que l'architecte doit formaliser

1. L'autorisation d'analyse et son périmètre.
2. Les questions posées, par ordre de priorité.
3. Le niveau de certitude de chaque règle.
4. Les cas de vérification conservés pour la future application.
5. La décision finale et son responsable.

## Exemple de décision d'architecture

| Rubrique | Contenu |
|---|---|
| Contexte | Application de devis sans code source |
| Décision | Règles documentées, puis reconstruction avec les mêmes cas de vérification |
| Raison | Calcul essentiel à l'activité et plus personne pour le maintenir |
| Conséquence | Validation du métier avant tout développement |
| Révision | Si une règle inconnue est découverte pendant les essais |

## À retenir

Le code montre ce que fait un logiciel, pas toujours pourquoi il le fait. Une règle sans preuve reste une hypothèse.

Pour pratiquer, suivez le lab 12 et retrouvez la règle de remise.

## Vidéos connexes

- Reel 28, **Reconstruire une application : que peut-on copier ?** (distinguer la fonction, le code et la marque)
- Reel 32, **Voir son application avant de la modifier** (mesurer l'effet d'un changement)
