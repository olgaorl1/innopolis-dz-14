from services.ysdk import sdk
from typing import List, Dict



SYSTEM_PREFIX = {"role": "system", "text": "Ты лаконичный и информативный ассистент."}

def ask_ai(context: List[Dict],
           temperature: float=0.8,
           max_tokens: int = 500):
    model = sdk.models.completions("yandexgpt-lite")
    model = model.configure(
        temperature=temperature,
        max_tokens=max_tokens,
    )

    messages = [SYSTEM_PREFIX] + context
    response = model.run(messages)
    return response

def get_response_text(response):
    return response[0].text