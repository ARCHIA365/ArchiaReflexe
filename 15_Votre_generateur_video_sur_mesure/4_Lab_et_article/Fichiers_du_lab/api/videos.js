import { budgetSupabase } from "../lib/budget.js";
import { creerVideo, suivreVideo } from "../lib/videos.js";

export const POST = (requete) => creerVideo(requete, budgetSupabase);
export const GET = (requete) => suivreVideo(requete, budgetSupabase);
