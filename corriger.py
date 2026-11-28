#!/usr/bin/env python3
import json
import sys
from pathlib import Path

BAREME_PAR_QUESTION = 20.0 / 24.0

CORRIGE_SIMPLE = {
    "Q1": "B",
    "Q2": "C",
    "Q3": "B",
    "Q4": "C",
    "Q5": "B",
    "Q6": "B",
    "Q7": "3",
    "Q8": "1",
    "Q9": "2",
    "Q10": "B",
    "Q11": "C",
    "Q12": "B",
    "Q13": "B",
    "Q14": "C",
    "Q15": "B",
    "Q16": "B",
    "Q17": "B",
    "Q18": "C",
    "Q19": "-1",
    "Q20": "0",
    "Q21": "DCAEB",
    "Q24": "220",
}

# Valeurs attendues pour Q22 (dates de fin) et Q23 (attente moyenne)
# Remplacez les valeurs ci-dessous par votre corrigé de référence.
GRILLE_ATTENDUE = {
    "FCFS": {
        "Q22_FCFS_P1": "12",
        "Q22_FCFS_P2": "15",
        "Q22_FCFS_P3": "20",
        "Q22_FCFS_P4": "22",
        "Q23_FCFS_ATT_MOY": "8.75",
    },
    "SJF": {
        "Q22_SJF_P1": "22",
        "Q22_SJF_P2": "5",
        "Q22_SJF_P3": "12",
        "Q22_SJF_P4": "7",
        "Q23_SJF_ATT_MOY": "5.25",
    },
    "SRTF": {
        "Q22_SRTF_P1": "22",
        "Q22_SRTF_P2": "5",
        "Q22_SRTF_P3": "14",
        "Q22_SRTF_P4": "8",
        "Q23_SRTF_ATT_MOY": "5.25",
    },
    "RR": {
        "Q22_RR_P1": "22",
        "Q22_RR_P2": "8",
        "Q22_RR_P3": "19",
        "Q22_RR_P4": "14",
        "Q23_RR_ATT_MOY": "8.75",
    },
}


def norm_num(val: str) -> str:
    return val.strip().replace(",", ".").upper()


def comparer_valeur(recu: str, attendu: str) -> bool:
    r = norm_num(recu)
    a = norm_num(attendu)
    if r == a:
        return True
    try:
        return abs(float(r) - float(a)) < 1e-6
    except ValueError:
        return False


def main() -> None:
    fichier = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("reponses.json")
    if not fichier.exists():
        print("Fichier reponses.json introuvable. Note : 0 / 20")
        sys.exit(0)

    rep = json.loads(fichier.read_text(encoding="utf-8"))
    bonnes = 0.0
    total_items = len(CORRIGE_SIMPLE) + 8  # 22 questions simples + 4 lignes Q22 + 4 lignes Q23

    for qid, attendu in CORRIGE_SIMPLE.items():
        if comparer_valeur(str(rep.get(qid, "")), attendu):
            bonnes += 1.0

    for algo, champs in GRILLE_ATTENDUE.items():
        q22_keys = [k for k in champs if k.startswith("Q22_")]
        q23_key = [k for k in champs if k.startswith("Q23_")][0]

        q22_ok = sum(1 for k in q22_keys if comparer_valeur(str(rep.get(k, "")), champs[k]))
        bonnes += q22_ok / len(q22_keys)

        if comparer_valeur(str(rep.get(q23_key, "")), champs[q23_key]):
            bonnes += 1.0

    note = round((bonnes / total_items) * 20.0, 2)
    print(f"Score brut : {bonnes:.2f} / {total_items}")
    print(f"Note finale : {note} / 20")


if __name__ == "__main__":
    main()
