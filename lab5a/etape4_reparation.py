
#!/usr/bin/env python3
"""Lab 5A - Étape 4 : réparation à la lecture sur Magasin(3, 1, 1)."""
from replication import Magasin

m = Magasin(3, 1, 1, graine=0)
m.ecrire("solde", 100)
m.tomber(1)
m.tomber(2)
m.ecrire("solde", 150)
m.revenir(1)
m.revenir(2)

lectures = [m.lire("solde", reparation=True) for _ in range(20)]
print("Lectures (20) :", lectures)
print("Lectures périmées :", sum(1 for v in lectures if v != 150), "/ 20")
print("État final des 3 répliques :", [rep["solde"] for rep in m.rep])
