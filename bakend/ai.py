import os
from groq import Groq
from dotenv import load_dotenv
load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
def getai(weatherdata):
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        tool_choice="none",
        messages=[
            {
                "role": "system",
                "content": """
                you are WeatherFit AI, an assistant specialized
                in clothing recommendations based on weather.

                use the weather data provided.
                never invent weather conditions.

                
                give practical clothing recommendations.
                """
            },
            {
                "role": "user",
                "content": str(weatherdata)
            }
        ]
    )
