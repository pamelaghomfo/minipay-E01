

from anneau import Anneau

cles = [f"compte-{i}" for i in range(10000)]
a = Anneau([f"n{i}" for i in range(5)], virtuels=100)

toutes_distinctes = all(
    len(a.repliques(c, 3)) == 3 and len(set(a.repliques(c, 3))) == 3
    for c in cles
)
print("3 nœuds distincts pour les 10 000 clés :", toutes_distinctes)
for c in ("compte-0", "compte-1", "compte-2"):
    print(c, "->", a.repliques(c, 3))
