// Règle interne : la remise de fidélité commence à 5 sessions.
export function calculerRemise(sessions, montant) {
  if (sessions >= 10) return montant * 0.15;
  if (sessions >= 5) return montant * 0.08;
  return 0;
}
