"""Horloges logiques : Lamport et vectorielles, sur une trace d'événements.

Une trace est une liste d'événements :
    ("local", p)                 événement interne du processus p
    ("envoi", p, m)              p envoie le message m (étiquette quelconque)
    ("reception", q, m)          q reçoit le message m
Les processus sont numérotés 0..n-1.
"""


def lamport(trace, n):
    """Retourne la liste des estampilles de Lamport, une par événement."""
    h = [0] * n
    msgs, res = {}, []
    for ev in trace:
        p = ev[1]
        if ev[0] == "reception":
            h[p] = max(h[p], msgs[ev[2]]) + 1      # règle de réception
        else:
            h[p] += 1                              # règle locale / d'envoi
            if ev[0] == "envoi":
                msgs[ev[2]] = h[p]
        res.append(h[p])
    return res


def vecteurs(trace, n):
    """Retourne la liste des horloges vectorielles (tuples), une par événement."""
    v = [[0] * n for _ in range(n)]
    msgs, res = {}, []
    for ev in trace:
        p = ev[1]
        if ev[0] == "reception":
            v[p] = [max(a, b) for a, b in zip(v[p], msgs[ev[2]])]
        v[p][p] += 1
        if ev[0] == "envoi":
            msgs[ev[2]] = list(v[p])
        res.append(tuple(v[p]))
    return res


def comparer(a, b):
    """'avant' si a -> b, 'apres' si b -> a, 'egal', sinon 'concurrent'."""
    if a == b: return "egal"
    if all(x <= y for x, y in zip(a, b)): return "avant"
    if all(x >= y for x, y in zip(a, b)): return "apres"
    return "concurrent"


# ==================== AJOUT DÉFI AVANCÉ (PARTIE 1) ====================
def ordre_total(trace, n):
    """Retourne les événements triés par (estampille de Lamport, numéro du processus)."""
    L = lamport(trace, n)
    indices = sorted(range(len(trace)), key=lambda i: (L[i], trace[i][1]))
    return [(i, trace[i], L[i]) for i in indices]


# ==================== AJOUT DÉFI AVANCÉ (PARTIE 2) ====================
def verifier_causalite(trace, n):
    """Vérifie automatiquement que l'ordre total respecte la causalité (ordre local + messages)."""
    ordre = ordre_total(trace, n)
    position = {idx_orig: rang for rang, (idx_orig, _, _) in enumerate(ordre)}

    # 1. Vérification de l'ordre interne sur chaque processus
    dernier_par_proc = {}
    for idx_orig, ev in enumerate(trace):
        p = ev[1]
        if p in dernier_par_proc:
            prev_idx = dernier_par_proc[p]
            if position[prev_idx] >= position[idx_orig]:
                return False, f"Violation locale sur P{p} : #{prev_idx} après #{idx_orig}"
        dernier_par_proc[p] = idx_orig

    # 2. Vérification de la causalité des messages (envoi avant réception)
    envois = {}
    for idx_orig, ev in enumerate(trace):
        if ev[0] == "envoi":
            envois[ev[2]] = idx_orig
        elif ev[0] == "reception":
            msg = ev[2]
            idx_envoi = envois[msg]
            if position[idx_envoi] >= position[idx_orig]:
                return False, f"Violation message '{msg}' : envoi #{idx_envoi} après réception #{idx_orig}"

    return True, "Causalité respectée à 100 % (ordre local + tous les messages)."
