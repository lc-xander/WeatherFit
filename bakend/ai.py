import os
from groq import Groq
from dotenv import load_dotenv
import json
load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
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
