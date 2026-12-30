# Lab 3 : cadrer un développement avec Superpowers

À la fin de ce lab, vous saurez installer Superpowers dans Claude Code, valider une conception et vérifier une règle métier par un test.

**Durée :** 60 minutes. **Niveau :** intermédiaire. **Prérequis :** Claude Code connecté à votre compte, Git et Node.js 22.

**Scénario.** ARCHIFRIDAYS veut une petite application de rendez-vous. Une règle est essentielle : deux clients ne peuvent pas réserver le même créneau.

## Étape 1. Préparer un dossier vide

```
mkdir agenda-archifridays
cd agenda-archifridays
git init
claude
```

## Étape 2. Installer l'extension

Dans Claude Code, saisissez :

```
/plugin install superpowers@claude-plugins-official
```

Fermez la session, puis relancez `claude`. Vérifiez l'installation depuis le terminal :

```
claude plugin list
```

Lors de notre test, la version installée était la 7.0.2.

## Étape 3. Décrire le besoin, pas la technique

Copiez cette demande :

```
Je veux une petite application de prise de rendez-vous pour ARCHIFRIDAYS.
Un client choisit un créneau de 30 minutes.
Deux clients ne peuvent pas réserver le même créneau.
Commence par me poser tes questions. N'écris pas de code avant mon accord.
```

L'extension est conçue pour poser des questions, puis proposer une conception. Répondez avec des règles précises.

| Question à trancher | Exemple de réponse |
|---|---|
| Un rendez-vous peut-il commencer quand le précédent se termine ? | Oui |
| Un chevauchement partiel est-il accepté ? | Non |
| Faut-il conserver les données après fermeture ? | Pas dans cette première version |

## Étape 4. Relire la conception

Avant de donner votre accord, vérifiez quatre points :

- Chaque règle métier est écrite en français simple
- Les cas de refus sont décrits
- Ce qui est hors périmètre est nommé
- Aucune donnée personnelle réelle n'est utilisée

## Étape 5. Observer le cycle de test

Voici les tests attendus pour la règle principale. Vous pouvez les exécuter seul, sans assistant. Créez `package.json` :

```
{"name":"rdv","type":"module","scripts":{"test":"node --test"}}
```

Puis `rdv.test.js` :

```js
import test from 'node:test';
import assert from 'node:assert/strict';
import { creerAgenda } from './rdv.js';

test('refuse deux rendez-vous à la même heure', () => {
  const agenda = creerAgenda();
  agenda.reserver('2027-01-11T09:00', 30, 'Client A');
  assert.equal(agenda.reserver('2027-01-11T09:00', 30, 'Client B').ok, false);
});

test('refuse un chevauchement partiel', () => {
  const agenda = creerAgenda();
  agenda.reserver('2027-01-11T09:00', 30, 'Client A');
  assert.equal(agenda.reserver('2027-01-11T09:15', 30, 'Client B').ok, false);
});

test('accepte un rendez-vous quand le précédent se termine', () => {
  const agenda = creerAgenda();
  agenda.reserver('2027-01-11T09:00', 30, 'Client A');
  assert.equal(agenda.reserver('2027-01-11T09:30', 30, 'Client B').ok, true);
});
```

Commencez par une version volontairement incomplète, `rdv.js` :

```js
export function creerAgenda() {
  return { reserver: () => ({ ok: true }) };
}
```

Lancez `npm test`. Les deux tests de refus échouent : c'est le résultat recherché. Remplacez ensuite `rdv.js` :

```js
export function creerAgenda() {
  const rendezVous = [];
  return {
    reserver(debutIso, dureeMinutes, client) {
      const debut = new Date(debutIso).getTime();
      const fin = debut + dureeMinutes * 60_000;
      const conflit = rendezVous.some((r) => debut < r.fin && fin > r.debut);
      if (conflit) return { ok: false, motif: 'Créneau déjà réservé' };
      rendezVous.push({ debut, fin, client });
      return { ok: true };
    },
  };
}
```

Relancez `npm test`. Les trois tests réussissent.

## Étape 6. Contrôler avant de fusionner

```
git status
git log --oneline
git diff main
```

Vérifiez la branche utilisée et les fichiers modifiés. Gardez la fusion sous votre responsabilité.

## Exercice

ARCHIFRIDAYS ferme de 12 h à 14 h. Écrivez d'abord la règle en une phrase, puis le test, puis le code.

**Correction.** Exemple de règle : « Un rendez-vous ne peut pas chevaucher la pause de 12 h à 14 h. » Le test doit refuser un rendez-vous de 30 minutes à 11 h 45 et accepter celui de 14 h.

## Critères de réussite

- La conception a été validée avant le code
- Le test a échoué avant de réussir
- Les règles sont compréhensibles par une personne non technique
- La fusion a été décidée par vous

## Dépannage

| Symptôme | Cause probable | Action |
|---|---|---|
| L'extension ne se déclenche pas | Session ouverte avant l'installation | Fermer puis relancer Claude Code |
| Le code arrive sans question | Demande jugée simple | Rappeler « pose tes questions avant de coder » |
| La consommation augmente | Méthode complète sur une petite tâche | Réserver la méthode aux changements importants |
| `Cannot use import statement` | `package.json` absent | Reprendre l'étape 5 |

## Vidéos connexes

- Reel 32, **Voir son application avant de la modifier** (mesurer l'effet d'un changement)
- Reel 38, **Un site web en deux minutes : et après ?** (contrôler une page avant de la publier)

**Périmètre du test.** L'installation de l'extension et l'étape 5 ont été exécutées sous Linux le 29 décembre 2026. Le dialogue des étapes 3 et 4 n'a pas été exécuté : il est décrit d'après la documentation du projet, et vos questions pourront différer.

**Source :** [dépôt officiel Superpowers](https://github.com/obra/superpowers), licence MIT.
