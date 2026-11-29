import json
from pathlib import Path

fichier_de_taches = Path("taches.json")

Taches_initiales = [
    {"titre": "Faire du sport", "terminer":False},
    {"titre": "Preparer de la nourriture", "terminer": False},
    {"titre": "Faire une sieste", "terminer":False}
]

def charger_taches() ->  list[dict]:
    if not fichier_de_taches.exists():
        sauvegarder_taches(Taches_initiales)
        return [tache.copy() for tache in Taches_initiales]
    
    with fichier_de_taches.open("r", encoding="utf-8") as f:
        return json.load(f)

def sauvegarder_taches(taches: list[dict]) -> None:
    with fichier_de_taches.open("w", encoding="utf-8") as f:
        json.dump(taches, f, ensure_ascii=False, indent=2)
    