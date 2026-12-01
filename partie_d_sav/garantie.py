import json
from pathlib import Path
from datetime import date
from langchain_core.tools import tool


@tool
def consulter_garantie(numero_serie: str) -> str:
    """Vérifie la garantie d'un appareil par son numéro de série."""

    chemin = Path(__file__).parent / "garanties.json"

    with chemin.open(encoding="utf-8") as fichier:
        garanties = json.load(fichier)

    appareil = garanties.get(numero_serie.strip().upper())

    if appareil is None:
        return "Numéro de série introuvable."

    fin = date.fromisoformat(appareil["fin_garantie"])

    statut = "Active" if date.today() <= fin else "Expirée"

    return (
        f"Appareil : {appareil['appareil']}\n"
        f"Fin de garantie : {fin}\n"
        f"Statut : {statut}"
    )


if __name__ == "__main__":
    print(consulter_garantie.invoke({
        "numero_serie": "PX200-0042"
    }))