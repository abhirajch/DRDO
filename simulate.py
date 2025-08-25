# simulate.py
import random, time
import pandas as pd
from wta_ilp import run_ilp, load_data
from wta_ga import WTAGA

def random_scenario(m, n):
    weapons = []
    targets = []
    probs = []
    for i in range(m):
        weapons.append({'weapon_id': f'W{i+1}', 'weapon_type':'Generic', 'ammo':1, 'range_km':100})
    for j in range(n):
        targets.append({'target_id': f'T{j+1}', 'value': random.randint(10,150), 'latitude':0.0, 'longitude':0.0, 'required_damage_threshold':0.5})
    for w in weapons:
        for t in targets:
            probs.append({'weapon_id': w['weapon_id'], 'target_id': t['target_id'], 'kill_prob': round(random.random(),2), 'in_range':1})
    return pd.DataFrame(weapons), pd.DataFrame(targets), pd.DataFrame(probs)

def test_once(m,n):
    W,T,P = random_scenario(m,n)
    start = time.time()
    assign_ilp, obj_ilp = run_ilp(W,T,P)
    t_ilp = time.time() - start

    start = time.time()
    ga = WTAGA(W,T,P, pop_size=60, gens=80)
    best, score = ga.run()
    t_ga = time.time() - start

    return {'m':m,'n':n,'obj_ilp':obj_ilp,'time_ilp':t_ilp,'obj_ga':score,'time_ga':t_ga}

if __name__ == '__main__':
    results = []
    for (m,n) in [(5,5),(10,10),(20,20)]:
        results.append(test_once(m,n))
    print(results)
