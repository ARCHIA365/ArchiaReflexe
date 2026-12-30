# Lab 33 : contrôler les droits de quatre connecteurs

À la fin de ce lab, vous saurez écrire un registre et contrôler un fichier de configuration MCP.

**Durée :** 45 minutes. **Niveau :** intermédiaire. **Prérequis :** Python 3.10 ou une version plus récente.

**Règle du lab.** Le programme lit le fichier de configuration sans lancer les connecteurs. N'écrivez jamais une vraie clé dans un exemple.

**Scénario.** ARCHIA365 veut ajouter quatre outils à son assistant : recherche, extraction, navigateur et documentation.

## Étape 1. Préparer le poste

Placez les fichiers du lab dans un dossier, puis ouvrez un terminal dans ce dossier. Vérifiez que Python répond avec `python --version`. Sur macOS ou Linux, la commande peut être `python3`. Aucune bibliothèque supplémentaire n'est nécessaire.

## Étape 2. Écrire le besoin

Ouvrez `registre_connecteurs.csv`. Complétez le responsable et la date de revue pour chaque connecteur.

## Étape 3. Contrôler la configuration

```
python auditer_connecteurs.py exemple.mcp.json
```

Résultat de notre essai :

```
recherche
  - service distant : vos demandes sortent du poste
  - secret écrit en clair : Authorization
extraction
  - version non figée
navigateur
  - version non figée
documentation
  - service distant : vos demandes sortent du poste
5 point(s) à examiner.
```

## Étape 4. Corriger le secret

Remplacez la valeur écrite en clair par une variable, par exemple `${RECHERCHE_JETON}`. Enregistrez la vraie valeur dans le gestionnaire de secrets de votre poste.

## Étape 5. Figer les versions

Remplacez `@latest` par un numéro de version que vous avez vérifié. Notez-le dans le registre.

## Étape 6. Limiter le navigateur

Utilisez un profil isolé, sans compte personnel. La documentation de Playwright MCP précise que la liste des origines autorisées ne constitue pas une barrière de sécurité.

## Étape 7. Supprimer

Retirez un connecteur inutilisé. Relancez le contrôle et vérifiez que l'assistant fonctionne encore.

## Exercice

Un connecteur demande un accès en écriture à tous vos documents pour en lire un seul. Que faites-vous ?

**Correction.** Vous refusez cet accès. Cherchez un droit en lecture seule, limité à un dossier. Si ce choix n'existe pas, utilisez un autre outil ou un document fictif.

## Critères de réussite

- Chaque connecteur possède un responsable
- Aucun secret n'est écrit en clair
- Les versions sont figées
- Une date de revue est fixée

## Vidéos connexes

- Reel 4, **Donnez les pouvoirs de Gemini à Claude Code** (relier un second modèle et gouverner le connecteur)
- Reel 11, **Installer un skill Claude en toute confiance** (lire un skill avant de l'installer)

**Périmètre du test.** Les programmes ont été exécutés sous Linux le 30 décembre 2026 avec les fichiers fictifs fournis. Les quatre connecteurs réels n'ont pas été lancés. Le service de recherche de l'exemple est fictif.

**Sources :** [dépôt Context7](https://github.com/upstash/context7), [dépôt Firecrawl MCP](https://github.com/firecrawl/firecrawl-mcp-server) et [dépôt Playwright MCP](https://github.com/microsoft/playwright-mcp).
