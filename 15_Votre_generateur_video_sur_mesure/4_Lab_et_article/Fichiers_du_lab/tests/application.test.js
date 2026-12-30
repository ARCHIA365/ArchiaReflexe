import test, { after, before, beforeEach } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { budgetMemoire } from "../lib/budget.js";
import { creerVideo, suivreVideo } from "../lib/videos.js";
import { demarrerFauxService } from "./faux_service.js";

let faux;
before(async () => {
  Object.assign(process.env, { OPENROUTER_API_KEY: "cle-fictive", CODE_ACCES: "code-de-test-1234", MODELE_VIDEO: "modele/fictif", PRIX_MAX_PAR_SECONDE: "0.10", DUREE_MAX: "5" });
  faux = await demarrerFauxService();
  process.env.OPENROUTER_BASE_URL = faux.base;
});
after(() => faux.serveur.close());
beforeEach(() => { faux.journal.demandes = 0; faux.journal.mode = "normal"; });

const demande = (duree = 5, code = "code-de-test-1234") => new Request("http://local/api/videos", { method: "POST", headers: { "x-code-acces": code }, body: JSON.stringify({ description: "Une salle de formation lumineuse", duree }) });
const suivi = (id, plus = "") => new Request(`http://local/api/videos?id=${id}${plus}`, { headers: { "x-code-acces": "code-de-test-1234" } });

test("sans code d'accès, rien n'est lancé", async () => {
  const r = await creerVideo(demande(5, "faux"), budgetMemoire(2));
  assert.equal(r.status, 401);
  assert.equal(faux.journal.demandes, 0);
});
test("une durée trop longue est refusée", async () => {
  assert.equal((await creerVideo(demande(60), budgetMemoire(2))).status, 400);
  assert.equal(faux.journal.demandes, 0);
});
test("dix demandes simultanées : quatre passent avec 2 dollars", async () => {
  const b = budgetMemoire(2);
  const codes = (await Promise.all(Array.from({ length: 10 }, () => creerVideo(demande(), b)))).map((r) => r.status);
  assert.equal(codes.filter((c) => c === 202).length, 4);
  assert.equal(codes.filter((c) => c === 402).length, 6);
  assert.equal(faux.journal.demandes, 4);
});
test("le coût réel remplace la réservation", async () => {
  const b = budgetMemoire(2);
  const { id } = await (await creerVideo(demande(), b)).json();
  assert.equal(b.total(), 0.5);
  await suivreVideo(suivi(id), b);
  const fin = await (await suivreVideo(suivi(id), b)).json();
  assert.equal(fin.etat, "completed");
  assert.equal(b.total(), 0.4);
  assert.equal(await (await suivreVideo(suivi(id, "&contenu=1"), b)).text(), "video fictive");
});
test("un refus du service libère la réservation", async () => {
  faux.journal.mode = "refus";
  const b = budgetMemoire(2);
  assert.equal((await creerVideo(demande(), b)).status, 502);
  assert.equal(b.total(), 0);
});
test("une réponse perdue conserve la réservation", async () => {
  faux.journal.mode = "coupure";
  const b = budgetMemoire(2);
  assert.equal((await creerVideo(demande(), b)).status, 502);
  assert.equal(b.total(), 0.5);
});
test("la page publique ne contient aucune clé", () => {
  const page = readFileSync(new URL("../public/index.html", import.meta.url), "utf8");
  assert.doesNotMatch(page, /OPENROUTER|SUPABASE|Bearer/);
});
