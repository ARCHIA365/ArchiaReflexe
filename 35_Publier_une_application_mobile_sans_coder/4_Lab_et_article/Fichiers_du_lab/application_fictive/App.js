const API_KEY = "valeur-fictive-123456";
export function creerCompte(adresse) {
  return fetch("https://api.exemple.test/comptes", { method: "POST", headers: { "x-api-key": API_KEY }, body: adresse });
}
