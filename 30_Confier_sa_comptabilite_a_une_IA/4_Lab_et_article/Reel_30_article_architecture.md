# IA et comptabilité : préparer, contrôler, puis valider

*Par Rodrigue Yengo, architecte et formateur, ARCHIA365*

Les modules spécialisés promettent de lire les factures, de rapprocher la banque et de préparer la clôture. Le gain peut être réel. La responsabilité, elle, reste dans l'entreprise.

## Le problème à résoudre

En novembre 2026, OpenAI a présenté ChatGPT for Accounting. Selon la presse, le module prépare des travaux de rapprochement et de clôture, et les écritures finales demandent une approbation humaine. ARCHIA365 veut savoir où placer cet outil sans perdre la maîtrise de ses règles.

## Séparer trois responsabilités

```mermaid
flowchart TB
  P[Pièces et relevés] --> IA[IA : proposition]
  P --> C[Programme : contrôle]
  IA --> E{Écart ?}
  C --> E
  E -->|Oui| H[Personne : examen]
  E -->|Non| V[Personne : validation]
  H --> V
  V --> L[Logiciel comptable]
```

L'IA propose. Un contrôle simple vérifie les montants de la même façon chaque mois. Une personne décide. Dans notre essai fictif, le contrôle a trouvé 850 € à la banque et 805 € dans le journal : une inversion de chiffres facile à manquer.

## Choisir ce que l'on confie

| Travail | IA | Contrôle |
|---|---|---|
| Lire une facture | Oui | Total et TVA recalculés |
| Proposer un compte | Oui | Règle interne |
| Rapprocher la banque | Oui | Programme indépendant |
| Valider une écriture | Non | Personne habilitée |

## Prévoir la sortie dès l'entrée

Une dépendance se crée quand les règles n'existent plus que dans l'outil. Conservez donc les règles de classement, les exemples et les corrections dans un document lisible. Testez l'export avant la signature, et non le jour du départ.

## Ce que l'architecte doit formaliser

1. Les données transmises et leur lieu de traitement.
2. Les seuils qui déclenchent un examen.
3. La trace de chaque validation.
4. Le format et la fréquence des exports.
5. L'accord de l'expert-comptable.

## Exemple de décision d'architecture

| Rubrique | Contenu |
|---|---|
| Contexte | Rapprochement mensuel |
| Décision | IA pour proposer, programme pour contrôler, personne pour valider |
| Raison | Deux méthodes différentes réduisent le risque d'erreur commune |
| Conséquence | Une étape de contrôle est conservée |
| Révision | Après trois clôtures |

## À retenir

L'IA peut préparer le travail. Elle ne porte ni la validation ni la responsabilité.

Pour pratiquer, suivez le lab 30.

## Vidéos connexes

- Reel 2, **Un PDF scanné lu sans carte graphique** (extraire le texte d'une facture et contrôler les montants)
- Reel 10, **Changer de modèle sans changer d'outil** (garder la liberté de changer de fournisseur)

**Sources :** [annonce de ChatGPT for Accounting, Dataconomy](https://dataconomy.com/2026/11/19/openai-launches-chatgpt-for-accounting-with-finance/). Cet article ne remplace pas l'avis d'un expert-comptable.
