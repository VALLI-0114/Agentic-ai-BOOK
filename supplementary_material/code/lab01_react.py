import re

def tool_attendance(student_id: str) -> str:
    db = {"22CS101": 82, "22CS102": 69}
    return f"{db.get(student_id.strip(), 0)}%"

def tool_calc(expr: str) -> str:
    allowed = set("0123456789+-*/(). ")
    if not set(expr) <= allowed:
        return "Error: disallowed expression"
    return str(eval(expr, {"__builtins__": {}}, {}))

TOOLS = {"attendance": tool_attendance, "calc": tool_calc}

def llm_policy(prompt: str) -> str:
    # Deterministic offline simulator; replace body with Ollama/API call for live LLM testing
    if "Observation: 69%" in prompt and "Observation: 6\n" not in prompt:
        return "Thought: Student has 69%, compute shortfall from 75%.\nAction: calc[75 - 69]"
    if "Observation: 6\n" in prompt:
        return "Thought: Shortfall is 6%.\nFinal Answer: 22CS102 has 69% attendance (6% short of 75%)."
    return "Thought: Check attendance for 22CS102.\nAction: attendance[22CS102]"

def run_react(goal: str, max_steps: int = 5) -> tuple[str, list[str]]:
    trace, scratch = [], f"Goal: {goal}\n"
    for step in range(1, max_steps + 1):
        out = llm_policy(scratch)
        trace.append(f"Step {step}: {out}")
        scratch += out + "\n"
        if "Final Answer:" in out:
            return out.split("Final Answer:", 1)[1].strip(), trace
        m = re.search(r"Action:\s*(\w+)\[([^\]]+)\]", out)
        if not m or m.group(1) not in TOOLS:
            return "Failed: invalid tool format", trace
        obs = TOOLS[m.group(1)](m.group(2))
        scratch += f"Observation: {obs}\n"
        trace.append(f"Observation {step}: {obs}")
    return "Stopped: step limit reached", trace

if __name__ == "__main__":
    ans, log = run_react("Is 22CS102 eligible for exams (75% rule)? If not, by how much?")
    print("\n".join(log))
    print("RESULT:", ans)
