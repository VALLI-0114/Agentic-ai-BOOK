from typing import TypedDict

class AgentState(TypedDict):
    goal: str
    plan: list[str]
    step: int
    error: str | None
    retries: int
    logs: list[str]

def plan_node(s: AgentState) -> dict:
    return {"plan": ["fetch_cgpa", "verify_drive_cutoff", "draft_noc"], "step": 0}

def execute_node(s: AgentState) -> dict:
    task = s["plan"][s["step"]]
    if task == "verify_drive_cutoff" and s["retries"] == 0:
        return {"error": "Missing branch filter in query", "logs": s["logs"] + [f"FAIL:{task}"]}
    return {"error": None, "step": s["step"] + 1, "logs": s["logs"] + [f"OK:{task}"]}

def reflect_node(s: AgentState) -> dict:
    return {"retries": s["retries"] + 1, "error": None, "logs": s["logs"] + ["REFLECT:added_branch_CSE"]}

def run_graph(goal: str, max_retries: int = 2) -> AgentState:
    st: AgentState = {"goal": goal, "plan": [], "step": 0, "error": None, "retries": 0, "logs": []}
    st.update(plan_node(st))
    while st["step"] < len(st["plan"]):
        st.update(execute_node(st))
        if st["error"]:
            if st["retries"] >= max_retries:
                st["logs"].append("ABORT:max_retries")
                break
            st.update(reflect_node(st))
    return st

if __name__ == "__main__":
    print(run_graph("Check placement NOC eligibility"))
