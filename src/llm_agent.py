import os

from google import genai
from pathlib import Path
from dotenv import load_dotenv
import os

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")



client=genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


class LLMReportGenerator:

    def generate(self,metrics,rag_result):

        prompt=f"""

You are a PMO Director preparing a weekly portfolio review for executive leadership.

Project Metrics

{metrics}

Business Decision

{rag_result}


Instructions:
- Base your response only on the supplied metrics.
- Do not invent facts.
- Use concise executive language.
- Mention both positive and negative indicators.
- Highlight blockers from recent comments if present.
- End with three prioritized recommendations.
You MUST NOT infer severity.

If comments mention pending work,
describe them as pending actions.

Do not call something a blocker unless the data explicitly states it.

Return Markdown with these headings:

# Executive Summary

# Health Assessment

# Key Risks

# Recommended Actions

"""

        response=client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        return response.text