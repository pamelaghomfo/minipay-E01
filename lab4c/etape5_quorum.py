
import argparse
from raft_sim import Cluster

ap = argparse.ArgumentParser()
ap.add_argument("--noeuds", type=int, default=3)
ap.add_argument("--graine", type=int, default=7)
args = ap.parse_args()

c = Cluster(n=args.noeuds, graine=args.graine, verbeux=True)
c.crash(1)
c.crash(2)
c.run(2000)

res_auto = c.submit("cmd_sans_quorum")
res_force = c.submit("cmd_forcee_n0", vers=0)
c.run(1000)

print("\nLeader élu :", c.leader())
print("Soumission normale :", res_auto)
print("Soumission forcée vers N0 :", res_force)
print("Commandes validées :", c.commandes_validees())
for nd in c.noeuds:
    print(
        f"N{nd.i} {nd.etat:<8} vivant={nd.vivant} "
        f"terme={nd.terme} journal={nd.journal} validé={nd.commit}"
    )
print("Violations de sûreté :", c.invariants() or "aucune")
