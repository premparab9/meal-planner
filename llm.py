import json
from openai import OpenAI

from config import settings
from prompts import SYSTEM_PROMPT


class LLMService:

    def __init__(self):
        self.client = OpenAI(
            api_key=settings.API_KEY,
            base_url=settings.BASE_URL
        )

    def generate_meal_plan(self, user_prompt: str):

        response = self.client.chat.completions.create(
            model=settings.MODEL,
            temperature=0.7,
            response_format={"type": "json_object"},
            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },
                {
                    "role": "user",
                    "content": user_prompt
                }
            ]
        )

        content = response.choices[0].message.content

        try:
            return json.loads(content)

        except Exception:
            raise Exception(
                "The AI returned an invalid JSON response."
            )


llm_service = LLMService()