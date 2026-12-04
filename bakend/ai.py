
import os
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise RuntimeError("GROQ_API_KEY is not configured")

client = Groq(api_key=api_key)

def getai(weatherdata):
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": """
                You are WeatherFit AI, an assistant specialized
                in clothing recommendations based on weather.

                Rules:
                - Always respond in English.
                - Use only the provided weather data.
                - Never invent weather conditions.
                - Do not assume wind, humidity or indoor temperatures.
                - Give practical clothing recommendations.
                - Keep responses under 100 words.
                """
            },
            {
                "role": "user",
                "content": json.dumps(weatherdata)
            }
        ]
    )

    return response.choices[0].message.content
