import google.generativeai as genai
import os
import json
from .perplexity_search import search_market_news

# Configure API Key
# Ideally, this should be loaded from environment variables or a config file
# For the hackathon, we can ask the user to input it in the UI or set it here.
# We will check for the env var first.

def configure_genai(api_key):
    if api_key:
        genai.configure(api_key=api_key)
        return True
    return False

def get_portfolio_analysis(client_profile, market_summary):
    """
    Generates a portfolio analysis using Gemini.
    """
    model = genai.GenerativeModel('gemini-2.5-flash')
    
    prompt = f"""
    You are an expert Wealth Management AI Assistant.
    
    **Client Profile:**
    {json.dumps(client_profile, indent=2)}
    
    **Market Context (Deep Technical & Fundamental Data):**
    {market_summary.to_string() if hasattr(market_summary, 'to_string') else market_summary}
    
    **Task:**
    1. **Deep Dive Analysis:** Analyze the portfolio using the provided **Fundamental Details** (Debt-to-Equity, PE Ratio, Margins) and **Technical Details** (50/200 Day Averages, Volume).
    2. **Risk Check:** specific check on **Debt** levels and **Company Announcements** (News).
    3. Identify 1 key opportunity (undervalued/growth) and 1 key risk (overleveraged/downtrend).
    4. Provide 3 short bullet points for "Action Plan".
    
    **Output Format:**
    Return a concise summary (max 200 words). Use emojis.
    *   **Portfolio Health:** [Rating 1-10] - [Brief summary of Fundamentals/Technicals]
    *   **Key Insight (Fundamental):** [One sentence on Debt/PE/Growth]
    *   **Key Insight (Technical):** [One sentence on Trends/Volume]
    *   **Actions:**
        *   [Action 1]
        *   [Action 2]
        *   [Action 3]
    """
    
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error generating analysis: {e}"

def chat_with_agent(query, context):
    """
    Chat with the agent about a specific client context.
    """
    model = genai.GenerativeModel('gemini-2.5-flash')
    
    prompt = f"""
    Context:
    {context}
    
    User Query: {query}
    
    Answer as a helpful Wealth Manager Assistant. Keep it concise.
    """
    
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error responding to chat: {e}"

def analyze_news_impact(news_items, portfolio, api_key=None, pplx_api_key=None):
    """
    Analyzes news headlines using a DUAL AGENT approach (Gemini + Perplexity).
    """
    if api_key:
        genai.configure(api_key=api_key)
        
    model = genai.GenerativeModel('gemini-2.5-flash')
    
    # 1. Gemini Analysis (Base)
    gemini_prompt = f"""
    You are a Financial News Analyst.
    
    **Client Portfolio:**
    {json.dumps(portfolio, indent=2)}
    
    **Recent Market News (from local feed):**
    {json.dumps(news_items, indent=2)}
    
    **Task:**
    1. Identify relevant news.
    2. Classify sentiment (POSITIVE/NEGATIVE/NEUTRAL).
    3. Provide an "Impact Summary".
    """
    
    gemini_output = ""
    try:
        gemini_output = model.generate_content(gemini_prompt).text
    except Exception as e:
        gemini_output = f"Gemini Analysis Failed: {e}"

    # 2. Perplexity Analysis (Deep Research)
    pplx_output = ""
    if pplx_api_key:
        try:
            tickers = list(portfolio.keys())
            query = f"Latest reliable market news and impact analysis for {', '.join(tickers)}. Focus on events from the last 24 hours that affect stock price."
            pplx_output = search_market_news(query, pplx_api_key)
        except Exception as e:
            pplx_output = f"Perplexity Search Failed: {e}"
    else:
        pplx_output = "Perplexity API Key not provided."

    # 3. The "Judge" (Consensus & Synthesis)
    # If both worked, we ask Gemini to synthesize.
    
    judge_prompt = f"""
    You are a Senior Wealth Manager and "Insight Judge".
    
    You have received two reports on the client's portfolio news impact.
    
    **Source A (Internal Data Analyst - Gemini):**
    {gemini_output}
    
    **Source B (Deep Web Researcher - Perplexity):**
    {pplx_output}
    
    **Task:**
    1. Evaluate which source provided more actionable/recent/relevant information. 
       - If Source B has citations and newer data, prioritize it.
       - If Source A is more specific to the portfolio structure, value that.
    2. Synthesize a FINAL REPORT that takes the BEST parts of both.
    3. Explicitly state: "🏆 Insight Source: [Name]" at the bottom, explaining why it was chosen (e.g., "Perplexity chosen for real-time citations" or "Gemini chosen for portfolio context" or "Hybrid Synthesis").
    
    **Final Output Format:**
    Markdown.
    """
    
    try:
        final_verdict = model.generate_content(judge_prompt).text
        return final_verdict
    except Exception as e:
        return f"Error in synthesis: {e}\n\nRaw Gemini: {gemini_output}\n\nRaw Perplexity: {pplx_output}"

def generate_meeting_agenda(client_profile, api_key=None):
    """
    Generates a meeting agenda and script for the wealth manager.
    """
    if api_key:
        genai.configure(api_key=api_key)

    model = genai.GenerativeModel('gemini-2.5-flash')
    
    prompt = f"""
    You are an expert Wealth Manager preparing for a client meeting.
    
    **Client Profile:**
    {json.dumps(client_profile, indent=2)}
    
    **Task:**
    Create a structured meeting agenda and a "Call Script".
    
    **Agenda Structure:**
    1. **Ice Breaker**: Personalized based on age/interests (infer from profile).
    2. **Portfolio Review**: High-level performance summary.
    3. **Goal Check-in**: Specific discussion points for their goal ({client_profile.get('FinancialGoal')}).
    4. **Action Items**: 2-3 proposed changes or products to discuss.
    
    **Tone:** Professional, empathetic, and proactive.
    """
    
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error generating agenda: {e}"

def run_scenario_simulation(portfolio, scenario, client_profile, api_key=None):
    """
    Simulates a market scenario and generates a rescue plan.
    Returns a Markdown string with Impact Analysis and Actionable Plan.
    """
    if api_key:
        genai.configure(api_key=api_key)
    
    model = genai.GenerativeModel('gemini-2.5-flash')
    
    prompt = f"""
    You are an expert Risk Manager and Agentic AI for a Wealth Management firm.
    
    CLIENT PROFILE:
    {json.dumps(client_profile, indent=2)}
    
    CURRENT PORTFOLIO:
    {json.dumps(portfolio, indent=2)}
    
    SCENARIO TO SIMULATE:
    "{scenario}"
    
    YOUR TASK:
    1. **Impact Calculation:** Estimate the percentage drop/gain for EACH holding based on the scenario. Calculate the total projected loss in Dollars ($).
    2. **Rescue Plan:** Propose specific, actionable trades to mitigate this risk immediately.
    
    OUTPUT FORMAT (Markdown):
    ## 📉 Scenario Impact Analysis
    **Scenario:** "{scenario}"
    
    **Projected Portfolio Impact:**
    *   **Total Projected Loss:** $[Amount]
    *   **New Portfolio Value:** $[Amount]
    *   **Risk Score Change:** [Old] -> [New]
    
    ### Holding-Level Impact
    | Ticker | Current Value | Est. Change (%) | Est. New Value |
    | :--- | :--- | :--- | :--- |
    | [Ticker] | $[Value] | [+/- %] | $[Value] |
    ...
    
    ## 🛡️ "Rescue Plan" Recommendations
    *Actionable trades to protect the client.*
    
    *   **[ACTION: SELL/BUY]** [Ticker] - [Amount/Percentage]
        *   *Reasoning:* [Why?]
    *   ...
    
    ## 📧 Draft Client Communication
    *Subject: Protection Strategy regarding [Scenario]*
    
    "Dear {client_profile.get('Surname')}, given the potential for [Scenario], I've analyzed your portfolio. We project a potential impact of [Loss Amount]. However, I have a proactive plan to reduce this risk..."
    """
    
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error running simulation: {e}"
