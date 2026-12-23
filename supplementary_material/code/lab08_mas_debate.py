def proposer_convenience(round_id: int) -> dict:
    return {"slot": "10:00 AM" if round_id == 1 else "02:00 PM", "reason": "Avoids morning commute clash"}

def proposer_capacity(round_id: int) -> dict:
    return {"slot": "02:00 PM", "reason": "All 60 lab terminals free at 02:00 PM"}

def judge_agent(a: dict, b: dict) -> str:
    if a["slot"] == b["slot"]:
        return f"CONSENSUS REACHED: Schedule at {a['slot']}."
    return f"CONFLICT: {a['slot']} vs {b['slot']} -> Requesting round 2."

if __name__ == "__main__":
    for r in (1, 2):
        pa, pb = proposer_convenience(r), proposer_capacity(r)
        print(f"Round {r}:", judge_agent(pa, pb))
