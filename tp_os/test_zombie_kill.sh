#!/bin/bash
# ------------------------------------------------------------
# TP Diagnostic Système - Mission 1, étape C
# Tente de "tuer" le zombie sim_fils_zombie, puis constate.
# À lancer pendant que lab_process_states.sh tourne (t < 35 s).
# ------------------------------------------------------------
Z=$(pgrep -x sim_fils_zombie)
if [ -z "$Z" ]; then
  echo "Aucun sim_fils_zombie trouvé : le TP est-il lancé ? (t < 35 s)"; exit 1
fi
echo "PID du zombie : $Z"
echo; echo "--- AVANT ---";   ps -o pid,ppid,stat,args -p "$Z"
echo; echo "--- kill $Z ---";    kill "$Z";    echo "code retour de kill : $?"
sleep 1; ps -o pid,ppid,stat,args -p "$Z"
echo; echo "--- kill -9 $Z ---"; kill -9 "$Z"; echo "code retour de kill -9 : $?"
sleep 1; ps -o pid,ppid,stat,args -p "$Z"
echo; echo "--- /proc/$Z/status ---"; grep -E 'State|PPid' /proc/"$Z"/status
