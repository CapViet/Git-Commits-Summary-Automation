import requests

def enhance_standup(text: str) -> str:
    prompt = f"""
    You are a senior software engineer.
    Improve the following daily standup:

    - Be concise
    - Highlight key achievements
    - Identify risks or missing updates
    - Use a professional tone

    Standup:
    {text}
    """

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3",
            "prompt": prompt,
            "stream": False,
            "temperature": 0.2
        }
    )

    return response.json()["response"]
