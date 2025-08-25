# wta_ilp.py
import pandas as pd
import pulp
import argparse

def load_data(weapons_csv, targets_csv, probs_csv):
    W = pd.read_csv(weapons_csv)
    T = pd.read_csv(targets_csv)
    P = pd.read_csv(probs_csv)
    return W, T, P

def run_ilp(W, T, P, solver=None):
    weapons = list(W['weapon_id'])
    targets = list(T['target_id'])

    # build dictionaries
    ammo = {row.weapon_id: int(row.ammo) for row in W.itertuples()}
    value = {row.target_id: float(row.value) for row in T.itertuples()}
    Pdict = {(r.weapon_id, r.target_id): float(r.kill_prob) for r in P.itertuples()}
    rdict = {(r.weapon_id, r.target_id): int(r.in_range) for r in P.itertuples()} if 'in_range' in P.columns else {k:1 for k in Pdict}

    prob = pulp.LpProblem('WTA', pulp.LpMaximize)
    x = pulp.LpVariable.dicts('x', (weapons, targets), lowBound=0, upBound=1, cat='Binary')

    # Objective
    prob += pulp.lpSum([x[w][t] * Pdict.get((w,t),0) * value[t] for w in weapons for t in targets])

    # Ammo constraints
    for w in weapons:
        prob += pulp.lpSum([x[w][t] for t in targets]) <= ammo[w]

    # Range constraints
    for w in weapons:
        for t in targets:
            prob += x[w][t] <= rdict.get((w,t),1)

    # Solve
    if solver:
        prob.solve(solver)
    else:
        prob.solve()

    assignments = []
    for w in weapons:
        for t in targets:
            try:
                val = pulp.value(x[w][t])
            except Exception:
                val = None
            if val == 1:
                assignments.append((w,t))
    objective = pulp.value(prob.objective)
    return assignments, objective

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--weapons', default='sample_data/weapons.csv')
    parser.add_argument('--targets', default='sample_data/targets.csv')
    parser.add_argument('--probs', default='sample_data/probabilities.csv')
    args = parser.parse_args()

    W, T, P = load_data(args.weapons, args.targets, args.probs)
    assignments, obj = run_ilp(W, T, P)
    print('Objective (expected value):', obj)
    print('Assignments:')
    for a in assignments:
        print(a[0], '->', a[1])
