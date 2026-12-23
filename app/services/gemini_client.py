import os
import time
from dotenv import load_dotenv
from google import genai
from google.genai.errors import ServerError

# Load environment variables
load_dotenv()

# Get API key
api_key = os.getenv("GEMINI_API_KEY")

# Connect to Gemini
client = genai.Client(api_key=api_key)


def ask_gemini(prompt):

    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt
            )

            return response.text

        except ServerError as e:

            if e.code == 503:
                print(f"Gemini busy. Retry attempt {attempt + 1}/3")

                if attempt < 2:
                    time.sleep(2 ** attempt)
                else:
                    return "Gemini is temporarily unavailable. Please try again later."

            else:
                raise

