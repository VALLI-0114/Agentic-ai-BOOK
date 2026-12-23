import random
random.seed(99)

STATES = [(r, c) for r in range(3) for c in range(4) if (r, c) != (1, 1)]
TERMS = {(0, 3): 1.0, (1, 3): -1.0}
DIRS = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
PERP = {"U": ["L", "R"], "D": ["L", "R"], "L": ["U", "D"], "R": ["U", "D"]}

def move(s, a):
    ns = (s[0] + DIRS[a][0], s[1] + DIRS[a][1])
    return ns if ns in STATES else s

def sample_env(s, a):
    r = random.random()
    chosen = a if r < 0.8 else (PERP[a][0] if r < 0.9 else PERP[a][1])
    ns = move(s, chosen)
    rew = TERMS[ns] if ns in TERMS else -0.04
    return ns, rew, ns in TERMS

Q = {s: {a: 0.0 for a in DIRS} for s in STATES}
alpha, gamma, eps = 0.15, 0.99, 0.25
for _ in range(1500):
    s = (2, 0)
    for _ in range(50):
        a = random.choice(list(DIRS)) if random.random() < eps else max(DIRS, key=lambda k: Q[s][k])
        ns, rew, done = sample_env(s, a)
        target = rew if done else rew + gamma * max(Q[ns].values())
        Q[s][a] += alpha * (target - Q[s][a])
        s = ns
        if done:
            break

if __name__ == "__main__":
    for r in range(3):
        row = []
        for c in range(4):
            if (r, c) == (1, 1): row.append("WALL")
            elif (r, c) in TERMS: row.append(f"{TERMS[(r,c)]:+.0f}")
            else: row.append(max(DIRS, key=lambda k: Q[(r, c)][k]))
        print(row)
