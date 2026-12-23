from collections import Counter
import random

random.seed(7)
DATASET = [
    ("If 3 labs need 40 students each and 25 registered, seats left?", "95"),
    ("Fee is 1200 with 10% late fine. Total payable?", "1320"),
    ("Need 75% of 40 classes. Attended 27. Classes needed?", "3"),
]

def simulate_model(mode: str, truth: str) -> tuple[str, int]:
    acc = {"zero_shot": 0.55, "few_shot": 0.72, "cot": 0.85, "self_consistency": 0.85}[mode]
    tok = {"zero_shot": 20, "few_shot": 85, "cot": 110, "self_consistency": 110}[mode]
    pred = truth if random.random() < acc else str(int(truth) + 5)
    return pred, tok

def evaluate_mode(mode: str, trials: int = 20) -> dict:
    correct, tokens = 0, 0
    for _ in range(trials):
        for _, truth in DATASET:
            if mode == "self_consistency":
                votes = []
                for _ in range(5):
                    p, t = simulate_model(mode, truth)
                    votes.append(p)
                    tokens += t
                pred = Counter(votes).most_common(1)[0][0]
            else:
                pred, t = simulate_model(mode, truth)
                tokens += t
            correct += int(pred == truth)
    total = trials * len(DATASET)
    return {"accuracy": round(correct / total, 3), "avg_tokens": round(tokens / total, 1)}

if __name__ == "__main__":
    for m in ["zero_shot", "few_shot", "cot", "self_consistency"]:
        print(f"{m:18s} -> {evaluate_mode(m)}")
