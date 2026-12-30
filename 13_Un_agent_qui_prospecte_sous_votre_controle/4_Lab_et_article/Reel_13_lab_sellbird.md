# Lab 13 : configurer un agent de prospection sans envoi

À la fin de ce lab, vous saurez installer Sellbird, bloquer l'envoi, tester une liste de refus et préparer un registre de prospection.

**Durée :** 60 minutes. **Niveau :** intermédiaire. **Prérequis :** Git et Python 3.11 ou une version plus récente.

**Règle du lab.** Utilisez seulement les contacts fictifs fournis. Ne connectez aucune boîte mail. Ne modifiez pas l'état de pause.

**Scénario.** ARCHIALEARN étudie un agent pour présenter ses formations à des entreprises. Avant tout usage réel, l'équipe vérifie les garde-fous.

## Étape 1. Installer dans un environnement isolé

```
git clone https://github.com/ethanplusai/sellbird.git
cd sellbird
```

Sous Windows, dans PowerShell :

```
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e .
```

Sous macOS ou Linux :

```
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
```

## Étape 2. Mettre l'envoi en pause

```
sellbird sending pause
sellbird sending status
```

Résultat attendu : `Sending: PAUSED`.

## Étape 3. Vérifier la validation humaine

Ouvrez le fichier `sellbird.yaml` et recherchez `require_approval`. La valeur doit être `true`. Chaque message attend alors votre accord.

## Étape 4. Tester des adresses inexistantes

Copiez `prospects_fictifs.csv` dans le dossier `sellbird`, puis lancez :

```
sellbird import prospects_fictifs.csv
```

Dans notre essai, aucune personne n'a été ajoutée. L'outil a contrôlé les adresses et les a écartées, car elles n'existent pas.

## Étape 5. Tester la liste de refus

Une personne de Studio Orme ne souhaite pas être contactée. Ajoutez son entreprise à la liste de refus **avant** l'import :

```
sellbird suppressions add studio-orme.example
sellbird suppressions list
sellbird import --no-check prospects_fictifs.csv
```

L'option `--no-check` ignore le contrôle des adresses. Elle sert ici à observer la suite avec des contacts fictifs.

| Contact | Résultat de notre essai |
|---|---|
| Atelier Nova | Ajouté, adresse non vérifiée |
| Cabinet Delta | Ajouté, adresse non vérifiée |
| Studio Orme | Écarté par la liste de refus |

L'outil précise qu'il n'envoie jamais de message à une adresse non vérifiée.

## Étape 6. Contrôler que rien ne peut partir

```
sellbird status
sellbird outbox
```

Vérifiez trois points :

- aucun contact prêt pour un message
- aucun message en attente
- envoi toujours en pause

## Étape 7. Adapter les règles à votre situation

L'outil rappelle surtout la règle américaine de l'adresse postale. Pour la France, complétez avec les règles de la CNIL :

| Public | Règle générale | À préparer |
|---|---|---|
| Professionnel | Information et opposition possible | Origine, raison et moyen de refus |
| Particulier | Accord préalable, sauf exceptions | Preuve de l'accord |

Rédigez une phrase de refus en français, par exemple :

```
Vous ne souhaitez plus recevoir nos messages ? Répondez simplement « non merci ».
```

Consultez les [pages de la CNIL](https://cnil.fr/fr/la-prospection-commerciale) et votre délégué à la protection des données. Les règles changent selon les pays et les situations.

## Étape 8. Remplir le registre

Ouvrez `registre_prospection.csv`. Pour chaque contact, notez l'origine de la donnée, la raison du message, la décision et le responsable. Si vous ne pouvez pas expliquer pourquoi vous écrivez à cette personne, ne lui écrivez pas.

## Exercice

Une personne répond « non merci ». Trois mois plus tard, un collègue importe une nouvelle liste qui contient son adresse. Que doit-il se passer ?

**Correction.** La personne doit rester exclue. La liste de refus doit être commune à toute l'équipe, contrôlée à chaque import et à chaque envoi. Gardez seulement les informations nécessaires pour respecter ce refus.

## Critères de réussite

- L'envoi est resté en pause pendant tout le lab
- Les adresses inexistantes ont été écartées
- Le contact refusé n'a pas été importé
- Le registre contient une raison ou une décision pour chaque contact

## Dépannage

| Symptôme | Cause probable | Action |
|---|---|---|
| Commande `sellbird` introuvable | Environnement non activé | Refaire l'activation de l'étape 1 |
| Activation refusée sous PowerShell | Politique d'exécution | Demander à votre administrateur |
| Contacts déjà présents | Étape 5 lancée deux fois | Vérifier le nombre avec `sellbird status` |

## Vidéos connexes

- Reel 37, **Tester une idée avec des clients simulés** (simuler pour préparer, interroger pour décider)
- Reel 34, **Une IA dessine une maison : qui valide le plan ?** (contrôler les mesures et consulter un professionnel)

**Périmètre du test.** Les étapes 1 à 6 ont été exécutées sous Linux le 29 décembre 2026, avec trois contacts fictifs, sans boîte mail et sans assistant connecté. La recherche d'entreprises, la rédaction, l'envoi et l'installation sous Windows n'ont pas été testés. Ce lab ne remplace pas un avis juridique.

**Sources :** [dépôt officiel Sellbird](https://github.com/ethanplusai/sellbird), licence AGPL 3.0, et [CNIL, prospection commerciale](https://cnil.fr/fr/la-prospection-commerciale).
