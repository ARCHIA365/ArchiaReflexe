// Faux service vidéo : aucun appel extérieur, aucune dépense.
import { createServer } from "node:http";
export function demarrerFauxService(port = 0) {
  const journal = { demandes: 0, mode: "normal" };
  const travaux = new Map();
  const serveur = createServer((q, r) => {
    const envoyer = (code, objet) => { r.writeHead(code, { "Content-Type": "application/json" }); r.end(JSON.stringify(objet)); };
    if (q.headers.authorization !== `Bearer ${process.env.OPENROUTER_API_KEY}`) return envoyer(401, {});
    if (q.method === "POST") {
      let texte = "";
      q.on("data", (d) => (texte += d));
      q.on("end", () => {
        if (journal.mode === "refus") return envoyer(400, { error: {} });
        journal.demandes++;
        if (journal.mode === "coupure") return q.socket.destroy();
        const id = `job-${journal.demandes}`;
        travaux.set(id, { duree: JSON.parse(texte).duration, lectures: 0 });
        envoyer(202, { id, status: "pending", polling_url: `/videos/${id}` });
      });
      return;
    }
    const [, , id, contenu] = q.url.split("/");
    const t = travaux.get(id);
    if (!t) return envoyer(404, {});
    if (contenu) { r.writeHead(200, { "Content-Type": "video/mp4" }); return r.end("video fictive"); }
    if (journal.mode === "echec") return envoyer(200, { id, status: "failed", error: "fictif" });
    if (t.lectures++ === 0) return envoyer(200, { id, status: "in_progress" });
    envoyer(200, { id, status: "completed", usage: { cost: t.duree * 0.08 } });
  });
  return new Promise((ok) => serveur.listen(port, "127.0.0.1", () => ok({ journal, serveur, base: `http://127.0.0.1:${serveur.address().port}` })));
}
