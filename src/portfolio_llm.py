import os
import json
from google import genai
from dotenv import load_dotenv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


class PortfolioLLM:

    def generate(self, portfolio):

        prompt = f"""
You are a VP of Professional Services.


You are preparing slides for a VP to present to a client.

IMPORTANT RULES:

- Return ONLY valid JSON.
- Keep every bullet under 12 words.
- Maximum 5 bullets per section.
- Use concise executive language.
- No paragraphs.
- No markdown.
- No bold (**).
- No numbering.
- No explanations.
- One idea per bullet.


Portfolio Metrics

{json.dumps(portfolio, indent=2)}

Tasks

1. Identify portfolio trends.

2. Highlight emerging risks.

3. Identify projects needing executive attention.

4. Recommend organization-level actions.

Return ONLY valid JSON in this format:

{{
    "executive_summary": "...",
    "trends": [
        "...",
        "..."
    ],
    "emerging_risks": [
        "...",
        "..."
    ],
    "recommendations": [
        "...",
        "..."
    ]
}}
"""

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        return response.text