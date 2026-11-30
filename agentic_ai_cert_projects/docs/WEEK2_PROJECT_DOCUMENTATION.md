# Week 2 Project: Cohort Policy & Project Q&A Bot

**Student:** Dwijan Hari  
**Track:** Custom Python code workflow (allowed alternative framework)  
**Use-case adaptation:** Enterprise Policy Q&A Bot for a training program's project and certification policies

## 1. Project overview

I built a web-based retrieval-augmented generation (RAG) Q&A system that helps students answer questions about Gen Academy project requirements and certification rules from a small, documented knowledge base. The goal is to avoid guessing deadlines and requirements when announcements and handouts contain different dates.

**One-liner:** My RAG app helps Agentic AI students answer course-project and certification questions from summarized course handouts, cohort announcements, and sample learning materials in a browser, aiming for 90% source faithfulness on a manually reviewed test set.

## 2. Data and knowledge corpus

The corpus contains four Markdown documents:

1. `01_week2_program_guide.md` — a concise original summary of the Week 2 project handout.
2. `02_week3_program_guide.md` — a concise original summary of the Week 3 project handout.
3. `03_certification_announcement.md` — the certification/deadline announcement from the cohort.
4. `04_studysprint_product_brief.md` — an original, clearly fictional brief used to demonstrate retrieval and connect to the Week 3 GTM agent.

The source handouts were supplied for my coursework. The prototype uses summaries instead of publishing the original PDFs. Course policies come from the real announcement/handouts; StudySprint is not an actual commercial product.

## 3. Pipeline design and RAG framework

| Framework field | My implementation |
|---|---|
| Use case | Students ask about the program and project rules in a simple browser interface. |
| Corpus | Four English Markdown knowledge files; the handouts and announcement are the source of truth for course requirements. |
| Ingestion and cleaning | Load local `.md` files, normalize line endings, group headings and paragraphs, remove source-only sections from retrieval. |
| Freshness | Source files can be manually updated when a new cohort announcement arrives; restart the app to rebuild the in-memory index. |
| Chunking and embedding | Approximately 650-character sections with 100-character overlap; word/phrase TF-IDF vectors and dense LSA vectors obtained using TruncatedSVD. |
| Retrieval | Local hybrid index combines 55% lexical similarity and 45% dense similarity; top 4 chunks. Explicit week-number boosts and low-overlap filtering reduce mismatches. |
| Answer generation | Source-grounded chat completion through an OpenAI-compatible model when configured. Without a key, a transparently labeled extractive preview is used. |
| Unsupported claims | Low-evidence questions abstain with “I couldn't find that in the provided documents.” A price/cost guard catches unsupported fee questions. |
| Citations | Each retrieved chunk has an ID shown in the interface, with document and matching text. |

## 4. Prompts and AI-assisted coding

I used an AI coding assistant to turn the requirements into Python modules, create the browser interface, and write reproducible evaluation tests. The key development instructions were:

> Build a small RAG app that loads course documents, chunks them, combines local keyword and semantic-style vector retrieval, and cites source chunks. It must abstain when information is missing and expose retrieved evidence for inspection.

The answer-generation system prompt asks the model to use only retrieved excerpts, cite chunk IDs, refuse unsupported questions, and avoid inventing dates, prices, and rules. The app keeps that prompt in `rag.py` so it is inspectable.

## 5. Evaluation: 15 questions

I tested 15 questions consisting of factual questions, cross-document questions, ambiguous questions, and one unanswerable question. The evaluation file records each query, expected source, retrieved top three documents, retrieval score, whether the expected source was retrieved, answer mode, and an unscored human-review column.

**Measured local result:** 15/15 expected sources retrieved in the top three, or a correct abstention for the intentionally unanswerable question. This is a **source-retrieval hit rate**, not a validated 100% answer-faithfulness score. The final demo should include manual inspection of actual model answers after credentials are configured.

## 6. Iterations and failure analysis

- **Iteration 1:** Similar phrasing in the Week 2 and Week 3 handouts caused the retriever to mix project submission details. I added a targeted exact-match boost for explicit Week 2/Week 3 questions.
- **Iteration 2:** The first extractive version tried to answer an unsupported course-cost question using unrelated course paragraphs. I introduced a conservative cost/price evidence guard so that question now abstains.
- **Iteration 3:** I added direct evidence display, an error fallback when the model request fails, and tests for missing information.

The biggest limitation is that local LSA embeddings are small-corpus approximations rather than modern large neural embeddings. Retrieval performance on the 15 designed questions is encouraging, but results may worsen with paraphrases, a larger document base, or unexpected queries. Ambiguous questions still deserve human review.

## 7. What I learned

RAG depends heavily on what gets retrieved. A plausible answer is not automatically grounded, and different documents can use overlapping language. I learned to evaluate retrieval separately from answer quality, give the assistant a clear “I don't know” path, and expose citations so users can verify claims.

## 8. Reproduction and evidence

- Install packages with `pip install -r requirements.txt` and run `python run.py`.
- Run `python evaluate.py` for the 15-question report and CSV.
- Configure a model through Replit Secrets before recording the final generative-AI demo.

**Before submission:** insert the GitHub repository URL, the live demo link, and a short note from manual review of three model-generated answers. Do not claim the model was tested until it has been configured and actually run.

