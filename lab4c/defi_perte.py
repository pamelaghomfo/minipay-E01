
import argparse
import random
from statistics import mean
from raft_sim import Cluster, LATENCE_MIN, LATENCE_MAX


class ClusterAvecPerte(Cluster):
    def __init__(self, n=5, graine=1, verbeux=False, perte=0.0):
        super().__init__(n=n, graine=graine, verbeux=verbeux)
        self.perte = perte
        self.rng_perte = random.Random(graine + 10_000)

    def envoyer(self, a, b, m):
        if not self.communiquent(a, b):
            return
        if self.rng_perte.random() < self.perte:
            return
        delai = self.rng.randint(LATENCE_MIN, LATENCE_MAX)
        self.file.append((self.t + delai, a, b, m))


def evaluer(perte: float, noeuds: int, nb_graines: int):
    temps = []
    violations = []
    for graine in range(1, nb_graines + 1):
        c = ClusterAvecPerte(n=noeuds, graine=graine, verbeux=False, perte=perte)
        while c.leader() is None and c.t < 10_000:
            c.run(1)
        if c.leader() is not None:
            temps.append(c.t)
        violations.extend(c.invariants())
    return temps, violations


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--perte", type=float, default=0.2)
    ap.add_argument("--noeuds", type=int, default=5)
    ap.add_argument("--graines", type=int, default=20)
    args = ap.parse_args()

    for taux in (0.0, args.perte):
        temps, violations = evaluer(taux, args.noeuds, args.graines)
        print(
            f"Perte {taux * 100:4.0f}% ({len(temps)}/{args.graines} graines élues) : "
            f"moyenne = {mean(temps):.1f} ms | min = {min(temps)} ms | max = {max(temps)} ms | "
            f"violations = {violations or 'aucune'}"
        )
