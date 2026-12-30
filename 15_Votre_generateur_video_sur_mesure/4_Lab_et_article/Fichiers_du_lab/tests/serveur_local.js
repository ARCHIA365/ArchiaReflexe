// Application locale avec un faux service et un budget en mémoire. Ouvrez http://localhost:3000
import { createServer } from "node:http";
import { readFileSync } from "node:fs";
import { budgetMemoire } from "../lib/budget.js";
import { creerVideo, suivreVideo } from "../lib/videos.js";
import { demarrerFauxService } from "./faux_service.js";

Object.assign(process.env, { OPENROUTER_API_KEY: "cle-fictive", CODE_ACCES: "code-de-test-1234", MODELE_VIDEO: "modele/fictif", PRIX_MAX_PAR_SECONDE: "0.10", DUREE_MAX: "5" });
process.env.OPENROUTER_BASE_URL = (await demarrerFauxService()).base;
const budget = budgetMemoire(2);

createServer(async (q, r) => {
  if (!q.url.startsWith("/api/videos")) {
    r.writeHead(200, { "Content-Type": "text/html; charset=utf-8" });
    return r.end(readFileSync(new URL("../public/index.html", import.meta.url)));
  }
  const morceaux = [];
  for await (const m of q) morceaux.push(m);
  const requete = new Request(`http://localhost${q.url}`, { method: q.method, headers: { "x-code-acces": q.headers["x-code-acces"] ?? "" }, body: q.method === "POST" ? Buffer.concat(morceaux) : undefined });
  const reponse = q.method === "POST" ? await creerVideo(requete, budget) : await suivreVideo(requete, budget);
  r.writeHead(reponse.status, Object.fromEntries(reponse.headers));
  r.end(Buffer.from(await reponse.arrayBuffer()));
  console.log(q.method, reponse.status, `budget utilisé : ${budget.total().toFixed(2)} $`);
}).listen(3000, "127.0.0.1", () => console.log("Application : http://localhost:3000"));
