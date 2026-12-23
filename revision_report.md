# Revision Report: *Agentic AI: The Rise of Autonomous Intelligence*

## 1. Executive Summary
The original 14-chapter manuscript across six separate folder packages (`agentic_ai_tex_package chapter 1 and 2`, `agentic_ai_chapters_3_4`, `agentic_ai_chapters_5_6`, `agentic_ai_chapters_7_8`, `agentic_ai_chapters_9_10_11`, `agentic_ai_chapters_12_13_14`) has been reorganized, deduplicated, expanded, and unified into a single publication-ready LaTeX project in `Agentic_AI_Revised_Final_Book/` following the publisher's **five-part, fifteen-chapter** semester structure.

All original class/style templates (`agenticbook.cls`, `agenticbook.sty`) and all **57 original `.jpg` figures** were preserved untouched, while every chapter now follows the standardized Bloom-tagged OBE template with runnable Python examples, a consistent **Campus Assistant Agent** running example, 12 hands-on laboratory experiments, 10 capstone project briefs, Appendices A–E, a verified BibTeX bibliography (`references.bib`), a glossary, and an index.

---

## 2. Original-to-Revised Chapter Mapping Table

| Original Source | Existing Chapter / Section Topic | Revised Chapter / Location | Required Action & Summary |
|---|---|---|---|
| Ch. 1 (`agentic_ai.tex`) | Introduction to Agentic AI | **Ch. 1: Introduction to Agentic AI** | Retained (`fig1_1`–`fig1_5`); added §1.5 Chatbots/Workflows/Agents, §1.6 Autonomy Levels, §1.7 Indian Context |
| Ch. 2 (`agentic_ai.tex`) | Foundations of Intelligent Agents | **Ch. 2** (§2.1–2.7), **Ch. 3** (§3.1, 3.3, 3.6–3.7), **Ch. 6** (CMI), **Ch. 15** (§15.7) | Split: PEAS/Environments/Types/Subsumption/BDI/Principal–Agent retained & expanded in Ch. 2; Decision-making & planning moved to Ch. 3; CMI/Human–AI memory moved to Ch. 6 & Ch. 15 |
| Ch. 3 (`chapters_3_and_4.tex`) | LLMs and Agent Architectures | **Ch. 4** (§4.1–4.8), **Ch. 5** (§5.9), **Ch. 6** (§6.1, 6.3, 6.6), **Ch. 7** (§7.3) | Reorganized: Core LLM/Transformer/Brain/NeSy retained in Ch. 4; Test-Time Compute moved to Ch. 5; Memory/RAG moved to Ch. 6; MCP moved to Ch. 7; Hyderabad-only §3.9 replaced by national Ch. 1 §1.7 & Ch. 4 §4.8; EEG/UAV/wearables shortened |
| Ch. 4 (`chapters_3_and_4.tex`) | Planning, Reflection, Self-Improvement | **Ch. 5: Prompting, Reasoning and Agentic Design Patterns** | Merged with old §8.1 Prompt Engineering & §3.3.2 Test-Time Compute; added §5.2 Structured Outputs & §5.8 Four Core Agentic Design Patterns |
| Ch. 5 (`chapters_5_and_6/main.tex`) | Retrieval-Augmented Generation (RAG) | **Ch. 6: Memory, Knowledge and RAG** | Consolidated with duplicate vector/HNSW/DiskANN/PQ/chunking/hybrid-search material from old §3.6–3.7, §6.5, §8.2, §8.4, §9.1 & §9.6; fixed unrelated rural-health Review Questions |
| Ch. 6 (`chapters_5_and_6/main.tex`) | Tool Use and Autonomous Workflows | **Ch. 7: Tool Use, MCP and Autonomous Workflows** | Retained; integrated MCP (§3.8.2 -> §7.3), added missing §7.8 Agentic Workflows, replaced duplicated vector math with cross-refs to Ch. 6 |
| Ch. 7 (`chapters_7_and_8/main.tex`) | Multi-Agent Systems | **Ch. 8: Multi-Agent Systems** | Retained (`fig7_1`–`fig7_4`); expanded A2A (§8.3), Supervisor–Worker / Coordinator–Worker–Delegator (§8.4), Debate (§8.6); BDI linked cleanly to Ch. 2 |
| Ch. 8 (`chapters_7_and_8/main.tex`) | Autonomous Agent Design | **Split across Ch. 5, Ch. 6, Ch. 11, Ch. 12** | §8.1 Prompting -> Ch. 5; §8.2 & §8.4 Memory/Fusion -> Ch. 6; §8.3, 8.5, 8.7 -> Ch. 11 (added missing §11.4 Prompt Injection & §11.5 HITL); §8.8 -> expanded into full **Ch. 12** |
| Ch. 9 (`chapters_9_10_11/main.tex`) | Search, Learning, and Optimization | **Ch. 3** (classical search/POMDP), **Ch. 6** (vector search), **Ch. 10: Learning and Adaptation** | Vector search removed from Ch. 9 -> Ch. 6; classical search/MDPs/POMDPs placed in new Ch. 3; RL basics, Q-Learning, SARSA, Policy Gradient, PPO, RLHF, DPO, GRPO, JitRL, Overthinking, DSPy organized in Ch. 10 |
| Ch. 10 (`chapters_9_10_11/main.tex`) | Agent Frameworks and Development Tools | **Ch. 9: Agent Frameworks and Low-Code Tools** (moved earlier) | Moved earlier for lab readiness; added §9.1 Decision Guide, §9.4 LlamaIndex, §9.9 n8n & Langflow; updated LangChain/AutoGen/Semantic Kernel/OpenAI SDK details; moved §10.8 containment to Ch. 11 §11.7 |
| Ch. 11 (`chapters_9_10_11/main.tex`) | Building Production Agentic Systems | **Ch. 13: Building Production Agentic Systems** | Retained (`fig11_1`–`fig11_3`); added traffic side-channel box from old §6.3/§8.3.3; kept step caps, IAM/PAM, digital twins, cost/latency |
| Ch. 12 (`chapters_12_13_14/main.tex`) | Applications of Agentic AI | **Ch. 14: Applications of Agentic AI** | Retained (`fig12_1`); added §14.9 Agriculture & Rural Services and §14.10 Enterprise BPA + Agent Economy sidebar; removed duplicated Ch. 13 KAIST stats from summary |
| Ch. 13 (`chapters_12_13_14/main.tex`) | Ethics, Safety, and Regulation | **Ch. 15 (§15.1–15.6): Ethics, Regulation and the Future** | Merged with Ch. 14; expanded §15.6 with India's DPDP Act 2023 alongside EU AI Act & NIST AI RMF |
| Ch. 14 (`chapters_12_13_14/main.tex`) | The Future of Agentic AI | **Ch. 15 (§15.7–15.10)** | Merged into Ch. 15 alongside human–AI memory collaboration from old §2.6 |
| *(New)* | Classical Decision-Making, Search & Planning | **Ch. 3: Decision-Making, Search and Planning** | Newly authored core chapter covering Utility/MEU, BFS/DFS/UCS/$A^*$, MDPs, Bellman equations, Value/Policy Iteration, POMDPs, STRIPS/PDDL, HTN, and LLM bridge |
| *(New)* | Evaluation & Observability | **Ch. 12: Evaluating and Observing Agents** | Newly authored core chapter expanding old §8.8: `Pass@k` vs. `Pass^k`, SWE-bench/WebArena/$\tau$-bench scopes, LLM-as-a-Judge biases, Rogan–Gladen calibration, LangSmith/Langfuse/AgentOps, eval harness |

---

## 3. Missing Content Gap Analysis & Resolution
1. **Theoretical Foundations Added:** PEAS formal matrix, 6-axis task environment classification, Brooks' Subsumption Architecture (Ch. 2); Utility/MEU, Uninformed/Heuristic/$A^*$ search, Bellman expectation & optimality equations, Value/Policy Iteration, POMDP Bayesian belief update, STRIPS & PDDL, HTNs (Ch. 3); Q-Learning, SARSA, Policy Gradient, Actor–Critic, PPO (Ch. 10).
2. **Technical Explanations & Consolidation:** Resolved 4-way duplication of similarity metrics, HNSW, DiskANN, PQ/SBQ, chunking, and RRF/RSF into Ch. 6; wrote missing sections on Prompt Injection & Tool Misuse (Ch. 11 §11.4), HITL Design (Ch. 11 §11.5), Agentic Workflows (Ch. 7 §7.8), LlamaIndex & n8n/Langflow (Ch. 9), and Evaluation/Observability (Ch. 12).
3. **Real-World & Indian Context:** Added consistent **Campus Assistant Agent** running example across Ch. 1–15, Indian DPI/Bhashini/AI4Bharat/Indic LLM coverage (Ch. 1, 4, 14), Indian Agriculture & GST BPA (Ch. 14), and DPDP Act 2023 (Ch. 15).
4. **Diagrams & Visuals:** Retained all 57 original `.jpg` figures and added clean TikZ vector diagrams for Subsumption Architecture (Ch. 2), $A^*$ worked graph (Ch. 3), MCP Host--Client--Server (Ch. 7), Supervisor--Worker vs. Coordinator--Worker--Delegator (Ch. 8), and Hardened Execution Loop (Ch. 11).
5. **Implementations, Labs, Capstones & References:** Added runnable Python Try-It code in chapters, 12 complete laboratory experiments (`labs/` + `supplementary_material/code/`), 10 capstone project briefs with rubric and ADD template (`capstone_projects/capstone.tex`), Appendices A–E, and a verified `references.bib` (previously 0 `\cite` keys and 0 `\ref` cross-references existed in the original `.tex` files).

---

## 4. Publisher Feedback Compliance Checklist

| Publisher Requirement | Status | Location in Revised Project |
|---|---|---|
| 5-Part, 15-Chapter semester TOC structure | Done | `main.tex`, `revised_TOC.tex` |
| Front matter: How to Use, 15-week plan, CO–PO–PSO, Lab setup | Done | `front_matter.tex`, `appendices/appendix_e.tex` |
| New Ch. 3 (Search, MDP, Bellman, POMDP, STRIPS/PDDL) | Done | `chapters/chapter03.tex` |
| New Ch. 12 (Metrics, Benchmarks, Judge, Tracing) | Done | `chapters/chapter12.tex` |
| Merge Ch. 13 + Ch. 14 into Ch. 15 | Done | `chapters/chapter15.tex` |
| Consolidate overlapping RAG/vector/chunking/POMDP text | Done | Unified in Ch. 6 & Ch. 3 |
| Remove/generalize Hyderabad-only §3.9 & shorten EEG/UAV | Done | Replaced by Ch. 1 §1.7 & Ch. 4 §4.8 |
| Fix unrelated rural-health Review Questions in old Ch. 5 | Done | Replaced in `chapters/chapter06.tex` |
| Write missing §8.6 Prompt Injection, §6.8 Workflows, §9.4 LlamaIndex, §9.9 n8n/Langflow | Done | Ch. 11 §11.4, Ch. 7 §7.8, Ch. 9 §9.4/9.9 |
| Standard chapter template + Going Deeper boxes | Done | `preamble.tex` + all 15 chapters |
| Running example (Campus Assistant Agent) | Done | Case studies & Try-It code across Ch. 1–15 |
| Bloom-tagged Exercises (Sets A–E, 2/5/10/15 marks) | Done | End of all 15 chapters |
| 12 Hands-on Labs with offline/free-tier support | Done | `labs/labs_manual.tex` + `supplementary_material/code/` |
| 8–10 Capstone Project Briefs + Rubric + ADD Template | Done | `capstone_projects/capstone.tex` |
| Appendices A–E, Glossary, Index, References | Done | `appendices/`, `references.bib` |
| Supplementary Resources (Quizzes, Slides, Lesson Plan) | Done | `supplementary_material/` |

---

## 5. Reference Verification, Consistency Resolutions & Flagged Author Checks
1. **Conflict Resolution — Chapter 15 vs. Separate Future Chapter:** Adopted the primary 15-chapter TOC combining old Ch. 13 and Ch. 14 into Revised Ch. 15 while keeping Ch. 10 (*Learning and Adaptation*) standalone.
2. **Conflict Resolution — Framework Accuracy (§4.4):** Updated LangChain (`LCEL` + LangGraph for cyclic agents), AutoGen (`v0.4` async actor runtime + convergence note with Semantic Kernel), Semantic Kernel (native function calling replacing legacy planners), and OpenAI Agents SDK (vs. legacy Assistants API transition to Responses API).
3. **Unverified Numbers & Coined Terms Flagged for Author Review:** In accordance with academic integrity rules, unverified numeric claims and specialized terms from the original draft that lacked primary bibliographic citations (e.g., *klepto-audit*, *Coupling-Entropy Hypothesis*, specific *KAIST 348.41 Wh / 198.9 GW*, *Gartner 60%*, *Stanford 40% RAG hallucinations*, *MAP 68% $\le 10$ steps*, *FONTA 23.4%–61.7%*, *91.4x CUDA speedup*, *Claude Opus 4.7*) were **not** backed by fabricated DOIs in `references.bib`. Instead, `references.bib` contains only verified primary citations, and qualitative/structural explanations were retained cleanly where exact primary statistics could not be independently verified during this session. Authors should verify and attach primary DOIs before final press if retaining exact percentages in figures/tables.
4. **LaTeX Compilation Status:** No `pdflatex`/`xelatex`/`lualatex` compiler is installed in the current Windows host environment. Consequently, PDF files (`Agentic_AI_Final_Book.pdf`, `revised_TOC.pdf`, `revision_report.pdf`) could not be rendered locally; all `.tex` files were validated programmatically for syntax, balanced environments, cross-references, figure paths, and citations, and are ready for direct compilation in Overleaf or TeX Live 2024+.
