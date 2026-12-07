"""Vérification numérique complète des exercices de TDACO (Ex 1 : TSP, Ex 2 : Sac à dos)."""

from fractions import Fraction
import itertools

# ============================================================
# EXERCICE 1 : ACO pour TSP à 4 villes (A, B, C, D)
# ============================================================
cities = ["A", "B", "C", "D"]
dist = {
    ("A", "B"): 6, ("B", "A"): 6,
    ("A", "C"): 5, ("C", "A"): 5,
    ("A", "D"): 8, ("D", "A"): 8,
    ("B", "C"): 4, ("C", "B"): 4,
    ("B", "D"): 4, ("D", "B"): 4,
    ("C", "D"): 5, ("D", "C"): 5,
}


def tour_length(tour):
    return sum(dist[(tour[i], tour[(i + 1) % len(tour)])] for i in range(len(tour)))


def transition_probs(curr, unvisited, tau, alpha, beta):
    weights = {}
    for j in unvisited:
        edge = tuple(sorted((curr, j)))
        eta = 1.0 / dist[(curr, j)]
        weights[j] = (tau[edge] ** alpha) * (eta ** beta)
    total = sum(weights.values())
    return {j: w / total for j, w in weights.items()}


print("=== EXERCICE 1 : Tous les cycles hamiltoniens possibles (n=4) ===")
seen_cycles = set()
for perm in itertools.permutations(["B", "C", "D"]):
    tour = ("A",) + perm
    rev = ("A",) + perm[::-1]
    canon = min(tour, rev)
    if canon not in seen_cycles:
        seen_cycles.add(canon)
        print(f"Cycle { ' - '.join(canon) } - A : L = {tour_length(canon)}")

print("\n=== EXERCICE 1 : Probabilités à l'Itération 1 (tau_0 = 1) ===")
tau0 = {tuple(sorted(e)): 1.0 for e in itertools.combinations(cities, 2)}
for label, beta in [("a & c (beta=1)", 1), ("b (beta=5)", 5)]:
    print(f"\nConfig {label} depuis chaque ville de départ (toutes non visitées):")
    for start in cities:
        unvis = [c for c in cities if c != start]
        p = transition_probs(start, unvis, tau0, alpha=1, beta=beta)
        print(f"  Depuis {start}: " + ", ".join(f"P({start}->{k})={v:.4f}" for k, v in p.items()))

print("\n=== EXERCICE 1 : Trace déterministe (choix max-probabilité, 4 fourmis A,B,C,D) ===")
# Choix greedy à l'itération 1 :
# Fourmi 1 (A): A->C (5) -> B (4) -> D (4) -> A (8), L = 21
# Fourmi 2 (B): tie B->C (4) et B->D (4).
#   Branche 1 (B->D->C->A->B): L = 4+5+5+6 = 20 (optimal)
#   Branche 2 (B->C->A->D->B): L = 4+5+8+4 = 21
# Fourmi 3 (C): C->B (4) -> D (4) -> A (8) -> C (5), L = 21
# Fourmi 4 (D): D->B (4) -> C (4) -> A (5) -> D (8), L = 21
tours_it1 = [
    (["A", "C", "B", "D"], 21),
    (["B", "D", "C", "A"], 20),
    (["C", "B", "D", "A"], 21),
    (["D", "B", "C", "A"], 21),
]
Q = 20.0
edge_deposit = {tuple(sorted(e)): 0.0 for e in itertools.combinations(cities, 2)}
for tour, L in tours_it1:
    assert tour_length(tour) == L
    for i in range(4):
        e = tuple(sorted((tour[i], tour[(i + 1) % 4])))
        edge_deposit[e] += Q / L

print("Dépôts totaux sum(Q/L_k) par arête après itération 1:")
for e, dep in edge_deposit.items():
    print(f"  {e[0]}-{e[1]}: {dep:.6f}")

for rho in [1e-3, 1e-2, 1e-1]:
    print(f"\n--- Mise à jour phéromones pour rho = {rho} ---")
    tau1 = {e: (1 - rho) * 1.0 + edge_deposit[e] for e in edge_deposit}
    for e, val in tau1.items():
        print(f"  tau({e[0]}-{e[1]}) = {val:.6f}")
    for cfg_name, alpha, beta in [("a", 1, 1), ("b", 1, 5), ("c", 5, 1)]:
        pA = transition_probs("A", ["B", "C", "D"], tau1, alpha, beta)
        print(f"  Iter 2 depuis A [config {cfg_name}: alpha={alpha}, beta={beta}]: "
              + ", ".join(f"P(A->{k})={v:.4f}" for k, v in pA.items()))

# ============================================================
# EXERCICE 2 : ACO pour sélection de modules (Sac à dos 0-1)
# ============================================================
print("\n=== EXERCICE 2 : Énumération des 2^5 = 32 combinaisons ===")
credits = {1: 8, 2: 5, 3: 2, 4: 7, 5: 4}
hours = {1: 24, 2: 20, 3: 30, 4: 40, 5: 12}
cap = 50

feasible = []
for bits in itertools.product([0, 1], repeat=5):
    tot_h = sum(hours[i + 1] * bits[i] for i in range(5))
    tot_c = sum(credits[i + 1] * bits[i] for i in range(5))
    if tot_h <= cap:
        chosen = [i + 1 for i in range(5) if bits[i] == 1]
        feasible.append((chosen, tot_h, tot_c))

feasible.sort(key=lambda x: (-x[2], x[1]))
print(f"Nombre total de solutions candidates : {2**5} ; Solutions réalisables : {len(feasible)}")
for chosen, th, tc in feasible:
    print(f"  Modules {chosen}: VH={th}h, Crédits={tc}")

print("\n=== EXERCICE 2 Q4b : Distances et probabilités depuis le module 1 ===")
ratios = {i: Fraction(hours[i], credits[i]) for i in range(1, 6)}
dists_from_1 = {j: abs(ratios[1] - ratios[j]) + 1 for j in range(2, 6)}
for j, d in dists_from_1.items():
    print(f"  h_{j}/c_{j} = {ratios[j]} ({float(ratios[j]):.4f}), d(1,{j}) = {d} ({float(d):.4f})")

alpha = beta = tau0_ex2 = 2
# Cas 1 : candidats réalisables uniquement (24 + h_j <= 50 => j in {2, 5})
feasible_after_1 = [j for j in range(2, 6) if hours[1] + hours[j] <= cap]
w_feas = {j: (tau0_ex2 ** alpha) * ((1 / dists_from_1[j]) ** beta) for j in feasible_after_1}
sum_w_feas = sum(w_feas.values())
print("\nCas 1 (candidats réalisables uniquement {2, 5}, car M3=30h et M4=40h dépassent 50h):")
for j in range(2, 6):
    if j in w_feas:
        p = w_feas[j] / sum_w_feas
        print(f"  P(1->{j}) = {p} = {float(p):.6f}")
    else:
        print(f"  P(1->{j}) = 0 (non réalisable : {hours[1]}+{hours[j]}={hours[1]+hours[j]} > {cap})")

# Cas 2 : formule appliquée sur tous les modules {2, 3, 4, 5}
w_all = {j: (tau0_ex2 ** alpha) * ((1 / dists_from_1[j]) ** beta) for j in range(2, 6)}
sum_w_all = sum(w_all.values())
print("\nCas 2 (formule brute sur tous les modules {2, 3, 4, 5} sans filtrage préalable):")
for j in range(2, 6):
    p = w_all[j] / sum_w_all
    print(f"  P(1->{j}) = {float(p):.6f} (fraction exacte: {p})")
