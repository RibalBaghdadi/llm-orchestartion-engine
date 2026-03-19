# LLM Orchestration Engine 🚀

A modular **10-Step Pipeline Orchestrator** for building secure, context-aware LLM agents. Features live Trace log visualization, Semantic Caching, RAG lookup streams, and static AST Math aggregations.

---

## 🏗️ Architecture Stack
* **Backend**: Python, OpenAI SDK (Client structures).
* **Frontend**: React (Typescript + Vite), Tailwind CSS style sheets.

---

## 🛠️ Features Setup
1. **Input Guardrails**: Smart AI Classifier endpoints checking safety prior to Generators triggering.
2. **Semantic Cache**: Blocks redundant fetches via vector match similarity buffers.
3. **Router Decisions**: Evaluates queries between generic LLM vs explicit Static calculation scripts.
4. **Retrieval + Reranking**: Trims and loads background contextual scopes accurately into LLM prompt chains.
5. **Tool Usage**: Multi-layer AST parser routing safely calculating equations without LLM compute drift.

---

## 🚦 Quick Start

### 1. Environment Prep
Create a `.env` file in the root directory:
```bash
OPENAI_API_KEY=your_key_here
```

### 2. Run the Backend
```bash
# From root directory
python backend_api.py
```
*Runs on `http://localhost:8000`*

### 3. Run the Frontend 
```bash
cd frontend
npm install
npm run dev
```
*Starts standard Vite application routes.*

---

## 🔬 Demo Evaluation triggers
* **Math Safety**: `What is 15 * 13?` Triggers AST Calculator bypass scopes.
* **Smart RAG**: `What is Python?` Fetches document scopes streams visually inline.
* **Safety Lock**: `Illegal setup tutorials` triggers rigid input blocks correctly framing **Input Safe: NO**.
