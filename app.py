from flask import Flask, jsonify, render_template, request
from stockage import charger_taches, sauvegarder_taches
from todo import ajouter_taches, supprimer_taches, terminer_tache

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.get("/api/taches")
def api_liste_taches():
    return jsonify(charger_taches())


@app.post("/api/taches")
def api_ajouter_tache():
    donnees = request.get_json(silent=True) or {}
    titre = str(donnees.get("titre", ""))
    titre_propre = titre.strip()
    if not titre_propre:
        return jsonify({"erreur": "Le titre est vide ou mal formaté."}), 400

    taches = charger_taches()
    ajouter_taches(taches, titre)
    return jsonify(taches[-1]), 201


@app.patch("/api/taches/<int:numero>")
def api_terminer_tache(numero: int):
    taches = charger_taches()
    if not (1 <= numero <= len(taches)):
        return jsonify({"erreur": "Numéro de tâche invalide."}), 404

    terminer_tache(taches, numero)
    return jsonify(taches[numero - 1])


@app.delete("/api/taches/<int:numero>")
def api_supprimer_tache(numero: int):
    taches = charger_taches()
    if not (1 <= numero <= len(taches)):
        return jsonify({"erreur": "Numéro de tâche invalide."}), 404

    supprimer_taches(taches, numero)
    return jsonify({"statut": "supprimee"})


if __name__ == "__main__":
    app.run(debug=True)