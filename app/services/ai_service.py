import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure API
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Load model
model = genai.GenerativeModel("gemini-1 .5-flash")


def analyze_data(sector: str, data: str):
    try:
        prompt = f"""
        You are a financial analyst.

        Analyze the Indian {sector} sector based on the following data:

        {data}

        Provide:
        - Market Trends
        - Opportunities
        - Risks
        - Final Conclusion
        """

        response = model.generate_content(prompt)

        return response.text

    except Exception as e:
        return f"AI Error: {str(e)}"