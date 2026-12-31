

#!/usr/bin/env python3
"""Lab 5A - Défi : effet de anti_entropie() sur Magasin(3, 1, 1)."""
from replication import Magasin

avant, apres = 0, 0
for g in range(1000):
    m = Magasin(3, 1, 1, g)
    m.ecrire("solde", 100)
    m.tomber(1)
    m.tomber(2)
    m.ecrire("solde", 150)
    m.revenir(1)
    m.revenir(2)
    avant += m.lire("solde") != 150
    m.anti_entropie()
    apres += m.lire("solde") != 150

print(f"Sans anti-entropie : {avant} / 1000 lectures périmées")
print(f"Avec anti-entropie : {apres} / 1000 lectures périmées")
