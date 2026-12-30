import { timingSafeEqual } from "node:crypto";

const BASE = () => process.env.OPENROUTER_BASE_URL ?? "https://openrouter.ai/api/v1";
const json = (code, contenu) => Response.json(contenu, { status: code });
const entetes = () => ({ Authorization: `Bearer ${process.env.OPENROUTER_API_KEY}`, "Content-Type": "application/json" });

function autorise(requete) {
  const attendu = Buffer.from(process.env.CODE_ACCES ?? "");
  const recu = Buffer.from(requete.headers.get("x-code-acces") ?? "");
  return attendu.length >= 12 && attendu.length === recu.length && timingSafeEqual(attendu, recu);
}

export async function creerVideo(requete, budget) {
  if (!autorise(requete)) return json(401, { erreur: "Code d'accès refusé." });
  let corps;
  try { corps = await requete.json(); } catch { return json(400, { erreur: "Demande illisible." }); }
  const description = String(corps?.description ?? "").trim();
  const duree = Number(corps?.duree);
  if (description.length < 10 || description.length > 600) return json(400, { erreur: "La description doit contenir de 10 à 600 caractères." });
  if (!Number.isInteger(duree) || duree < 1 || duree > Number(process.env.DUREE_MAX ?? 5)) return json(400, { erreur: "Durée non autorisée." });

  const prix = Number(process.env.PRIX_MAX_PAR_SECONDE);
  if (!(prix > 0)) return json(500, { erreur: "Prix maximal non configuré." });
  const reservation = await budget.reserver(duree * prix);
  if (!reservation) return json(402, { erreur: "Budget atteint. Aucune vidéo n'a été lancée." });

  let reponse;
  try {
    reponse = await fetch(`${BASE()}/videos`, {
      method: "POST",
      headers: entetes(),
      body: JSON.stringify({ model: process.env.MODELE_VIDEO, prompt: description, duration: duree, aspect_ratio: "9:16" }),
    });
  } catch {
    // Réponse perdue : la vidéo a peut-être été lancée. La réservation est conservée.
    return json(502, { erreur: "Réponse du service non reçue. Vérifiez votre compte avant de relancer." });
  }
  if (!reponse.ok) {
    await budget.liberer(reservation);
    return json(502, { erreur: "Le service vidéo a refusé la demande." });
  }
  const travail = await reponse.json();
  await budget.lier(reservation, travail.id);
  return json(202, { id: travail.id, etat: travail.status });
}

export async function suivreVideo(requete, budget) {
  if (!autorise(requete)) return json(401, { erreur: "Code d'accès refusé." });
  const id = new URL(requete.url).searchParams.get("id") ?? "";
  if (!/^[\w-]{1,100}$/.test(id)) return json(400, { erreur: "Identifiant incorrect." });
  if (new URL(requete.url).searchParams.get("contenu") === "1") {
    const fichier = await fetch(`${BASE()}/videos/${id}/content`, { headers: entetes() });
    if (!fichier.ok) return json(502, { erreur: "Vidéo indisponible." });
    return new Response(fichier.body, { headers: { "Content-Type": "video/mp4", "Cache-Control": "private, no-store" } });
  }
  const reponse = await fetch(`${BASE()}/videos/${id}`, { headers: entetes() });
  if (!reponse.ok) return json(502, { erreur: "Suivi indisponible." });
  const travail = await reponse.json();
  if (travail.status === "completed" && typeof travail.usage?.cost === "number") await budget.solder(id, travail.usage.cost);
  if (["failed", "cancelled", "expired"].includes(travail.status)) await budget.solder(id, travail.usage?.cost ?? 0);
  return json(200, { id, etat: travail.status, cout: travail.usage?.cost ?? null });
}
