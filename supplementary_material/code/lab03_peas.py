import random
random.seed(12)

class SmartLabEnv:
    def __init__(self, steps: int = 30):
        self.occupied = [i % 6 < 4 for i in range(steps)]  # True 4 steps, False 2 steps

    def sense(self, t: int) -> bool:
        if not self.occupied[t]:
            return False
        return random.random() > 0.25  # 25% sensor miss when someone sits quietly

def run_sim(agent_type: str):
    env = SmartLabEnv(30)
    timer, score = 0, 0
    for t in range(30):
        percept = env.sense(t)
        if agent_type == "reflex":
            ac_on = percept
        else:
            timer = 2 if percept else max(0, timer - 1)
            ac_on = timer > 0
        if env.occupied[t] and ac_on:
            score += 2
        elif env.occupied[t] and not ac_on:
            score -= 3   # Comfort penalty
        elif not env.occupied[t] and ac_on:
            score -= 1   # Energy waste
    return score

if __name__ == "__main__":
    print("Simple Reflex PEAS Score :", run_sim("reflex"))
    print("Model-Based PEAS Score   :", run_sim("model"))
