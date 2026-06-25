import openai

from app.core.config import settings


class OpenAIClient:
    def __init__(self, api_key: str | None = None):
        openai.api_key = api_key or settings.openai_api_key

    def chat_completion(self, prompt: str, system_prompt: str | None = None) -> str:
        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})

        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=messages,
            max_tokens=500,
            temperature=0.7,
        )
        return response.choices[0].message.content.strip()
