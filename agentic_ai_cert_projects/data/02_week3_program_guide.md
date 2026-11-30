# Week 3: Build Your AI Agent
Source: Gen Academy Week 3 Project Handout (October 2026), summarized for this student project. Consult the original for official wording.

## Main objective
Build a multi-step agentic system, rather than a single prompt or simple RAG lookup. The system should decide on steps, call tools, retain state, handle tool failures, and hand off to a human when needed.

## Suggested Week 3 use cases
The six suggested use cases are Market Research Agent: Competitor Analysis; Multi-Agent Deal Review Pipeline; Intelligent Project Status Agent; GTM Agent: Ideation to Copy; Code Review Agent; and ElevenLabs Voice Agent: ITSM. Students may bring their own use case. The two proposed tracks are low-code n8n or code-heavy LangChain/LangGraph, with other frameworks permitted.

## GTM Agent: Ideation to Copy
The go-to-market (GTM) agent takes a product, feature, or event and creates a LinkedIn post, a promotional email, a short blog draft, and advertisement copy variants. It should ingest product information or event calendars into a vector store, use RAG to retrieve relevant details, research the product and audience, select a tone, and review drafts for factual grounding and consistency. A review stage should critique and improve drafts.

## Agent behavior and safeguards
The agent framework asks for a one-sentence goal, user surface, ordered steps, 3–6 tools/actions, memory design, hard restrictions, human approval, tool failure behavior, and a success measure. The handout recommends human oversight before write actions and says the agent should recover from errors, not only work in a happy-path demo.

## Week 3 deliverables
Submit a Google Doc with project overview, datasets, vibe-coding prompts, iterations, learnings and observations. Record a video demo of five minutes or less showing the running application and explaining AI coding tools. Upload the code to GitHub and share the link in the Week 3 form: https://forms.gle/waBYFkkf5xxmcouV9 . The project is required for Gen Academy certification.

