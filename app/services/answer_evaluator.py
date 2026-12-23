import json
from app.services.gemini_client import ask_gemini


def evaluate_answer(question, answer):

    prompt = f"""
    You are an experienced technical interviewer.

    Evaluate the candidate's answer based on:
    1. Technical correctness
    2. Understanding
    3. Completeness

    Question:
    {question}

    Candidate Answer:
    {answer}

    Return only valid JSON in this format:
    {{
        "score": 7,
        "feedback": "Good understanding of the topic.",
        "strengths": "Correct explanation.",
        "improvements": "Include a practical example."
    }}

    The score must be a number between 0 and 10.
    """

    result = ask_gemini(prompt)

    # Remove Markdown formatting if Gemini adds it
    result = result.strip()

    if result.startswith("```"):
        result = result.split("\n", 1)[1]
        result = result.rsplit("```", 1)[0].strip()

    return json.loads(result)
