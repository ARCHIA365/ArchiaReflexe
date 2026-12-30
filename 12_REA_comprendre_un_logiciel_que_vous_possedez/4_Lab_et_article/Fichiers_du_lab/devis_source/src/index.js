import { calculerRemise } from "./remise.js";

export function preparerDevis(client, sessions, prixSession) {
  const montant = sessions * prixSession;
  const remise = calculerRemise(sessions, montant);
  return { client, montant, remise, total: montant - remise };
}

async function envoyerDevis(devis) {
  return fetch("https://api.archialearn.example/devis", {
    method: "POST",
    body: JSON.stringify(devis),
  });
}

const devis = preparerDevis("ARCHIFRIDAYS", 6, 300);
console.log(`Total du devis : ${devis.total} euros`);
if (process.argv.includes("--envoyer")) envoyerDevis(devis);
