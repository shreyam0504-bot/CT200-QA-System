import json
import os

import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env")

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")


PROMPT = """
You are a medical device QA engineer.

Generate software test cases for the supplied document section.

Return ONLY valid JSON.

Format:

{
    "test_cases":[
        {
            "title":"",
            "objective":"",
            "preconditions":"",
            "steps":[
                "...",
                "..."
            ],
            "expected_result":"",
            "priority":"High"
        }
    ]
}

Do not return markdown.
Do not return explanation.
Return JSON only.
"""


def generate_test_cases(section_title, section_body):

    prompt = f"""
{PROMPT}

Section Title:
{section_title}

Section Content:
{section_body}
"""

    response = model.generate_content(prompt)

    text = response.text.strip()

    if text.startswith("```json"):
        text = text.replace("```json", "")
        text = text.replace("```", "")
        text = text.strip()

    try:
        return json.loads(text)

    except Exception:

        return {
            "error": "Gemini returned invalid JSON",
            "raw_output": text
        }


if __name__ == "__main__":

    result = generate_test_cases(
        "Battery Life",
        "Battery lasts for 300 measurements."
    )

    print(json.dumps(result, indent=4))