import uuid
import re
import json
from app.database.connection import get_db_connection

# Temporary storage for interview sessions
interview_sessions = {}


def create_interview(questions):

    if isinstance(questions, str):
        questions = [
            re.sub(r"^\s*\d+[\.\)]\s*", "", line).strip()
            for line in questions.splitlines()
            if line.strip()
        ]

    interview_id = str(uuid.uuid4())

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

    return {
        "question_number": current_index + 1,
        "question": session["questions"][current_index],
        "total_questions": len(session["questions"])
    }


def submit_answer(interview_id, answer, evaluation=None):

    if interview_id not in interview_sessions:
        return {"error": "Interview not found"}

    session = interview_sessions[interview_id]

    current_index = session["current_question"]

    if current_index >= len(session["questions"]):
        return {"error": "Interview already completed"}

    if not answer.strip():
        return {"error": "Answer cannot be empty"}

    # Store question, answer and AI evaluation
    session["answers"].append({
        "question": session["questions"][current_index],
        "answer": answer,
        "evaluation": evaluation
    })

    session["current_question"] += 1

    return {
        "message": "Answer submitted successfully",
        "answered_questions": len(session["answers"]),
        "remaining_questions": (
            len(session["questions"]) - session["current_question"]
        )
    }


def get_interview_result(interview_id):

    if interview_id not in interview_sessions:
        return {"error": "Interview not found"}

    session = interview_sessions[interview_id]

    return {
        "interview_id": interview_id,
        "total_questions": len(session["questions"]),
        "answered_questions": len(session["answers"]),
        "answers": session["answers"]
    }




def save_interview_result(interview_id, user_id):

    result = get_interview_result(interview_id)

    if "error" in result:
        return result

    answers = result["answers"]

    if not answers:
        return {"error": "No answers found"}

    total_score = 0

    for answer in answers:
        evaluation = answer.get("evaluation") or {}
        total_score += float(evaluation.get("score", 0))

    # Calculate percentage
    percentage = round(
        (total_score / (len(answers) * 10)) * 100, 2
    )

    connection = get_db_connection()
    cursor = connection.cursor()

    sql = """
        INSERT INTO interview_results
        (user_id, total_questions, total_score, result_details)
        VALUES (%s, %s, %s, %s)
    """

    try:
        cursor.execute(sql, (
            user_id,
            len(answers),
            percentage,
            json.dumps(result)
        ))

        connection.commit()

        return {
            "result_id": cursor.lastrowid,
            "total_score": percentage
        }

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()
