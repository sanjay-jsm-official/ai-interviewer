import uuid
import re

# Temporary storage for interview sessions
interview_sessions = {}


def create_interview(questions):

    # Convert Gemini response into a list of questions
    if isinstance(questions, str):
        questions = [
            re.sub(r"^\s*\d+[\.\)]\s*", "", line).strip()
            for line in questions.splitlines()
            if line.strip()
        ]

    # Generate unique interview ID
    interview_id = str(uuid.uuid4())

    # Store interview details
    interview_sessions[interview_id] = {
        "questions": questions,
        "current_question": 0,
        "answers": []
    }

    return {
        "interview_id": interview_id,
        "total_questions": len(questions),
        "first_question": questions[0] if questions else None
    }

def get_next_question(interview_id):

    if interview_id not in interview_sessions:
        return {"error": "Interview not found"}

    session = interview_sessions[interview_id]

    current_index = session["current_question"]

    if current_index >= len(session["questions"]):
        return {"message": "Interview completed"}

    question = session["questions"][current_index]

    return {
        "question_number": current_index + 1,
        "question": question,
        "total_questions": len(session["questions"])
    }

def submit_answer(interview_id, answer):

    if interview_id not in interview_sessions:
        return {"error": "Interview not found"}

    session = interview_sessions[interview_id]

    current_index = session["current_question"]

    if current_index >= len(session["questions"]):
        return {"error": "Interview already completed"}

    if not answer.strip():
        return {"error": "Answer cannot be empty"}

    # Store candidate answer
    session["answers"].append({
        "question": session["questions"][current_index],
        "answer": answer
    })

    # Move to next question
    session["current_question"] += 1

    return {
        "message": "Answer submitted successfully",
        "answered_questions": len(session["answers"]),
        "remaining_questions": len(session["questions"]) - session["current_question"]
    }
