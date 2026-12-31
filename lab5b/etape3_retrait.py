

from collections import Counter
from anneau import Anneau

cles = [f"compte-{i}" for i in range(10000)]
a = Anneau([f"n{i}" for i in range(5)], virtuels=100)
avant = {c: a.responsable(c) for c in cles}

a.retirer("n2")
apres = {c: a.responsable(c) for c in cles}

deplacees = [c for c in cles if avant[c] != apres[c]]
print(f"Clés déplacées : {len(deplacees)} / {len(cles)} ({100 * len(deplacees) / len(cles):.1f} %, idéal : {100 / 5:.1f} %)")
print("Origine des clés déplacées :", dict(Counter(avant[c] for c in deplacees)))
print("Nouvelle destination :", dict(sorted(Counter(apres[c] for c in deplacees).items())))
