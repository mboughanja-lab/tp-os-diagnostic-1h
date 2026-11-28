#!/usr/bin/env python3
import json
from pathlib import Path

FICHIER_SORTIE = Path("reponses.json")

QUESTIONS_QCM = {
    "Q1": ["A", "B", "C", "D"],
    "Q2": ["A", "B", "C", "D"],
    "Q3": ["A", "B", "C", "D"],
    "Q4": ["A", "B", "C", "D"],
    "Q5": ["A", "B", "C", "D"],
    "Q6": ["A", "B", "C", "D"],
    "Q10": ["A", "B", "C", "D"],
    "Q11": ["A", "B", "C", "D"],
    "Q12": ["A", "B", "C", "D"],
    "Q13": ["A", "B", "C", "D"],
    "Q14": ["A", "B", "C", "D"],
    "Q15": ["A", "B", "C", "D"],
    "Q16": ["A", "B", "C", "D"],
    "Q17": ["A", "B", "C", "D"],
    "Q18": ["A", "B", "C", "D"],
}

QUESTIONS_LIBRES = [
    "Q7", "Q8", "Q9", "Q19", "Q20", "Q21", "Q24",
    "Q22_FCFS_P1", "Q22_FCFS_P2", "Q22_FCFS_P3", "Q22_FCFS_P4", "Q23_FCFS_ATT_MOY",
    "Q22_SJF_P1", "Q22_SJF_P2", "Q22_SJF_P3", "Q22_SJF_P4", "Q23_SJF_ATT_MOY",
    "Q22_SRTF_P1", "Q22_SRTF_P2", "Q22_SRTF_P3", "Q22_SRTF_P4", "Q23_SRTF_ATT_MOY",
    "Q22_RR_P1", "Q22_RR_P2", "Q22_RR_P3", "Q22_RR_P4", "Q23_RR_ATT_MOY",
]


def demander_qcm(qid: str, options: list[str], actuel: str) -> str:
    while True:
        val = input(f"{qid} ({'/'.join(options)}) [{actuel or '-'}]: ").strip().upper()
        if not val and actuel in options:
            return actuel
        if val in options:
            return val
        print("Réponse invalide. Entrez A, B, C ou D.")


def main() -> None:
    data = json.loads(FICHIER_SORTIE.read_text(encoding="utf-8")) if FICHIER_SORTIE.exists() else {}

    print("=== Feuille de réponses TP OS (1h) ===")
    print("Appuyez sur Entrée pour conserver la valeur entre crochets.\n")

    for qid, opts in QUESTIONS_QCM.items():
        data[qid] = demander_qcm(qid, opts, str(data.get(qid, "")))

    for qid in QUESTIONS_LIBRES:
        actuel = str(data.get(qid, ""))
        val = input(f"{qid} [{actuel or '-'}]: ").strip()
        data[qid] = val if val else actuel

    FICHIER_SORTIE.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"\nRéponses enregistrées dans {FICHIER_SORTIE}. Pensez à faire un commit/push avant la fin.")


if __name__ == "__main__":
    main()
