"""Partitionnement par hachage : modulo versus anneau de hachage cohérent (avec nœuds virtuels)."""
import bisect, hashlib


def h(texte):
    return int(hashlib.md5(texte.encode()).hexdigest(), 16)


def modulo(noeuds, cle):
    return noeuds[h(cle) % len(noeuds)]


class Anneau:
    def __init__(self, noeuds=(), virtuels=100):
        self.virtuels, self.points, self.proprietaire = virtuels, [], {}
        for n in noeuds: self.ajouter(n)

    def ajouter(self, noeud):
        for k in range(self.virtuels):
            p = h("%s#%d" % (noeud, k)); self.proprietaire[p] = noeud
            bisect.insort(self.points, p)

    def retirer(self, noeud):
        for k in range(self.virtuels):
            p = h("%s#%d" % (noeud, k)); self.proprietaire.pop(p, None)
            i = bisect.bisect_left(self.points, p)
            if i < len(self.points) and self.points[i] == p: self.points.pop(i)

    def responsable(self, cle):
        i = bisect.bisect(self.points, h(cle)) % len(self.points)
        return self.proprietaire[self.points[i]]

    def repliques(self, cle, k):
        """Renvoie les k nœuds physiques distincts successifs sur l'anneau."""
        if not self.points or k <= 0:
            return []
        nb_noeuds = len(set(self.proprietaire.values()))
        cible = min(k, nb_noeuds)
        i = bisect.bisect(self.points, h(cle)) % len(self.points)
        resultat, vus = [], set()
        while len(resultat) < cible:
            noeud = self.proprietaire[self.points[i]]
            if noeud not in vus:
                vus.add(noeud)
                resultat.append(noeud)
            i = (i + 1) % len(self.points)
        return resultat
