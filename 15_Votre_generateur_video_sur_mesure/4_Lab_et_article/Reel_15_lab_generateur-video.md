# Lab 15 : créer un générateur vidéo avec un budget plafonné

À la fin de ce lab, vous saurez tester une application de création vidéo sans dépense, puis la publier avec OpenRouter, Vercel, Supabase et deux plafonds de budget.

**Durée :** 90 minutes. **Niveau :** intermédiaire. **Prérequis :** Node.js 22, un compte GitHub, un compte Vercel, un compte Supabase et un compte OpenRouter.

**Règle du lab.** Terminez les étapes 1 et 2 avant de créer une vraie clé. Ne placez jamais une clé dans la page web ou dans GitHub.

**Scénario.** ARCHIALEARN crée quelques vidéos de cinq secondes par mois. L'équipe veut payer à l'usage, sans dépasser deux dollars pendant l'essai.

## Étape 1. Vérifier l'application sans dépense

Ouvrez un terminal dans le dossier du lab :

```
npm test
```

Les sept contrôles utilisent un faux service vidéo. Résultat attendu : `pass 7` et `fail 0`.

## Étape 2. Essayer la page sur votre poste

```
npm run local
```

Ouvrez `http://localhost:3000`. Saisissez le code `code-de-test-1234`, une description et une durée de cinq secondes. Le faux service renvoie un fichier fictif : le lecteur reste donc vide. Lancez la demande plusieurs fois. Quand le budget est atteint, la page affiche :

```
Budget atteint. Aucune vidéo n'a été lancée.
```

Arrêtez l'application avec Ctrl + C.

## Étape 3. Créer une clé OpenRouter limitée

1. Dans OpenRouter, ouvrez la page des clés.
2. Créez une clé réservée à ce lab.
3. Fixez une limite de crédit de 2 dollars, sans renouvellement automatique.
4. Copiez la clé dans votre gestionnaire de mots de passe.

Cette limite est votre premier plafond. Elle protège votre compte même si l'application contient une erreur.

## Étape 4. Choisir un modèle et son prix maximal

Ouvrez cette adresse dans votre navigateur :

```
https://openrouter.ai/api/v1/videos/models
```

Relevez l'identifiant du modèle, les durées acceptées et le prix par seconde. Les prix changent : utilisez la valeur affichée le jour du lab.

| Élément | Exemple de calcul |
|---|---|
| Prix maximal retenu | 0,10 dollar par seconde |
| Durée | 5 secondes |
| Réservation | 0,50 dollar |
| Vidéos possibles avec 2 dollars | 4 |

Ces montants sont fictifs. Retenez le prix de la résolution la plus élevée que votre modèle peut utiliser.

## Étape 5. Préparer le budget dans Supabase

1. Créez un projet Supabase.
2. Ouvrez l'éditeur SQL.
3. Collez le contenu de `supabase.sql`, puis exécutez-le.
4. Vérifiez que la table `budget` contient la valeur `2.00`.
5. Copiez l'adresse du projet et une clé secrète.

La clé secrète contourne les règles de sécurité des lignes. Elle doit rester sur le serveur.

## Étape 6. Publier sur Vercel

1. Placez le dossier dans un dépôt GitHub privé.
2. Importez ce dépôt dans Vercel.
3. Ajoutez les variables ci-dessous et marquez les clés comme sensibles.
4. Lancez la publication.

| Variable | Contenu |
|---|---|
| `OPENROUTER_API_KEY` | Clé de l'étape 3 |
| `SUPABASE_URL` | Adresse du projet |
| `SUPABASE_SECRET_KEY` | Clé secrète |
| `CODE_ACCES` | Au moins 12 caractères |
| `MODELE_VIDEO` | Identifiant de l'étape 4 |
| `PRIX_MAX_PAR_SECONDE` | Prix avec un point décimal |
| `DUREE_MAX` | `5` |

## Étape 7. Lancer une seule vidéo

Cette étape est payante. Choisissez la durée la plus courte acceptée par le modèle et lancez une seule demande. À la fin, comparez trois valeurs :

- le coût affiché par la page
- le montant dans la table `reservations`
- la dépense affichée par OpenRouter

Les trois doivent correspondre.

## Étape 8. Arrêter proprement

Si vous ne poursuivez pas le projet, désactivez la clé OpenRouter, puis supprimez le projet Vercel et le projet Supabase.

## Exercice

La connexion se coupe juste après l'envoi de la demande. L'application ne sait pas si la vidéo a été lancée. Faut-il libérer le budget réservé ?

**Correction.** Non. La vidéo a peut-être été lancée et facturée. L'application conserve la réservation. Une personne vérifie le compte OpenRouter, puis corrige la ligne dans Supabase si aucune vidéo n'existe.

## Critères de réussite

- Les sept contrôles réussissent
- La page refuse une demande quand le budget est atteint
- La clé OpenRouter possède sa propre limite
- Aucune clé n'apparaît dans la page ou dans GitHub
- Les trois montants de l'étape 7 correspondent

## Dépannage

| Symptôme | Cause probable | Action |
|---|---|---|
| `Code d'accès refusé` | Code différent ou trop court | Vérifier `CODE_ACCES` |
| `Prix maximal non configuré` | Virgule au lieu du point | Écrire `0.10` |
| `Le service vidéo a refusé` | Durée ou format non accepté | Relire la fiche du modèle |
| Erreur 500 | Budget Supabase inaccessible | Vérifier l'adresse et la clé |

## Vidéos connexes

- Reel 43, **Surveiller sa consommation dans Claude Code** (afficher une barre d'état utile)
- Reel 35, **Publier une application mobile sans coder ?** (contrôler la sécurité avant la publication)

**Périmètre du test.** Le 29 décembre 2026, les sept contrôles ont été exécutés avec un faux service. Le script SQL a été exécuté dans une base PostgreSQL locale : quatre réservations acceptées, la cinquième refusée, et accès refusé aux rôles publics. Les étapes 3 à 8, avec de vrais comptes, n'ont pas été testées. Le code d'accès partagé convient à un essai, pas à une application ouverte au public.

**Sources :** [OpenRouter, création vidéo](https://openrouter.ai/docs/guides/overview/multimodal/video-generation), [OpenRouter, limites](https://openrouter.ai/docs/api/reference/limits), [Supabase, clés d'accès](https://supabase.com/docs/guides/api/api-keys) et [Vercel, variables sensibles](https://vercel.com/docs/environment-variables/sensitive-environment-variables).
