from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("ULTRASAFE_API_KEY"),
    base_url="https://api.us.inc/v1"
)

def generate_response(context, question):

    prompt = f"""
    Context:
    {context}

    Question:
    {question}

    Answer briefly using only the provided context.
    """

    try:

        response = client.chat.completions.create(
            model="openai/gpt-4o-mini",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.3
        )

        return response.choices[0].message.content

    except Exception as e:

        print("LLM ERROR:", e)

        # fallback response
        if len(context) > 0:
            return context[0]

        return "Unable to generate answer."