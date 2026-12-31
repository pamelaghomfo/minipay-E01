#!/usr/bin/env python3
"""Trois expériences sur la réplication. Usage : python3 demo_replication.py"""
from replication import Magasin, PrimaireSecondaires

print("\n== 2. Quorums : n=5, (5 - w) répliques manquent l'écriture, 1000 lectures ==")
for w, r in ((3, 3), (2, 4), (4, 2), (2, 3)):
    perimees = 0
    for g in range(1000):
        m = Magasin(5, w, r, g); m.ecrire("solde", 100)
        for i in range(1, 5 - w + 1):
            m.tomber(i)
        m.ecrire("solde", 150)
        for i in range(1, 5 - w + 1):
            m.revenir(i)
        perimees += m.lire("solde") != 150
    print("  w=%d r=%d (w+r=%d %s 5) : lectures périmées %4d / 1000" % (w, r, w + r, ">" if w + r > 5 else "<=", perimees))

print("\n== 3. Primaire et secondaires (retard = 100, 500, 5, 1000 et 1001 ms) ==")
for retard in (100, 500, 5, 1000, 1001):
    p = PrimaireSecondaires(retard=retard)
    p.ecrire(-200, "solde", 100)        # valeur initiale, déjà répliquée
    v = p.ecrire(0, "solde", 150)
    print(f"\n  --- retard = {retard} ms ---")
    print("  t=10 ms, lecture sur le secondaire  :", p.lire(10, "solde", sur="secondaire"))
    print("  t=10 ms, lecture sur le primaire    :", p.lire(10, "solde", sur="primaire"))
    print("  t=10 ms, secondaire avec jeton      :", p.lire(10, "solde", jeton=v))
    print("  t=1000 ms (1 s), sur le secondaire  :", p.lire(1000, "solde", sur="secondaire"))