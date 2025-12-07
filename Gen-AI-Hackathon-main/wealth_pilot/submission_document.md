# WealthPilot - Hackathon Submission

## 1. Business Challenge / Problem Statement
**The Challenge:** Wealth Managers today are overwhelmed with data. They manage hundreds of clients, each with unique portfolios, goals, and risk profiles. Simultaneously, they must track thousands of market news events daily.
**The Gap:** Existing tools are passive. They show data but don't interpret it. Wealth managers spend hours manually connecting the dots between "Market News" and "Client Impact," leading to missed opportunities and reactive (rather than proactive) client service.
**The Goal:** To build an "Agentic AI" workspace that proactively monitors the market, understands client context, and drafts actionable insights automatically.

## 2. Solution and Architecture
**Solution Name:** WealthPilot
**Core Concept:** A "Proactive AI Co-pilot" for Wealth Managers.
**Key Features:**
*   **Client 360° Dashboard:** Unified view of client demographics, risk profile, and live portfolio holdings.
*   **News Impact Agent:** Autonomous scanning of real-time market news with "Positive/Negative/Neutral" analysis specific to client holdings.
*   **Meeting Prep Agent:** One-click generation of personalized meeting agendas and call scripts.
*   **Interactive Chat:** A "Talk to your Data" interface for complex queries.

**Architecture & Codebase:**
*   **Frontend (`app.py`):** Built with Streamlit for a responsive UI, managing session states and dynamic "Agent" tabs.
*   **Intelligence Layer (`utils/ai_agent.py`):** The "Brain" using Google Gemini. It features a novel **"Judge" Agent Pattern** where a superior LLM evaluates conflicting data (internal vs. external) for accuracy.
*   **Market Data Layer (`utils/market_data.py`):** The "Eyes" fetching deep proxies like Volume (Order Book), PE Ratios, and Moving Averages.
*   **Agent Framework (`utils/crew_agent.py`):** A custom multi-agent orchestrator managing distinct roles (Analyst, Risk Officer, Wealth Manager).

**Novel Implementations:**
*   **Black Swan Simulator:** A logic loop that mathematically stresses the portfolio against hypothetical scenarios *before* asking the LLM for advice.
*   **Dual-Agent Search:** Combines Gemini (Internal) and Perplexity (Deep Web) with a consensus mechanism.

## 3. Prompts Used for the Solution
**Portfolio Analysis Agent:**
> "You are an expert Wealth Management AI Assistant. Analyze the client's portfolio risk alignment... Identify any concentration risks... Provide 3 actionable recommendations."

**News Impact (Dual-Agent Judge):**
> "You are a Senior Wealth Manager and 'Insight Judge'. Evaluate which source provided more actionable information... Synthesize a FINAL REPORT..."

**Meeting Prep Agent:**
> "You are an expert Wealth Manager preparing for a client meeting. Create a structured meeting agenda... Tone: Professional, empathetic, and proactive."

## 4. Tech Stack Used
*   **Programming Language:** Python 3.9+
*   **Frontend Framework:** Streamlit
*   **Data Manipulation:** Pandas, NumPy
*   **Visualization:** Plotly Express
*   **Orchestration:** Custom Python-based Agent Framework

## 5. APIs Used
*   **Google Gemini API (`google-generativeai`):** Core reasoning engine for analysis, content generation, and strategy synthesis.
*   **Yahoo Finance API (`yfinance`):** Real-time stock prices, historical data, and market news.
*   **Perplexity API:** Deep web search for verifying market events with citations.

## 6. Tools Used
*   **VS Code:** Primary development environment.
*   **Google AI Studio:** Prompt engineering and testing.
*   **Git/GitHub:** Version control.
