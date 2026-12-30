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
