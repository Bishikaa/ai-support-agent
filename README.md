# AI Customer Support & Order Agent

An AI-powered customer support agent for a small e-commerce shop, built with **LangGraph**, **FastAPI**, and **Google Gemini**. The agent classifies customer messages, answers price inquiries by querying a real product database, and is being extended to handle full order collection, payment confirmation, and order tracking.

> 🚧 **Status: In active development.** This project is being built incrementally as a learning exercise in agentic AI systems. Current stage: intent classification + price lookup tool-calling.

---

## What it does (so far)

- **Classifies customer messages** into 30 intents (27 from the [Bitext customer support dataset](https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset) + 3 custom intents: `price_inquiry`, `provide_order_details`, `payment_confirmation`)
- **Answers price questions** by extracting the product name from a natural-language message, querying a real SQLite product catalog, and generating a grounded, natural reply — handling ambiguous matches (e.g., "shirt" matching multiple products) and not-found cases gracefully
- Exposes classification via a **FastAPI** REST endpoint

## Planned (in progress)

- Full order collection flow (product, quantity, name, delivery location, phone — collected across multiple messages)
- Payment handling: Cash on Delivery (auto-confirmed) vs. Instant Payment (flagged for human verification)
- Order status tracking
- Multi-turn conversation memory
- Clarification loops with retry limits
- RAG-based FAQ answering for shop policies
- Multi-agent supervisor architecture coordinating all of the above
- Evaluation suite (classification accuracy, response quality) and deployment

## Tech Stack

- **LangGraph** — agent orchestration (state, nodes, conditional routing, tool-calling)
- **FastAPI** — REST API backend
- **Google Gemini** (`gemini-2.5-flash-lite`) — LLM for classification, extraction, and response generation
- **SQLite** — product catalog storage
- **Hugging Face Datasets** — Bitext customer support training data

## Project Structure

```
app/
├── data/
│   └── load_dataset.py      # Loads the Bitext dataset
├── database/
│   └── shop.db               # Product catalog (SQLite)
├── graph/
│   ├── state.py               # LangGraph State schema
│   ├── nodes.py                # Node functions (classifier, price lookup, etc.)
│   └── build_graph.py          # Graph wiring
├── tools/
│   └── product_tools.py        # Price lookup tool (queries shop.db)
├── config.py                    # LLM client setup (Gemini)
└── main.py                       # FastAPI app & endpoints
setup_db.py                        # Script to create & populate shop.db
```

## Setup

```bash
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

Create a `.env` file in the project root:
```
GOOGLE_API_KEY=your_gemini_api_key_here
```

Set up the product database:
```bash
python setup_db.py
```

## Running

Start the API server:
```bash
uvicorn app.main:app --reload
```

Test interactively at `http://127.0.0.1:8000/docs`

Or run the graph directly for a quick test:
```bash
python -m app.graph.build_graph
```

## Example

**Input:** `"what is the price of the pants?"`

**Output:**
```json
{
  "message": "what is the price of the pants?",
  "predicted_intent": "price_inquiry",
  "product_query": "pants",
  "final_response": "I found the Black Cargo Pants for you! They are 2200. Would you like to place an order?"
}
```

## Dataset

[Bitext Customer Support LLM Chatbot Training Dataset](https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset) — ~27,000 labeled customer support messages across 27 intent categories.