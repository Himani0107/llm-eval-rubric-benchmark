# LLM Output Evaluation & Data Labeling Benchmark (Human-as-a-Judge)

A completed **human-in-the-loop (HITL)** evaluation project comparing outputs from two competing Large Language Models (**Model A: Gemini** vs. **Model B: ChatGPT**) across **15 diverse prompts** using a standardized 4-rubric scoring framework.

Built to demonstrate practical **data labeling, RLHF preference ranking, hallucination detection, and rubric-based QA** workflows.

---

## Benchmark Results Summary (n = 15)

### Overall Win Rate
| Result | Count | Share |
| :--- | :---: | :---: |
| **Model A (Gemini)** | 9 | 60.0% |
| **Model B (ChatGPT)** | 2 | 13.3% |
| **Tie** | 4 | 26.7% |

### Average Rubric Scores (1–5 Scale)
| Rubric | Model A (Gemini) | Model B (ChatGPT) |
| :--- | :---: | :---: |
| **Factual Accuracy** | 5.00 | 4.93 |
| **Instruction Following** | 4.93 | 4.93 |
| **Clarity & Reasoning** | 4.93 | 4.67 |
| **Conciseness & Tone** | 4.93 | 4.60 |

---

## Repository Structure

```text
llm-eval-rubric-benchmark/
├── data/
│   ├── prompts.csv                # 15 curated evaluation prompts across 6 categories
│   └── evaluation_results.csv     # Completed A/B grading sheet with rubric scores & rationales
├── scripts/
│   └── analyze_results.py         # Python script to compute win rates & mean rubric scores
└── README.md
```

---

## Evaluation Categories (15 Prompts)
1. **Coding / Debugging** (`P01`–`P03`): Off-by-one bug fixing, Python algorithms, language fundamentals.
2. **Reasoning / Math** (`P04`–`P06`): Multi-step math problems, Laplace transform intuition, heap complexity.
3. **Instruction Following** (`P07`–`P09`): Strict word limits, banned words, exact formatting constraints.
4. **Hallucination Traps** (`P10`–`P12`): Fake research papers, non-existent libraries, false award premises.
5. **Summarization / Clarity** (`P13`): Explaining technical architecture to non-technical audiences.
6. **Conciseness / Tone & Edge Cases** (`P14`–`P15`): Professional communication and balanced AI evaluation tradeoffs.

---

## How to Run the Analysis

```bash
python scripts/analyze_results.py
```

---

## Author
**Himani Goel** — B.Tech in Artificial Intelligence & Data Engineering, IIIT Kota  
GitHub: [Himani0107](https://github.com/Himani0107)
