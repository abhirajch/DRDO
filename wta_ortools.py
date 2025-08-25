# wta_ortools.py
import pandas as pd
from ortools.sat.python import cp_model
import argparse

def load_data(weapons_csv, targets_csv, probs_csv):
    W = pd.read_csv(weapons_csv)
    T = pd.read_csv(targets_csv)
    P = pd.read_csv(probs_csv)
    return W, T, P

def run_cp_sat(W, T, P):
    weapons = list(W['weapon_id'])
    targets = list(T['target_id'])
    ammo = {row.weapon_id: int(row.ammo) for row in W.itertuples()}
    value = {row.target_id: float(row.value) for row in T.itertuples()}
    Pdict = {(r.weapon_id, r.target_id): float(r.kill_prob) for r in P.itertuples()}
    rdict = {(r.weapon_id, r.target_id): int(r.in_range) for r in P.itertuples()} if 'in_range' in P.columns else {k:1 for k in Pdict}

    model = cp_model.CpModel()
    x = {}
    for w in weapons:
        for t in targets:
            if rdict.get((w,t),1) == 1:
                x[(w,t)] = model.NewBoolVar(f"x_{w}_{t}")
            else:
                x[(w,t)] = model.NewConstant(0)

    # Ammo constraints
    for w in weapons:
        model.Add(sum(x[(w,t)] for t in targets) <= ammo[w])

    # Objective: linear coefficients must be integer -> scale
    scale = 1000
    objective_terms = []
    for (w,t), var in x.items():
        coeff = int(round(Pdict.get((w,t),0) * value[t] * scale))
        if coeff != 0:
            objective_terms.append((var, coeff))

    model.Maximize(sum(var * coeff for var, coeff in objective_terms))
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = 30.0
    status = solver.Solve(model)

    assignments = []
    obj = None
    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        obj = solver.ObjectiveValue() / scale
        for (w,t), var in x.items():
            if solver.Value(var) == 1:
                assignments.append((w,t))
    return assignments, obj

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--weapons', default='sample_data/weapons.csv')
    parser.add_argument('--targets', default='sample_data/targets.csv')
    parser.add_argument('--probs', default='sample_data/probabilities.csv')
    args = parser.parse_args()

    W, T, P = load_data(args.weapons, args.targets, args.probs)
    assignments, obj = run_cp_sat(W, T, P)
    print('Objective (expected value approx):', obj)
    print('Assignments:')
    for a in assignments:
        print(a[0], '->', a[1])
