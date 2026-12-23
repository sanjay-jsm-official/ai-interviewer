from app.services.gemini_client import ask_gemini


def generate_questions(resume_text):

    prompt = f"""
    You are an experienced technical interviewer.

    Analyze the following candidate resume.

    Generate 1 technical interview questions based on:

    1. Candidate's technical skills
    2. Work experience
    3. Frameworks and technologies
    4. Real-world project experience
    5. Problem-solving abilities

    Questions should match the candidate's experience level.

    Avoid generic questions.
    Do not provide answers.
    Return only a numbered list of 1 questions.

    Candidate Resume:
    {resume_text}
    """

    questions = ask_gemini(prompt)

    return questions


