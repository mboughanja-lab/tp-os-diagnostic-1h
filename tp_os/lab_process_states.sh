#!/bin/bash
# ------------------------------------------------------------
# TP Diagnostic Système - Mission 1
# Lance 4 scénarios de processus et les laisse vivre 45 secondes.
# Chaque scénario a un NOM reconnaissable par ps : sim_...
# ------------------------------------------------------------
cd "$(dirname "$0")" || exit 1
mkdir -p bin

# Les "personnages" : des liens vers des programmes standard,
# renommés pour être faciles à repérer dans ps.
ln -sf "$(command -v sleep)"   bin/sim_bloque_io
ln -sf "$(command -v yes)"     bin/sim_actif_cpu
ln -sf "$(command -v sleep)"   bin/sim_fils_zombie
ln -sf "$(command -v sleep)"   bin/sim_fils_orphelin
ln -sf "$(command -v bash)"    bin/sim_pere_orphelin
ln -sf "$(command -v python3)" bin/sim_pere_zombie

echo "=== Superviseur : PID $$ (PPID des 4 scénarios) ==="

# Scénario 1 : processus bloqué en attente (il dort 60 s)
bin/sim_bloque_io 60 &
echo "sim_bloque_io      PID $!"

# Scénario 2 : processus qui calcule en continu
bin/sim_actif_cpu > /dev/null &
echo "sim_actif_cpu      PID $!"

# Scénario 3 : père qui crée un fils court et ne l'attend JAMAIS (35 s)
bin/sim_pere_zombie -c '
import subprocess, time
subprocess.Popen(["bin/sim_fils_zombie", "1"])   # fils : vit 1 seconde
time.sleep(35)                                     # le père ne fait aucun wait()
' &
echo "sim_pere_zombie   PID $!  (son fils vit 1 s)"

# Scénario 4 : père qui meurt à t = 8 s, laissant son fils vivant
bin/sim_pere_orphelin -c 'bin/sim_fils_orphelin 40 & sleep 8; exit 0' &
echo "sim_pere_orphelin PID $!  (meurt à t = 8 s)"

echo "=== Les scénarios tournent. Fin automatique à t = 45 s. ==="
sleep 45
echo "=== t = 45 s : le superviseur arrête tous les scénarios ==="
pkill -f 'bin/sim_'
echo "=== Fin ==="
