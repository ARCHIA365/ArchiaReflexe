# Lab 12 : retrouver une règle de calcul avec REA

À la fin de ce lab, vous saurez analyser une application livrée, retrouver une règle, la vérifier et contrôler ce que vos propres logiciels révèlent.

**Durée :** 60 minutes. **Niveau :** intermédiaire. **Prérequis :** Node.js 22.23.4, 24.22.1 ou une version plus récente de la même série, et Python 3.

**Cadre légal.** Analysez uniquement un logiciel que vous possédez ou que vous êtes autorisé à examiner. Relisez la licence et demandez l'avis d'un juriste en cas de doute. Ce lab utilise une petite application écrite pour l'exercice.

**Scénario.** ARCHIALEARN utilise une ancienne application de devis. Le code source est perdu. Il faut retrouver la règle de remise avant de la remplacer.

## Étape 1. Préparer un dossier isolé

Copiez le contenu de « Fichiers du lab » dans un dossier de test. N'ouvrez pas encore le dossier `devis_source` : il contient la solution.

Installez REA dans ce dossier :

```
npm init -y
npm install rea-agents@7.2.0
npx rea --help
```

## Étape 2. Observer l'application sans l'analyser

```
node devis_livre/dist/devis.js
```

Résultat : `Total du devis : 1656 euros`. Pour 6 sessions à 300 euros, le montant normal est de 1 800 euros. Une remise de 144 euros est donc appliquée.

## Étape 3. Lancer l'analyse

```
npx rea analyze-javascript-application devis_livre --json --detail summary --evidence_output preuve.json
```

REA lit le programme sans l'exécuter. Le fichier `preuve.json` contient les preuves. Ouvrez-le avec un éditeur de texte et recherchez `api.archialearn.example`.

Vous retrouvez l'adresse du service d'envoi. Cette information n'apparaissait pas à l'écran.

## Étape 4. Lire la règle

Ouvrez `devis_livre/dist/devis.js`. Repérez cette partie :

```
e>=10?r*.15:e>=5?r*.08:0
```

Traduisez-la :

- à partir de 10 sessions, 15 % de remise
- à partir de 5 sessions, 8 % de remise
- sinon, aucune remise

Si vous utilisez un assistant, demandez-lui la preuve de chaque règle et la liste de ce qui reste inconnu.

## Étape 5. Vérifier avec l'application d'origine

```
python comparer_regle.py
```

Le programme compare sept cas, dont les valeurs situées juste avant et juste après chaque seuil. Résultat attendu : `Règle confirmée sur ces cas.`

## Étape 6. Séparer les faits et les questions

Complétez ce tableau :

| Élément | Preuve | Statut |
|---|---|---|
| Remise de 8 % à partir de 5 sessions | Code et sept cas vérifiés | Fait |
| Remise de 15 % à partir de 10 sessions | Code et sept cas vérifiés | Fait |
| Il s'agit d'une remise de fidélité | Aucune preuve dans le programme livré | Question à poser au métier |

Ouvrez maintenant `devis_source/src/remise.js`. L'explication s'y trouvait, dans un commentaire. Elle a disparu à la livraison.

## Étape 7. Contrôler ce que vous livrez

Le dossier `devis_livre_avec_source` contient un fichier de mise au point, oublié à la livraison.

```
npx rea audit-release-exposure devis_livre --json > rapport_1.json
npx rea audit-release-exposure devis_livre_avec_source --json > rapport_2.json
python lire_audit.py rapport_1.json
python lire_audit.py rapport_2.json
```

Dans le second rapport, la ligne `javascript.source_map_sources` indique **EXPOSÉ**, avec une gravité élevée. Le fichier `.map` contient tout le code d'origine, commentaires compris.

## Étape 8. Nettoyer

Supprimez le dossier de test. REA garde aussi des preuves dans un cache personnel. Consultez sa documentation avant de le vider.

## Exercice

La règle est confirmée sur sept cas. Peut-on écrire que l'ancienne application n'applique aucune autre règle ?

**Correction.** Non. Les cas vérifiés confirment les seuils connus. Une autre règle peut dépendre du client, de la date ou d'un paramètre non testé. Notez ce point parmi les inconnues.

## Critères de réussite

- Le droit d'analyser a été vérifié
- L'adresse du service a été retrouvée
- La règle est confirmée sur les sept cas
- Le fichier de mise au point a été signalé

## Dépannage

| Symptôme | Cause probable | Action |
|---|---|---|
| Version de Node.js refusée | Version trop ancienne | Installer une version indiquée dans les prérequis |
| `preuve.json` existe déjà | REA n'écrase pas une preuve | Choisir un autre nom |
| État « Inconnu » dans le rapport | Contrôle impossible sur ce format | Ne pas le lire comme une absence de risque |

## Vidéos connexes

- Reel 28, **Reconstruire une application : que peut-on copier ?** (distinguer la fonction, le code et la marque)
- Reel 32, **Voir son application avant de la modifier** (mesurer l'effet d'un changement)

**Périmètre du test.** Toutes les commandes des étapes 2, 3, 5 et 7 ont été exécutées sous Linux le 29 décembre 2026, avec REA 7.2.0. L'utilisation avec un assistant et l'installation sous Windows n'ont pas été testées.

**Sources :** [dépôt officiel REA](https://github.com/morluto/rea), licence MIT, et ses [règles d'usage responsable](https://github.com/morluto/rea/blob/main/DISCLAIMER.md).
