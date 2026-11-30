# Week 2: Build Your RAG Application
Source: Gen Academy Week 2 Project Handout (October 2026), summarized for this student project. Consult the original for official wording.

## Project goal and choice of tracks
Students build a retrieval-augmented generation (RAG) application over a knowledge corpus. A RAG pipeline ingests documents, cleans them, chunks the text, embeds chunks into vectors, retrieves relevant passages, and produces answers grounded in the retrieved evidence. The two advertised build tracks are low-code n8n and code-heavy LangChain with LangGraph, although the handout permits other frameworks.

## Suggested Week 2 use cases
The four suggested use cases are an Enterprise Policy Q&A Bot, a Financial Document Intelligence RAG pipeline, a GraphRAG Organizational Knowledge system, and a Customer Support Knowledge Base with Hybrid Search. The Enterprise Policy Q&A Bot is labeled beginner to intermediate and supports a no-code option.

## Enterprise Policy Q&A requirements
The Enterprise Policy Q&A Bot answers questions over real organizational documents, such as policy manuals or onboarding guides. It must handle ambiguous queries, questions spanning documents, and questions the knowledge base cannot answer. It calls for a working Q&A bot and an evaluation of 15 questions, including retrieval quality scores and failure analysis.

## Framework design fields
The RAG framework asks builders to specify the use case, corpus, ingestion and cleaning, freshness, chunking and embedding, and retrieval approach. It emphasizes faithful answers, retrieval quality, latency, and an explicit refusal path when the sources do not support an answer.

## Week 2 deliverables
Submit a Google Doc describing project overview, datasets, prompts or agent instructions, iterations, learnings, and observations. Record a video demo of five minutes or less that explains the application, AI coding tools, and a live demonstration. Upload source code or workflow JSON to GitHub and provide the link in the Week 2 submission form: https://forms.gle/Cxad8AnPHBB4sNzw5 . The project is required for Gen Academy certification.

