#!/bin/bash
# ------------------------------------------------------------
# TP Diagnostic Système - Mission 1, bonus
# Simule un démon mal conçu : un père qui crée N fils courts
# et ne fait JAMAIS wait(). Les zombies s'accumulent pendant 60 s.
# Usage : ./zombies_en_masse.sh [N]     (N = 300 par défaut)
# ------------------------------------------------------------
N=${1:-300}
echo "Démon défectueux : création de $N fils sans wait() pendant 60 s..."
python3 - "$N" <<'PY'
import os, sys, time
n = int(sys.argv[1])
for _ in range(n):
    if os.fork() == 0:
        os._exit(0)                  # fils très court, jamais attendu
print("Fils créés. Observez dans un autre terminal (60 s).", flush=True)
time.sleep(60)
PY
echo "Le père est terminé : les zombies sont adoptés puis récoltés."
