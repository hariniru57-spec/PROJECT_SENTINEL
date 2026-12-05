
import os
from google import genai

def analyze_system(cpu, ram):
    try:
        client = genai.Client(
            api_key=os.getenv("GEMINI_API_KEY")
        )

        prompt = f"""
        You are an infrastructure monitoring AI.

        Current system readings:
        CPU Usage: {cpu}%
        RAM Usage: {ram}%

        Analyze these readings.
        Explain:
        1. Possible reason for unusual usage.
        2. Potential impact.
        3. Safe recovery suggestions.

        Do not claim a cause is certain without evidence.
        Keep the answer simple and short.
        """

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        return response.text

    except Exception as e:
        return "Gemini analysis error: " + str(e)
