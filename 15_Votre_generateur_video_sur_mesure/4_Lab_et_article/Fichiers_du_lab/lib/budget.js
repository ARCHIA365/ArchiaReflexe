// Budget conservé par Supabase. Les fonctions SQL sont dans supabase.sql.
async function appeler(fonction, parametres) {
  const reponse = await fetch(`${process.env.SUPABASE_URL}/rest/v1/rpc/${fonction}`, {
    method: "POST",
    headers: { apikey: process.env.SUPABASE_SECRET_KEY, "Content-Type": "application/json" },
    body: JSON.stringify(parametres),
  });
  if (!reponse.ok) throw new Error(`Budget indisponible (${reponse.status})`);
  const texte = await reponse.text();
  return texte ? JSON.parse(texte) : null;
}

export const budgetSupabase = {
  reserver: (montant) => appeler("reserver_budget", { p_montant: montant }),
  lier: (reservation, travail) => appeler("lier_travail", { p_reservation: reservation, p_travail: travail }),
  solder: (travail, cout) => appeler("solder_travail", { p_travail: travail, p_cout: cout }),
  liberer: (reservation) => appeler("liberer_reservation", { p_reservation: reservation }),
};

// Budget en mémoire, pour les essais locaux uniquement.
export function budgetMemoire(plafond) {
  const lignes = new Map();
  let suivant = 1;
  const total = () => [...lignes.values()].reduce((s, l) => s + l.montant, 0);
  return {
    total,
    async reserver(montant) {
      if (total() + montant > plafond + 1e-9) return null;
      const id = String(suivant++);
      lignes.set(id, { montant, travail: null });
      return id;
    },
    async lier(reservation, travail) { lignes.get(reservation).travail = travail; },
    async solder(travail, cout) {
      for (const l of lignes.values()) if (l.travail === travail) l.montant = cout;
    },
    async liberer(reservation) { lignes.delete(reservation); },
  };
}
