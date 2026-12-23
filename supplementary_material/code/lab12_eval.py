def rogan_gladen(p_obs: float, tpr: float, fpr: float) -> float:
    val = (p_obs - fpr) / (tpr - fpr)
    return max(0.0, min(1.0, val))

def judge_trace(answer: str, required_keyword: str) -> bool:
    return required_keyword.lower() in answer.lower()

TRIALS = [
    [True, True, True],    # Task 1: all 3 runs passed
    [True, False, True],   # Task 2: flaky (2/3 passed)
    [False, False, False], # Task 3: failed
]

if __name__ == "__main__":
    pass_at_3 = sum(any(t) for t in TRIALS) / len(TRIALS)
    pass_pow_3 = sum(all(t) for t in TRIALS) / len(TRIALS)
    p_obs_fail = 0.30  # Simulated automated judge flagged 30% failures
    p_true_fail = rogan_gladen(p_obs_fail, tpr=0.88, fpr=0.08)
    print(f"Pass@3={pass_at_3:.3f}, Pass^3={pass_pow_3:.3f}")
    print(f"Observed Judge Failure={p_obs_fail:.2f} -> Calibrated True Failure={p_true_fail:.3f}")
