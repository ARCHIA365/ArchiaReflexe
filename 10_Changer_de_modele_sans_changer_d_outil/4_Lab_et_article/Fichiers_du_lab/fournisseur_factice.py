"""Faux fournisseur de modèle, compatible OpenAI. Il répond toujours la même chose
et affiche les messages reçus. Usage : python fournisseur_factice.py NOM PORT [panne]"""
import json
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

nom, port = sys.argv[1], int(sys.argv[2])
panne = "panne" in sys.argv[3:]


class Reponse(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def envoyer(self, code, contenu, type_contenu="application/json"):
        donnees = contenu.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", type_contenu)
        self.send_header("Content-Length", str(len(donnees)))
        self.end_headers()
        self.wfile.write(donnees)

    def do_GET(self):
        self.envoyer(200, json.dumps({"object": "list", "data": [{"id": "modele-test", "object": "model"}]}))

    def do_POST(self):
        corps = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or "{}")
        messages = corps.get("messages", [])
        dernier = messages[-1].get("content", "") if messages else ""
        if isinstance(dernier, list):
            dernier = " ".join(p.get("text", "") for p in dernier)
        print(f"[{nom}] reçu : {dernier[-200:]}", flush=True)
        if panne:
            print(f"[{nom}] répond : erreur 503", flush=True)
            return self.envoyer(503, json.dumps({"error": {"message": "Service indisponible"}}))
        texte = f"Réponse du fournisseur {nom}."
        base = {"id": "test", "created": 0, "model": "modele-test"}
        if corps.get("stream"):
            morceaux = [
                {**base, "object": "chat.completion.chunk", "choices": [{"index": 0, "delta": {"role": "assistant", "content": texte}, "finish_reason": None}]},
                {**base, "object": "chat.completion.chunk", "choices": [{"index": 0, "delta": {}, "finish_reason": "stop"}], "usage": {"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15}},
            ]
            flux = "".join(f"data: {json.dumps(m)}\n\n" for m in morceaux) + "data: [DONE]\n\n"
            return self.envoyer(200, flux, "text/event-stream")
        self.envoyer(200, json.dumps({**base, "object": "chat.completion", "choices": [{"index": 0, "message": {"role": "assistant", "content": texte}, "finish_reason": "stop"}], "usage": {"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15}}))


print(f"[{nom}] prêt sur le port {port}" + (" (en panne)" if panne else ""), flush=True)
ThreadingHTTPServer(("127.0.0.1", port), Reponse).serve_forever()
