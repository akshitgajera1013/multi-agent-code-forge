# 🤖 multi-agent-code-forge

> A multi-agent AI pipeline that plans, writes, tests, and executes Python code — powered by Mistral AI and LangGraph, with a Streamlit UI.

---

Deployment Link :- https://multi-agent-code-forge-43s7s9d9qqwzxbynpfm3ob.streamlit.app/

#UI

![Output](images/1.png)

![Output](images/2.png)


## What It Does

You type a programming problem in plain English. Four AI agents collaborate to solve it end-to-end:

```
You → Team Lead → Planner → Coder → Tester → Execution Results
```

| Agent | Role |
|---|---|
| 🧑‍💼 **Team Lead** | Orchestrates the pipeline, assigns tasks, collects results |
| 📋 **Planner** | Breaks the problem into numbered steps (can search the web via Tavily) |
| 💻 **Coder** | Writes clean, documented Python code from the plan |
| 🧪 **Tester** | Generates `unittest` test cases for the code |

The UI then executes both the code and the tests live, showing you stdout, stderr, and return codes.

---

## Screenshot

```
┌─────────────────────────────────────────────────────┐
│  Multi-Agent AI System                              │
│  Planner · Coder · Tester · Team Lead               │
│                                                     │
│  [🧑‍💼 Team Lead] [📋 Planner] [💻 Coder] [🧪 Tester] │
│                                                     │
│  Pipeline Log ──────────────────────────────────── │
│  ▶ Team Lead → Planner: creating plan…             │
│  ✔ Planner: plan generated (312 words)             │
│  ✔ Coder: 87 lines of code generated               │
│  ✔ All agents completed successfully!              │
│                                                     │
│  [ Plan ] [ Code ] [ Tests ] [ Execution ]         │
└─────────────────────────────────────────────────────┘
```

---

## Tech Stack

- **[Mistral AI](https://mistral.ai/)** — LLM backbone (`mistral-medium-latest`)
- **[LangGraph](https://github.com/langchain-ai/langgraph)** — Agent orchestration via `create_react_agent`
- **[LangChain](https://github.com/langchain-ai/langchain)** — Tools and message primitives
- **[Tavily](https://tavily.com/)** — Web search for the Planner agent
- **[Streamlit](https://streamlit.io/)** — Interactive UI with live status updates

---

## Project Structure

```
multi-agent-code-forge/
├── app.py              # Streamlit UI + full agent pipeline
├── requirements.txt    # Python dependencies
├── .env                # API keys (never commit this!)
├── .env.example        # Safe template to share
└── README.md
```

---

## Quickstart

### 1. Clone the repo

```bash
git clone https://github.com/YOUR_USERNAME/multi-agent-code-forge.git
cd multi-agent-code-forge
```

### 2. Create and activate a virtual environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up API keys

Create a `.env` file in the project root:

```env
MISTRAL_API_KEY=your_mistral_api_key_here
TAVILY_API_KEY=your_tavily_api_key_here
```

> **Never commit `.env` to Git.** Add it to `.gitignore` (see below).

Get your keys here:
- Mistral API key → https://console.mistral.ai/
- Tavily API key → https://app.tavily.com/

### 5. Run the app

```bash
streamlit run app.py
```

Open http://localhost:8501 in your browser.

---

## .gitignore

Make sure your `.gitignore` includes at minimum:

```
.env
venv/
__pycache__/
*.pyc
.streamlit/secrets.toml
```

---

## .env.example

Commit this file (not `.env`) so collaborators know what keys are needed:

```env
MISTRAL_API_KEY=
TAVILY_API_KEY=
```

---

## Deploying to Streamlit Cloud

1. Push the repo to GitHub (without `.env`)
2. Go to [share.streamlit.io](https://share.streamlit.io) and connect your repo
3. Under **Advanced settings → Secrets**, add:

```toml
MISTRAL_API_KEY = "your_key_here"
TAVILY_API_KEY  = "your_key_here"
```

Streamlit Cloud encrypts these — they are never exposed in the UI.

---

## How the Pipeline Works

```
User Input (problem statement)
        │
        ▼
  ┌─────────────┐
  │  Team Lead  │  orchestrates all agents
  └──────┬──────┘
         │
         ▼
  ┌─────────────┐     (optional web search)
  │   Planner   │ ──────────────────────────► Tavily
  └──────┬──────┘
         │  numbered step-by-step plan
         ▼
  ┌─────────────┐
  │    Coder    │  writes Python code from the plan
  └──────┬──────┘
         │  Python source code
         ▼
  ┌─────────────┐
  │   Tester    │  writes unittest test cases
  └──────┬──────┘
         │
         ▼
  Execute code  ──► stdout / stderr / return code
  Execute tests ──► pass / fail results
```

### Safe Code Execution

Generated code is sanitized before execution:
- `input()` calls are patched to return `'0'` instantly (no hanging)
- Interactive `__main__` blocks are suppressed so infinite loops don't time out
- `stdin` is set to `DEVNULL` as a hard backstop
- Execution timeout: 20 seconds

---

## Example Problems to Try

- `Write a function to check if a number is prime`
- `Implement binary search on a sorted list`
- `Build a simple calculator with +, -, *, /`
- `Create a function to find all duplicates in a list`
- `Write a function to flatten a nested list`
- `Implement a stack using Python with push, pop, and peek`

---

## Requirements

```
streamlit>=1.35.0
langchain>=1.0.0
langchain-core>=0.3.0
langchain-mistralai>=0.2.0
langchain-tavily>=0.1.0
langgraph>=0.2.0
python-dotenv>=1.0.0
```





