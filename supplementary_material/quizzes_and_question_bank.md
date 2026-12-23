# Chapter-Wise Quizzes and Faculty Question Bank
## Agentic AI: The Rise of Autonomous Intelligence (Revised 5-Part Edition)

This companion bank supports formative quizzes, internal assessments, and end-semester examinations aligned with Bloom's Taxonomy (L1–L6) and Course Outcomes (`CO1`–`CO5`).

---

## Part I: Foundations of Agentic AI (`CO1`)

### Chapter 1: Introduction to Agentic AI
- **MCQ 1 (L1):** Which property distinguishes an Agentic AI system from a single-turn generative chatbot?
  - A) Larger token vocabulary  B) Continuous perceive–reason–plan–act–adapt loop  C) Absence of system prompts  D) Static weights only
  - **Answer:** B
- **MCQ 2 (L2):** Choosing a fixed deterministic workflow over an autonomous loop is recommended when:
  - A) The exact step sequence is known at design time  B) Unbounded exploration is needed  C) No schemas exist  D) Latency is irrelevant
  - **Answer:** A
- **Short Answer (L2, 5 Marks):** Distinguish between the symbolic/classical lineage and the neural/generative lineage of intelligent agents, explaining "conceptual retrofitting."
- **Long Answer (L5, 10 Marks):** Design an autonomy-level calibration plan (L1–L5 + HITL/HOTL/HOOTL) for an Indian university scholarship-disbursement assistant using Digital Public Infrastructure (DigiLocker/UPI).

### Chapter 2: Intelligent Agents: PEAS, Types and Architectures
- **MCQ 1 (L1):** In PEAS, which component represents the inputs an agent observes from its environment?
  - A) Performance measure  B) Environment  C) Actuators  D) Sensors
  - **Answer:** D
- **MCQ 2 (L2):** In Rodney Brooks' Subsumption Architecture, lower reactive layers:
  - A) Wait for symbolic theorem proving  B) Can inhibit/subsume higher layers for safety reflexes  C) Require BDI modal logic  D) Only run offline
  - **Answer:** B
- **Short Answer (L3, 5 Marks):** Classify an online stock-trading agent and a chess tutor across all six Russell–Norvig task environment properties.
- **Long Answer (L4, 10 Marks):** Map Rao & Georgeff's BDI attitudes (Beliefs, Desires, Intentions) onto an LLM-based agent and explain two failure hazards caused by conceptual retrofitting.

### Chapter 3: Decision-Making, Search and Planning
- **MCQ 1 (L1):** $A^*$ tree search is guaranteed optimal whenever the heuristic $h(n)$ is:
  - A) Overestimating  B) Admissible ($0 \le h(n) \le h^*(n)$)  C) Constant $h(n)=100$  D) Negative
  - **Answer:** B
- **MCQ 2 (L2):** Why do browser and API-calling agents require a POMDP formulation rather than a fully observable MDP?
  - **Answer:** Server-side state, hidden database rows, and unstated user constraints are not directly observable; the agent sees only partial observations $\Omega$.
- **Short Answer (L3, 5 Marks):** Write the Bellman Optimality Equation for $V^*(s)$ and explain each symbol.
- **Long Answer (L4, 10 Marks):** Formulate a STRIPS/PDDL domain with two actions (`verify-eligibility`, `reserve-slot`) and explain how neuro-symbolic planning bridges PDDL and LLM reasoning.

---

## Part II: LLM-Based Agents (`CO2`)

### Chapter 4: Large Language Models as the Agent Brain
- **MCQ 1 (L1):** In scaled dot-product attention, dividing $QK^\top$ by $\sqrt{d_k}$ prevents:
  - A) Tokenization overflow  B) Softmax saturation and tiny gradients  C) Cache misses  D) SQL injection
  - **Answer:** B
- **Short Answer (L2, 5 Marks):** Explain KV caching and why non-Latin Indian scripts can experience higher token counts under English-biased BPE tokenizers.
- **Long Answer (L4, 10 Marks):** Diagnose three failure modes of pure LLMs in long-horizon agents (hallucination, lost-in-the-middle, reasoning decay) and explain how neuro-symbolic hybrids mitigate them.

### Chapter 5: Prompting, Reasoning and Agentic Design Patterns
- **MCQ 1 (L2):** Which pattern decouples planning from tool observations by generating a parallel dependency graph upfront with placeholders?
  - A) ReAct  B) ReWOO  C) Zero-shot CoT  D) Intrinsic Reflection
  - **Answer:** B
- **Short Answer (L3, 5 Marks):** Contrast intrinsic self-reflection with verifier-gated Reflexion, explaining why unguided loops suffer from iteration decay.
- **Long Answer (L5, 10 Marks):** Show how the four core agentic design patterns (Reflection, Tool Use, Planning, Multi-Agent) combine inside a Campus Placement Assistant.

### Chapter 6: Memory, Knowledge and Retrieval-Augmented Generation
- **MCQ 1 (L2):** Which retrieval failure occurs when post-filtering removes restricted top-$K$ documents, leaving too few chunks for the LLM?
  - A) Advantage collapse  B) Context starvation  C) Rumination  D) Catastrophic forgetting
  - **Answer:** B
- **Short Answer (L3, 5 Marks):** Explain Reciprocal Rank Fusion (RRF) and why it outperforms raw score addition when merging BM25 and cosine similarity.
- **Long Answer (L4, 10 Marks):** Compare Fixed, Late Chunking, Contextual Retrieval, and GraphRAG for multi-hop university ordinance synthesis, and specify RBAC pre-filtering.

### Chapter 7: Tool Use, MCP and Autonomous Workflows
- **MCQ 1 (L1):** Which MCP primitive exposes read-only URI-addressed data streams?
  - A) Tool  B) Resource  C) Prompt  D) Handoff
  - **Answer:** B
- **Short Answer (L2, 5 Marks):** Explain the "knowing–doing gap" in tool-augmented transformers and how schema validation resolves it.
- **Long Answer (L4, 10 Marks):** Compare the five structured agentic workflow patterns (Chaining, Routing, Parallelization, Orchestrator–Workers, Evaluator–Optimizer) with concrete use cases.

---

## Part III: Multi-Agent Systems, Frameworks and Learning (`CO3`)

### Chapter 8: Multi-Agent Systems
- **MCQ 1 (L1):** How does Google's A2A protocol differ from Anthropic's MCP?
  - A) A2A connects peer agents horizontally via Agent Cards; MCP connects an agent to tools/resources  B) A2A replaces HTTP  C) MCP is only for Java  D) They are identical
  - **Answer:** A
- **Short Answer (L3, 5 Marks):** Compare Supervisor–Worker and Coordinator–Worker–Delegator topologies, and define stigmergy.
- **Long Answer (L4, 10 Marks):** Write the ACO state-transition and pheromone-evaporation equations and explain how $\rho$ prevents premature convergence.

### Chapter 9: Agent Frameworks and Low-Code Tools
- **MCQ 1 (L1):** Which framework models agent execution as a stateful cyclic graph with reducers and durable checkpoints?
  - A) LangGraph  B) BM25  C) Word2Vec  D) Flat Index
  - **Answer:** A
- **Short Answer (L2, 5 Marks):** Compare CrewAI's role-based Crews/Flows with AutoGen's asynchronous actor messaging.
- **Long Answer (L5, 10 Marks):** Evaluate when a team should adopt plain Python SDKs, LangGraph, LlamaIndex Workflows, Semantic Kernel, or n8n/Langflow.

### Chapter 10: Learning and Adaptation in Agents
- **MCQ 1 (L2):** Why can GRPO experience zero policy gradients ("advantage collapse") on binary rewards?
  - A) $\sigma_R = 0$ when all rollouts in a group score identically  B) Learning rate $\alpha = 1$  C) Discount $\gamma = 0$  D) Critic network diverges
  - **Answer:** A
- **Short Answer (L3, 5 Marks):** Contrast Q-Learning (off-policy) with SARSA (on-policy) in cliff-walking hazard environments.
- **Long Answer (L4, 10 Marks):** Compare RLHF, DPO, RLVR/GRPO, and non-parametric JitRL across memory overhead, stability, and forgetting risk.

---

## Part IV: Engineering Reliable Agents (`CO4`)

### Chapter 11: Designing Reliable Autonomous Agents
- **MCQ 1 (L1):** What is an Infinite Agentic Loop (IAL)?
  - **Answer:** A failure mode where an agent repeatedly emits the same failing tool call without making progress.
- **Short Answer (L3, 5 Marks):** Explain indirect prompt injection and describe the P1–P3 containment rules (Policy Gates, Deny-by-Default Scoping, Provenance Memory).
- **Long Answer (L5, 10 Marks):** Design a risk-tiered HITL approval architecture and idempotent retry mechanism for a financial refund agent.

### Chapter 12: Evaluating and Observing Agents
- **MCQ 1 (L2):** For a task with per-trial success probability $p=0.8$, what is `Pass^3`?
  - A) $0.80$  B) $0.992$  C) $0.512$  D) $0.20$
  - **Answer:** C ($0.8^3 = 0.512$)
- **Short Answer (L3, 5 Marks):** State three biases of LLM-as-a-Judge and compute a Rogan–Gladen calibrated true failure rate given $P_{\text{obs}}=0.30, \text{TPR}=0.85, \text{FPR}=0.10$.
- **Long Answer (L4, 10 Marks):** Compare SWE-bench Verified, WebArena, and $\tau$-bench (including what each does NOT test), and design an OpenTelemetry span trace for a RAG+SQL agent.

### Chapter 13: Building Production Agentic Systems
- **MCQ 1 (L2):** What causes the "GPU idle problem" in tool-heavy agents?
  - **Answer:** Synchronous blocking waits while GPU workers sit idle awaiting slow external API/DB responses.
- **Short Answer (L3, 5 Marks):** Explain non-human IAM/PAM with Just-In-Time scoped credentials.
- **Long Answer (L4, 10 Marks):** Quantify how semantic caching and hybrid SLM/LLM routing cut inference cost and latency in a high-traffic university portal.

---

## Part V: Applications, Ethics and the Future (`CO5`)

### Chapter 14: Applications of Agentic AI
- **MCQ 1 (L2):** Why do voice-first interfaces (e.g., Bhashini) and edge models matter for Indian agricultural advisory agents?
  - **Answer:** Linguistic diversity across 22 scheduled languages and intermittent rural connectivity require regional speech support and offline resilience.
- **Short Answer (L3, 5 Marks):** Explain how an Indian GST compliance agent combines LLM document parsing with deterministic Python tax validation.
- **Long Answer (L4, 10 Marks):** Compare multi-agent clinical triage safeguards with Industry 4.0 AAOSC Policy-as-Code safeguards.

### Chapter 15: Ethics, Regulation and the Future of Agentic AI
- **MCQ 1 (L1):** Under India's DPDP Act 2023, which requirement poses special engineering complexity for vector-memory agents?
  - A) Right to erasure across episodic/vector stores  B) Tokenization speed  C) HNSW parameter $M$  D) RoPE angles
  - **Answer:** A
- **Short Answer (L3, 5 Marks):** Distinguish representational bias from executive/allocative bias using function-calling dialect disparity as an example.
- **Long Answer (L5, 15 Marks):** Evaluate the alignment, EU AI Act high-risk obligations, DPDP compliance, and human-oversight design for an autonomous enterprise hiring and HR agent.
