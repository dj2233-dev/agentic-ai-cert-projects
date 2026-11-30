"""Run 15 reproducible Week 2 retrieval tests and write an evaluation report.

The computed score measures source retrieval, NOT independent LLM answer quality.
Review each answer manually before claiming faithful generated-answer accuracy.
"""

import csv
from pathlib import Path

from rag import RAGService, ROOT


CASES = [
    ("What is the Week 2 RAG project about?", "01_", "factual"),
    ("Which build tracks can I use for Week 2?", "01_", "factual"),
    ("What are the four Week 2 suggested project use cases?", "01_", "factual"),
    ("How many evaluation questions does the policy Q&A bot need?", "01_", "factual"),
    ("What do I submit for the Week 2 project?", "01_", "factual"),
    ("What makes Week 3 an agent rather than a single LLM call?", "02_", "factual"),
    ("What are the four output formats required from the GTM agent?", "02_", "factual"),
    ("When does the Week 3 agent require human approval?", "02_", "factual"),
    ("Where do I submit the Week 3 project?", "02_", "factual"),
    ("What StudySprint features are proposed?", "04_", "factual"),
    ("Is the Week 2 Builder of the Week date the certification deadline?", "03_", "cross-document"),
    ("What is required for Gen Academy certification besides both projects?", "03_", "cross-document"),
    ("What is the deadline?", "03_", "ambiguous"),
    ("How should I build the agent?", "02_", "ambiguous"),
    ("How much does the Gen Academy course cost?", None, "unanswerable"),
]


def main() -> None:
    service = RAGService()
    output = ROOT / "evaluation"
    output.mkdir(exist_ok=True)
    rows = []
    for n, (question, target, category) in enumerate(CASES, 1):
        result = service.ask(question)
        top_docs = [s["document"] for s in result["sources"][:3]]
        retrieval_hit = (any(doc.startswith(target) for doc in top_docs) if target else
                         "couldn't find" in result["answer"].lower())
        rows.append({
            "id": n,
            "category": category,
            "question": question,
            "expected_source_prefix": target or "ABSTAIN",
            "top_3_sources": "; ".join(top_docs),
            "top_score": result["sources"][0]["score"] if result["sources"] else 0,
            "retrieval_hit_or_abstention": int(bool(retrieval_hit)),
            "answer_mode": result["mode"],
            "answer_excerpt": result["answer"][:280],
            "human_answer_review": "NOT YET SCORED",
        })
    with (output / "week2_evaluation_15.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    hits = sum(r["retrieval_hit_or_abstention"] for r in rows)
    misses = [r for r in rows if not r["retrieval_hit_or_abstention"]]
    table = "\n".join(
        f"| {r['id']} | {r['category']} | {r['question'].replace('|','/')} | "
        f"{r['top_score']:.3f} | {'Yes' if r['retrieval_hit_or_abstention'] else 'No'} |"
        for r in rows
    )
    failure = ("\n".join(f"- Q{r['id']}: target {r['expected_source_prefix']} absent from top three. "
                         "Inspect synonyms, chunking, or source ranking."
                         for r in misses) or
               "- No misses under the top-three source retrieval criterion. Generated-answer "
               "faithfulness and ambiguous-question handling still require manual review.")
    report = f"""# Week 2 RAG Evaluation — 15 Questions

## Evaluation method
The app indexes four original summarized Markdown knowledge documents with overlapping chunks.
It combines TF-IDF keyword vectors with local dense Latent Semantic Analysis (TruncatedSVD)
embeddings and retrieves the top four chunks. It can use an external chat-completions model
for a grounded answer when configured; otherwise it shows an extractive preview. These
results were computed in the local mode, **without an LLM API key**.

**Top-three retrieval hit or correct-abstention rate: {hits}/15 = {hits / 15:.1%}.**
This is not a measure of factual answer faithfulness and should not be described as such.
The `human_answer_review` column is left unscored until the student manually reviews answers.

## Results
| # | Type | Question | Top score | Hit / abstain? |
|---|---|---|---:|:---:|
{table}

## Failure analysis and improvements
{failure}

During development, early retrieval mixed Week 2 and Week 3 deliverables because their
language is similar. We added an exact Week 2/Week 3 ranking boost while keeping semantic
retrieval for general questions. The first offline version also answered an unsupported
course-price question with unrelated course details; we added a conservative price/cost
abstention rule. A stronger next step is a model-based entailment check of each answer
against its cited chunks, plus a larger document corpus and manual evaluation of ambiguous questions.

## Manual test instructions
1. Run `python evaluate.py` to reproduce retrieval results.
2. Ask an answerable single-document question, a multi-document question, and an unsupported
   price/cost question in the web UI.
3. Turn on your LLM via Replit Secrets, rerun those questions, and check factual statements
   against the retrieved sources. Document any additional errors before final submission.
"""
    (output / "week2_evaluation_report.md").write_text(report, encoding="utf-8")
    print(f"Retrieval hit / abstention rate: {hits}/15 ({hits/15:.1%})")
    for r in misses:
        print(f"Miss Q{r['id']}: {r['question']}")


if __name__ == "__main__":
    main()

