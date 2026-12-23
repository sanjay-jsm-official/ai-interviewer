from gemini_client import ask_gemini


def evaluate_answer(question, answer):

    prompt = f"""
    You are an experienced technical interviewer.

    Evaluate the candidate's answer.

    Question:
    {question}

    Candidate Answer:
    {answer}

    Evaluate based on:
    1. Technical correctness
    2. Understanding
    3. Completeness

    Return:
    Score out of 10
    Feedback
    Strengths
    Improvements
    """

    result = ask_gemini(prompt)

    return result
