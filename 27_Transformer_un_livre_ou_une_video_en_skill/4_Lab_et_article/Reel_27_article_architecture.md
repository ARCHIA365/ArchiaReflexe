# Du livre au skill : capitaliser une méthode sans copier une œuvre

*Par Rodrigue Yengo, architecte et formateur, ARCHIA365*

Transformer un livre ou une vidéo en skill prend quelques minutes. La facilité technique cache deux questions plus importantes : avons-nous le droit d'utiliser cette source, et le skill contient-il vraiment une méthode ?

## Le problème à résoudre

ARCHIALEARN possède des procédures, des notes de cours et des enregistrements internes. L'équipe veut les rendre utilisables par un assistant. Une collaboratrice propose d'ajouter un livre acheté en ligne. L'achat du livre ne donne pas automatiquement le droit d'en redistribuer le texte.

## La chaîne de transformation

```mermaid
flowchart TB
  S[Source] --> D{Droits vérifiés ?}
  D -->|Non| A[Autre source]
  D -->|Oui| R[Rédiger la méthode en actions]
  R --> C{Passages identiques ?}
  C -->|Oui| R
  C -->|Non| T[Tester, puis publier]
```

Le contrôle des copies arrive avant la publication. Il détecte les suites de mots identiques. Il ne juge ni la paraphrase ni la traduction.

## Choisir la bonne source

| Source | Décision par défaut | Preuve à garder |
|---|---|---|
| Procédure interne | Utiliser | Accord du responsable |
| Notes personnelles | Utiliser | Date et auteur |
| Contenu sous licence ouverte | Lire les conditions | Copie de la licence |
| Livre ou vidéo protégés | Demander un accord | Réponse écrite |

## Ce qui fait un bon skill

Un bon skill décrit quand l'utiliser, quelles étapes suivre et comment vérifier le résultat. Un résumé de chapitre ne suffit pas. Écrivez « lister les décisions sans responsable » plutôt que « le suivi des décisions est important ».

## Ce que l'architecte doit formaliser

1. Le registre des sources et des licences.
2. Le propriétaire de chaque skill.
3. Un cas de test et son résultat attendu.
4. La date de revue.
5. La procédure de retrait si un droit change.

## Exemple de décision d'architecture

| Rubrique | Contenu |
|---|---|
| Contexte | Capitalisation des méthodes de réunion |
| Décision | Skill rédigé à partir d'une procédure interne |
| Raison | Les droits sont clairs et le résultat est testable |
| Conséquence | Le livre externe n'est pas utilisé |
| Révision | À chaque changement de procédure |

## À retenir

Capitalisez des actions vérifiables. Laissez le texte de l'auteur à sa place.

Pour pratiquer, suivez le lab 27.

## Vidéos connexes

- Reel 11, **Installer un skill Claude en toute confiance** (lire un skill avant de l'installer)
- Reel 14, **Skills « presque illégaux » : les bons réflexes** (évaluer le risque avant l'outil)

**Sources :** essai réalisé avec un document fictif d'ARCHIA365. Cet article ne constitue pas un avis juridique.
