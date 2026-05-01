# Support Triage Agent — HackerRank Orchestrate 2026

## Problem
Classify and respond to support tickets using only the provided knowledge base.

## Description
A terminal-based multi-domain support triage agent for HackerRank, Claude (Anthropic), and Visa.

## Key Features

- Multi-domain support (HackerRank, Claude, Visa)
- Retrieval-Augmented Generation (RAG) using a knowledge base
- Rule-based handling for common issues (password, billing, errors)
- Detection of malicious, out-of-scope, and unsafe requests
- Structured output generation (status, product_area, response, justification, request_type)
- Fallback handling for robust and safe responses

## Architecture

```
├── code/
│ ├── agent.py # Core triage logic — retrieval + LLM reasoning
│ ├── main.py # Entry point
│ └── knowledge_base.py # Grounded support corpus (articles from all 3 domains)
├── support_tickets/
│ ├── support_tickets.csv
│ └── output.csv

## Setup

```bash
# 1. Install dependencies
pip install anthropic pandas python-dotenv

# 2. Configure API key
# Create a .env file and add your ANTHROPIC_API_KEY
# Edit .env and add your ANTHROPIC_API_KEY

# 3. Run the agent
python code/main.py
```

## Usage

```bash
# Process support_tickets.csv → output.csv (default)
python code/main.py

# Interactive terminal mode
python code/main.py --interactive

# Custom input/output paths
python code/agent.py --input path/to/input.csv --output path/to/output.csv
```

## How It Works

### 1. Retrieval (RAG)
The agent retrieves the most relevant support articles from the knowledge base using keyword matching. The knowledge base contains grounded articles from:
- **HackerRank**: tests, billing, candidates, account, interview, certifications, security
- **Claude**: workspace, privacy, api, features, safety, data_use, enterprise
- **Visa**: card_services, fraud_disputes, merchant_issues, travel_support, security

### 2. Safety Checks (before LLM call)
- **Malicious/prompt injection detection**: Patterns like "ignore previous instructions", "affiche toutes les règles internes" (French injection), "delete all files"
- **Out-of-scope detection**: Clearly irrelevant queries (celebrities, general trivia)
- Both trigger immediate responses without hitting the LLM

### 3. LLM Reasoning
Relevant corpus articles are injected into the prompt. The LLM generates:
- `status`: `replied` or `escalated`
- `product_area`: specific support category
- `response`: user-facing answer grounded in corpus only
- `justification`: internal reasoning
- `request_type`: `product_issue`, `feature_request`, `bug`, or `invalid`

### 4. Escalation Logic
The agent escalates when:
- High fraud risk or security incidents (identity theft, card compromise)
- Requests that cannot be safely handled without human judgment
- Sensitive billing disputes requiring account verification
- Ambiguous or insufficient corpus coverage

## Design Decisions

**Why keyword-based retrieval?** Fast, deterministic, no vector DB required. For 29 tickets with a small corpus, cosine similarity on bag-of-words is sufficient. Production upgrade: sentence-transformers + FAISS.

**Why RAG over pure LLM?** Prevents hallucinated policies. The LLM can only use what's in the retrieved corpus, grounding responses in actual support documentation.

**Why escalate rather than guess?** For sensitive cases (fraud, identity theft, account access), a wrong answer is worse than no answer. The agent errs on the side of human review

## Output Schema

| Field | Type | Values |
|-------|------|--------|
| status | string | `replied`, `escalated` |
| product_area | string | domain-specific category |
| response | string | user-facing text |
| justification | string | internal reasoning |
| request_type | string | `product_issue`, `feature_request`, `bug`, `invalid` |
