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
