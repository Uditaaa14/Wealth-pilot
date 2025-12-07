import requests
import json

def search_market_news(query, api_key):
    """
    Searches for market news using the Perplexity API.
    Returns a string containing the cited answer.
    """
    url = "https://api.perplexity.ai/chat/completions"

    payload = {
        "model": "sonar-pro",
        "messages": [
            {
                "role": "system",
                "content": "You are a financial research assistant. Provide detailed, cited market news and analysis based on the user's query. Focus on recent events and their impact."
            },
            {
                "role": "user",
                "content": query
            }
        ],
        "temperature": 0.2,
        "top_p": 0.9,
        "return_citations": True,
        "search_domain_filter": ["bloomberg.com", "ft.com", "cnbc.com", "reuters.com", "wsj.com", "finance.yahoo.com"]
    }

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    try:
        response = requests.request("POST", url, json=payload, headers=headers)
        if response.status_code == 200:
            data = response.json()
            content = data['choices'][0]['message']['content']
            citations = data.get('citations', [])
            
            # Format citations at the bottom if not already embedded
            if citations:
                content += "\n\n**Sources:**\n"
                for i, citation in enumerate(citations):
                    content += f"{i+1}. {citation}\n"
            
            return content
        else:
            return f"Perplexity API Error: {response.status_code} - {response.text}"
    except Exception as e:
        return f"Error connecting to Perplexity: {e}"
