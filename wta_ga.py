# wta_ga.py
import random
import pandas as pd

class WTAGA:
    def __init__(self, W, T, P, pop_size=100, gens=200, pmut=0.1, pcross=0.8):
        self.W = W
        self.T = T
        self.P = P
        self.pop_size = pop_size
        self.gens = gens
        self.pmut = pmut
        self.pcross = pcross
        self.weapons = list(W['weapon_id'])
        self.targets = list(T['target_id'])
        self.Pdict = {(r.weapon_id, r.target_id): float(r.kill_prob) for r in P.itertuples()}
        self.value = {row.target_id: float(row.value) for row in T.itertuples()}
        self.rdict = {(r.weapon_id, r.target_id): int(r.in_range) for r in P.itertuples()} if 'in_range' in P.columns else {k:1 for k in self.Pdict}

    def random_chromosome(self):
        chrom = []
        for w in self.weapons:
            possible = [t for t in self.targets if self.rdict.get((w,t),1)==1]
            if not possible:
                chrom.append(None)
            else:
                chrom.append(random.choice(possible + [None]))
        return chrom

    def fitness(self, chrom):
        total = 0.0
        for i,w in enumerate(self.weapons):
            t = chrom[i]
            if t is None: continue
            total += self.Pdict.get((w,t),0) * self.value[t]
        return total

    def mutate(self, chrom):
        i = random.randrange(len(chrom))
        w = self.weapons[i]
        possibles = [t for t in self.targets if self.rdict.get((w,t),1)==1]
        chrom[i] = random.choice(possibles + [None])

    def crossover(self, a, b):
        pt = random.randrange(1, len(a))
        return a[:pt] + b[pt:], b[:pt] + a[pt:]

    def run(self):
        pop = [self.random_chromosome() for _ in range(self.pop_size)]
        for g in range(self.gens):
            pop = sorted(pop, key=lambda c: self.fitness(c), reverse=True)
            nextgen = pop[:max(1,int(0.1*self.pop_size))]  # elitism
            while len(nextgen) < self.pop_size:
                if random.random() < self.pcross:
                    a = random.choice(pop[:max(1,int(0.5*self.pop_size))])
                    b = random.choice(pop[:max(1,int(0.5*self.pop_size))])
                    c1, c2 = self.crossover(a,b)
                else:
                    c1 = random.choice(pop[:max(1,int(0.5*self.pop_size))]).copy()
                    c2 = random.choice(pop[:max(1,int(0.5*self.pop_size))]).copy()
                if random.random() < self.pmut:
                    self.mutate(c1)
                if random.random() < self.pmut:
                    self.mutate(c2)
                nextgen += [c1, c2]
            pop = nextgen[:self.pop_size]
        best = max(pop, key=self.fitness)
        return best, self.fitness(best)

if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--weapons', default='sample_data/weapons.csv')
    parser.add_argument('--targets', default='sample_data/targets.csv')
    parser.add_argument('--probs', default='sample_data/probabilities.csv')
    args = parser.parse_args()

    W = pd.read_csv(args.weapons)
    T = pd.read_csv(args.targets)
    P = pd.read_csv(args.probs)
    ga = WTAGA(W, T, P, pop_size=80, gens=150)
    best, score = ga.run()
    print('GA expected value (score):', score)
    for w, t in zip(ga.weapons, best):
        print(w, '->', t)
