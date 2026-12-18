import pandas as pd
import os

DATA_PATH = os.path.join("data", "evaluation_results.csv")

def main():
    if not os.path.exists(DATA_PATH):
        print(f"File not found: {DATA_PATH}")
        return

    df = pd.read_csv(DATA_PATH)
    completed = df[df["winner"].notna() & (df["winner"].astype(str).str.strip() != "")]

    print(f"=== LLM Evaluation Summary ({len(completed)} / {len(df)} prompts graded) ===\n")

    print("Win Rate Breakdown:")
    counts = completed["winner"].value_counts()
    for label, count in counts.items():
        pct = (count / len(completed)) * 100
        print(f"  {label}: {count} ({pct:.1f}%)")

    print("\nAverage Rubric Scores (1-5):")
    rubrics = ["accuracy", "instruction", "clarity", "conciseness"]
    for r in rubrics:
        a_col = f"model_a_{r}_1_5"
        b_col = f"model_b_{r}_1_5"
        a_mean = pd.to_numeric(completed[a_col], errors="coerce").mean()
        b_mean = pd.to_numeric(completed[b_col], errors="coerce").mean()
        print(f"  {r.capitalize():12s} | Model A (Gemini): {a_mean:.2f} | Model B (ChatGPT): {b_mean:.2f}")

if __name__ == "__main__":
    main()
