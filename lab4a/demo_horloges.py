#!/usr/bin/env python3
"""Affiche, pour un scénario de trois processus, les estampilles de Lamport et vectorielles.
Usage : python3 demo_horloges.py"""

# ==================== AJOUT DÉFI : IMPORT DES NOUVELLES FONCTIONS ====================
from horloges import lamport, vecteurs, comparer, ordre_total, verifier_causalite

TRACE = [
    ("local", 0),            # #0 : P0 local
    ("envoi", 0, "m1"),      # #1 : P0 envoie m1
    ("reception", 2, "m1"),  # #2 : P2 reçoit m1 (n'a encore rien envoyé !)
    ("local", 1),            # #3 : P1 local
    ("envoi", 1, "m2"),      # #4 : P1 envoie m2
    ("reception", 0, "m2"),  # #5 : P0 reçoit m2
    ("local", 2),            # #6 : P2 local
    ("envoi", 2, "m3"),      # #7 : P2 envoie m3
    ("reception", 1, "m3"),  # #8 : P1 reçoit m3
    ("local", 0),            # #9 : P0 local
]

L, V = lamport(TRACE, 3), vecteurs(TRACE, 3)
print("%-3s %-22s %-8s %s" % ("#", "événement", "Lamport", "vectorielle"))
for i, ev in enumerate(TRACE):
    print("%-3d %-22s %-8d %s" % (i, ev, L[i], V[i]))

print("\nPaires d'événements concurrents (vectorielles) :")
for i in range(len(TRACE)):
    for j in range(i + 1, len(TRACE)):
        if comparer(V[i], V[j]) == "concurrent":
            print("  #%d || #%d   (estampilles %d et %d : Lamport seul ne permet pas de le savoir)" % (i, j, L[i], L[j]))

# ==================== AJOUT DÉFI : AFFICHAGE DE L'ORDRE TOTAL ====================
print("\nOrdre total (Défi) :")
for idx, ev, est in ordre_total(TRACE, 3):
    print("  #%-2d %-22s (Lamport=%d, P=%d)" % (idx, ev, est, ev[1]))

# ==================== AJOUT DÉFI : VÉRIFICATION DE LA CAUSALITÉ ====================
ok, msg = verifier_causalite(TRACE, 3)
print("\nVérification causalité :", msg)
