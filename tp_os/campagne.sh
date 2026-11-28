#!/bin/bash
# Lance un programme 5 fois de suite avec la même valeur de N.
# Usage : ./campagne.sh ./compteur_bug 50000
[ $# -ne 2 ] && { echo "Usage : $0 <programme> <N>"; exit 1; }
for i in 1 2 3 4 5; do $1 "$2"; done
