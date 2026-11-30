# Week 2 RAG Evaluation — 15 Questions

## Evaluation method
The app indexes four original summarized Markdown knowledge documents with overlapping chunks.
It combines TF-IDF keyword vectors with local dense Latent Semantic Analysis (TruncatedSVD)
embeddings and retrieves the top four chunks. It can use an external chat-completions model
for a grounded answer when configured; otherwise it shows an extractive preview. These
results were computed in the local mode, **without an LLM API key**.

**Top-three retrieval hit or correct-abstention rate: 15/15 = 100.0%.**
This is not a measure of factual answer faithfulness and should not be described as such.
The `human_answer_review` column is left unscored until the student manually reviews answers.

## Results
| # | Type | Question | Top score | Hit / abstain? |
|---|---|---|---:|:---:|
| 1 | factual | What is the Week 2 RAG project about? | 0.431 | Yes |
| 2 | factual | Which build tracks can I use for Week 2? | 0.670 | Yes |
| 3 | factual | What are the four Week 2 suggested project use cases? | 0.710 | Yes |
| 4 | factual | How many evaluation questions does the policy Q&A bot need? | 0.636 | Yes |
| 5 | factual | What do I submit for the Week 2 project? | 0.471 | Yes |
| 6 | factual | What makes Week 3 an agent rather than a single LLM call? | 0.480 | Yes |
| 7 | factual | What are the four output formats required from the GTM agent? | 0.442 | Yes |
| 8 | factual | When does the Week 3 agent require human approval? | 0.741 | Yes |
| 9 | factual | Where do I submit the Week 3 project? | 0.477 | Yes |
| 10 | factual | What StudySprint features are proposed? | 0.565 | Yes |
| 11 | cross-document | Is the Week 2 Builder of the Week date the certification deadline? | 0.535 | Yes |
| 12 | cross-document | What is required for Gen Academy certification besides both projects? | 0.517 | Yes |
| 13 | ambiguous | What is the deadline? | 0.508 | Yes |
| 14 | ambiguous | How should I build the agent? | 0.348 | Yes |
| 15 | unanswerable | How much does the Gen Academy course cost? | 0.602 | Yes |

## Failure analysis and improvements
- No misses under the top-three source retrieval criterion. Generated-answer faithfulness and ambiguous-question handling still require manual review.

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
