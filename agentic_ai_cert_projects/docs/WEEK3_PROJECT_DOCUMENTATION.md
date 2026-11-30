# Week 3 Project: StudySprint GTM Content Agent

**Student:** Dwijan Hari  
**Use case:** Project 3D, GTM Agent — Ideation to Copy  
**Track:** Custom Python orchestrator with an OpenAI-compatible model, a local RAG index, and persistent JSON run state

## 1. Project overview

This project builds on the Week 2 document-retrieval system. It turns a source-backed fictional product brief into a go-to-market content package while separating drafting, independent review, and human approval.

**One-liner:** My agent helps student marketers turn a product brief into a LinkedIn post, promotional email, short blog draft, and ad variants in a web app, replacing several manual drafting and checking steps. It uses document retrieval, a planner, an LLM drafting call, a reviewer call, and state/approval tools; it stops for human approval before export. My target is one usable campaign draft in under ten minutes, with all concrete claims checked against the source brief.

## 2. Dataset

The demo uses `04_studysprint_product_brief.md` from the shared knowledge base. StudySprint is a fictional study-planning concept for busy college students. The document lists proposed features, audience, positioning, and an explicit restriction against inventing a price, launch date, sign-up link, testimonials, or existing availability. The Week 2 and Week 3 course documentation is also in the shared index but not treated as product evidence for StudySprint.

## 3. Control flow and tools

1. **Knowledge search (read):** query the Week 2 hybrid RAG index and collect product-specific source chunks; stop if the requested product is unsupported.
2. **Campaign planner (state):** use input audience, campaign goal, and tone to define the work.
3. **Draft generator (model call):** ask an OpenAI-compatible language model for four formats: LinkedIn, email, blog, and ad variations. The model is constrained to grounded evidence.
4. **Independent reviewer (model call):** make a separate model request to check the four drafts for unsupported claims and tonal inconsistencies. There are also lightweight local checks.
5. **State memory (write):** retain the run ID, sources, drafts, tool-call log, reviewer result, errors, status, and timestamps in a local JSON store across application requests.
6. **Human approval (write):** display drafts for review. Export is blocked until the human clicks an explicit approval button. The agent never publishes or emails content by itself.

This is a small explicit workflow orchestrator, not a LangGraph implementation. The Week 3 handout allows other frameworks. Each stage is inspectable in the web UI.

## 4. State, recovery, and guardrails

- Each run receives a unique ID; the last ten runs can be retrieved from persistent storage.
- An unknown product stops the workflow before drafting.
- When a drafting model call fails, the system switches to clearly marked **offline preview templates** and records the error. It does not falsely label those templates as generated AI content.
- If the reviewer model fails, manual review is explicitly required.
- There are no integrations that post to LinkedIn, send emails, charge money, or modify third-party records.
- Approval is required before exporting even a local Markdown file.

## 5. Prompting and AI-assisted development

I used an AI coding assistant to implement source retrieval, planning, drafting, review, durable state, approval logic, and failure tests. A representative development instruction was:

> Implement a stateful GTM agent that retrieves a verified product brief, generates a LinkedIn post, email, blog draft and ad variations, runs a separate groundedness review, stores the steps and errors, and requires a user approval gate before export. Clearly label fallback templates when no model is configured.

The drafting prompt in `agent.py` requests four JSON fields, instructs the model not to invent commercial details, and passes only the retrieved product source excerpts. A separate reviewer prompt checks unsupported claims and consistency against the same source evidence.

## 6. Tests and observations

Automated tests verified that a known product starts a run, tool-call history is recorded, state persists, export fails before approval, export succeeds after approval, and a nonexistent product is rejected. In local testing, the environment had **no model API key**, so the generated content was deliberately labeled **preview templates**.

**Required final test before submission:** add your own Nebius/OpenAI-compatible model credentials in Replit Secrets, run a full StudySprint campaign, verify that the status says “AI model,” inspect all four drafts for invented details, and save the actual generated content as a sample output. Do not represent offline templates as an AI-generated success case.

## 7. What I learned

Multi-step AI workflows need more than a strong initial prompt. Source retrieval defines what the system can safely claim, state provides traceability, independent review detects some errors, and a human approval gate controls what happens with the outputs. A visible failure mode is also important: if a model is unavailable, the system should say so clearly.

## 8. Reproduction and submission

- Install dependencies using `pip install -r requirements.txt` and start `python run.py`.
- Open the **Week 3 · GTM Agent** tab, use the StudySprint demo, and inspect tool history, drafts, reviewer output and human approval behavior.
- The same GitHub repository can include the Week 2 shared index and the Week 3 agent module.

**Before submission:** insert the GitHub URL, video link, and one actual generated (not preview-template) content suite. Also add two or three sentences about the live model's review findings and any wording changes you made.

