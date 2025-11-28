from openai import OpenAI
from django.conf import settings

def generate_ai_response(user_text):
    try:
        client = OpenAI(api_key=settings.OPENAI_API_KEY)
        response = client.responses.create(
            model="gpt-4.1-mini",
            input=f"You are a polite IVR phone assistant. Respond conversationally.\nUser: {user_text}"
        )
        return response.output_text.strip()
    except Exception as e:
        print("AI ERROR:", e)
        return "Sorry, I'm having trouble responding right now."
