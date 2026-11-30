# Gen Academy Agentic AI Certification Projects

Two independently demonstrable projects in one small Python web app:

1. **Week 2 — Course/Policy Knowledge Q&A:** A hybrid RAG prototype with source-cited answers, 15 retrieval tests and conservative unsupported-question handling. The topic is adapted from the suggested Enterprise Policy Q&A use case to real cohort policy and project documents.
2. **Week 3 — GTM Content Agent:** A stateful multi-step workflow that retrieves a fictional product brief, plans a campaign, drafts four formats with a configured model, has a distinct reviewer stage, remembers past runs, recovers from model failures, and requires human approval before manual export.

The user interface has tabs for both projects. The projects use summaries of the handouts and an original, clearly fictional StudySprint product brief. **Do not upload proprietary customer data.** The original handout PDFs are deliberately not redistributed in the code package.

## Quick start in Replit

1. Create/import a Python project containing these files.
2. In the Shell, run `pip install -r requirements.txt`.
3. Add your own API credential to Replit **Secrets**, not to source code. For Nebius Token Factory, use:
   - `NEBIUS_API_KEY`: your personal Nebius key.
   - `LLM_MODEL`: the exact chat model ID shown in your Nebius dashboard.
   - Optionally `LLM_BASE_URL=https://api.tokenfactory.nebius.com/v1`.
   Alternatively supply `OPENAI_API_KEY` and `LLM_MODEL` for an OpenAI-compatible model.
4. Run `python run.py` (port defaults to 3000, or uses `PORT` if set).
5. Open the web preview and check that the top-right badge says **Model active**. If it says **AI model not configured**, the app is in offline preview mode, not a complete AI demo.
6. Test Week 2 questions and run a Week 3 StudySprint campaign. Verify all concrete claims and then use the human approval button to allow export.

For local setup, the commands are the same. Python 3.10+ is recommended.

### Why the model key matters

Without a key, the RAG retriever still works and shows source-cited *extractive previews*. The GTM agent still executes its workflow with transparently labeled *template previews*. These are not presented as LLM-generated content. For the final graded live demo, configure a model and check that the Week 2 status says **model-grounded answer** and the Week 3 status says **AI model**.

### Why no Pinecone is needed

This prototype uses an inspectable local hybrid vector index: TF-IDF word/phrase vectors plus dense Latent Semantic Analysis (TruncatedSVD) vectors. Retrieval blends keyword and dense similarity. Because the small source corpus lives in the app, no Pinecone credits or hosted vector database are required. The local LSA vectors are simpler than modern neural embedding models; this is discussed as a limitation in the evaluation.

## Project details

| Area | Week 2 | Week 3 |
|---|---|---|
| User interface | Question and evidence panel | Campaign inputs, draft previews and review panel |
| Source material | Four short `.md` files in `data/` | Reuses the same product/source vector store |
| Tools | Ingestion, chunker, vectorizer, retriever, answer composer | Knowledge search, planner, drafting model, independent reviewer, state memory, approval/export |
| Model | Optional OpenAI-compatible chat completions | Required for genuine generated marketing drafts |
| Error handling | Source abstention, model error fallback | Missing-product stop, model fallback, human review gate |
| State | Per-question output | Durable run history in `.runtime/campaigns.json` |

## Evaluation and tests

- `python evaluate.py`: 15 labeled Week 2 questions, export of scores and a report in `evaluation/`.
- `python -m unittest discover -s tests -v`: automated tests of retrieval, abstention, campaign memory, unknown-product rejection and approval protection.
- The automatically reported retrieval hit rate is **not** the same as answer-faithfulness accuracy. Review generated answers manually, especially ambiguous and cross-document examples.

## Human oversight and privacy

- The app never sends an email, posts to social platforms, changes records, or pays anything.
- It requires a separate user approval click before export.
- Model failure falls back to explicitly labeled templates; do not describe those as generated AI output.
- State is stored locally in `.runtime`; do not commit that directory or your `.env`/API secrets.
- The StudySprint product is fictitious. It has no known price, live sign-up page, launch date or performance claims.

## What to submit

**Week 2:** [Google Form](https://forms.gle/Cxad8AnPHBB4sNzw5) — Google Doc documenting the project, ≤5 minute video, and GitHub code link; include the 15-question evaluation report.

**Week 3:** [Google Form](https://forms.gle/waBYFkkf5xxmcouV9) — Google Doc documenting the project, ≤5 minute video, and GitHub code link; include a sample output content suite.

The cohort wrap-up email extended both project submissions and the final assessment to November 30, 2026 at midnight Pacific Time. The assessment requires a score of at least 80% and allows retakes.

## Files

- `app.py` — API endpoints for both projects.
- `static/index.html` — interactive browser UI.
- `rag.py` — source ingestion, chunking, local hybrid vector retrieval, grounded answering.
- `agent.py` — stateful multi-step GTM agent, review and approval gate.
- `data/` — clearly attributed summarized real course materials plus fictional product brief.
- `evaluation/` — auto-generated 15-question CSV and report.
- `docs/` — project documentation and demo guides.

