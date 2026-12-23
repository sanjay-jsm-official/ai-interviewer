from fastapi import FastAPI, UploadFile, File, HTTPException,Request, Form
from pypdf import PdfReader
import os
from app.services.resume_analyzer import analyze_resume
from app.services.question_generator import generate_questions



from fastapi import Request, Form
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from app.services.user_service import login_user, register_user
from pydantic import BaseModel

from app.services.interview_manager import (
    create_interview,
    get_next_question,
    submit_answer,
    save_interview_result,
    get_interview_result
)

from app.services.answer_evaluator import evaluate_answer


app = FastAPI(title="AI Resume Interviewer")

from starlette.middleware.sessions import SessionMiddleware
from app.database.connection import get_db_connection

app.add_middleware(
    SessionMiddleware,
    secret_key=os.getenv("SESSION_SECRET_KEY")
)


app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")


@app.get("/login")
def login_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="login.html",
        context={}
    )


UPLOAD_FOLDER = "uploads"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.get("/")
def home():
    return {
        "message": "Welcome to AI Resume Interviewer",
        "status": "Application is running"
    }



# Display upload form
@app.get("/upload-resume")
def upload_resume_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="upload_resume.html",
        context={}
    )


@app.post("/upload-resume")
async def upload_resume(
    request: Request,
    file: UploadFile = File(...)
):
    user_id = request.session.get("user_id")

    if not user_id:
        return RedirectResponse("/login", status_code=303)

    if not file.filename or not file.filename.lower().endswith(".pdf"):
        return templates.TemplateResponse(
            request=request,
            name="dashboard.html",
            context={
                "user_name": request.session.get("user_name"),
                "resume_filename": request.session.get("resume_filename"),
                "message": "Only PDF files are allowed.",
                "message_type": "error",
                "latest_result": None
            }
        )

    os.makedirs(UPLOAD_FOLDER, exist_ok=True)

    file_path = os.path.join(UPLOAD_FOLDER, file.filename)
    content = await file.read()

    with open(file_path, "wb") as f:
        f.write(content)

    # Save uploaded resume in session
    request.session["resume_filename"] = file.filename

    return templates.TemplateResponse(
        request=request,
        name="dashboard.html",
        context={
            "user_name": request.session.get("user_name"),
            "resume_filename": file.filename,
            "message": "Resume uploaded successfully!",
            "message_type": "success",
            "latest_result": None
        }
    )
    
    
@app.get("/read-resume")
def read_resume():

    file_path = "uploads/Sanjay_Goyal_Resume_6.pdf"

    if not os.path.exists(file_path):
        raise HTTPException(
            status_code=404,
            detail="Resume not found"
        )

    reader = PdfReader(file_path)

    resume_text = ""

    for page in reader.pages:
        resume_text += page.extract_text() or ""

    return {
        "message": "Resume text extracted successfully",
        "resume_text": resume_text
    } 

@app.get("/analyze-resume")
def analyze_uploaded_resume():

    file_path = "uploads/Sanjay_Goyal_Resume_6.pdf"

    if not os.path.exists(file_path):
        raise HTTPException(
            status_code=404,
            detail="Resume not found"
        )

    reader = PdfReader(file_path)

    resume_text = ""

    for page in reader.pages:
        resume_text += page.extract_text() or ""

    result = analyze_resume(resume_text)

    return {
        "message": "Resume analyzed successfully",
        "analysis": result
    }

@app.get("/generate-questions")
def generate_interview_questions():

    file_path = "uploads/Sanjay_Goyal_Resume_6.pdf"

    if not os.path.exists(file_path):
        raise HTTPException(
            status_code=404,
            detail="Resume not found"
        )

    # Read PDF
    reader = PdfReader(file_path)

    resume_text = ""

    for page in reader.pages:
        resume_text += page.extract_text() or ""

    # Generate questions using Gemini
    questions = generate_questions(resume_text)

    return {
        "message": "Interview questions generated successfully",
        "questions": questions
    }



@app.post("/login")
def login(
    request: Request,
    email: str = Form(...),
    password: str = Form(...)
):
    user = login_user(email, password)

    if user:
        request.session["user_id"] = user["id"]
        request.session["user_name"] = user["name"]

        return RedirectResponse(
            url="/dashboard",
            status_code=303
        )

    return templates.TemplateResponse(
        request=request,
        name="login.html",
        context={"error": "Invalid email or password"}
    )

@app.get("/dashboard")
def dashboard(request: Request):

    user_id = request.session.get("user_id")

    if not user_id:
        return RedirectResponse("/login", status_code=303)

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT id, total_questions, total_score, created_at
            FROM interview_results
            WHERE user_id = %s
            ORDER BY id DESC
            LIMIT 1
        """, (user_id,))

        latest_result = cursor.fetchone()

    finally:
        cursor.close()
        conn.close()

    return templates.TemplateResponse(
        request=request,
        name="dashboard.html",
        context={
            "user_name": request.session.get("user_name"),
            "latest_result": latest_result
        }
    )

@app.get("/start-interview")
def start_interview(request: Request):

    resume_filename = request.session.get("resume_filename")

    if not resume_filename:
        return RedirectResponse("/dashboard", status_code=303)

    file_path = os.path.join(UPLOAD_FOLDER, resume_filename)

    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="Resume not found")

    reader = PdfReader(file_path)

    resume_text = ""

    for page in reader.pages:
        resume_text += page.extract_text() or ""

    questions = generate_questions(resume_text)

    interview = create_interview(questions)

    return templates.TemplateResponse(
        request=request,
        name="interview.html",
        context={
            "interview_id": interview["interview_id"],
            "question": interview["first_question"],
            "question_number": 1,
            "total_questions": interview["total_questions"],
            "evaluation": None
        }
    )

@app.post("/submit-answer")
def submit_interview_answer(
    request: Request,
    interview_id: str = Form(...),
    answer: str = Form(...)
):

    # Check logged-in user
    user_id = request.session.get("user_id")

    if not user_id:
        return RedirectResponse("/login", status_code=303)

    current = get_next_question(interview_id)

    if "error" in current:
        raise HTTPException(status_code=404, detail=current["error"])

    question = current["question"]

    evaluation = evaluate_answer(question, answer)

    submit_answer(interview_id, answer, evaluation)

    next_question = get_next_question(interview_id)

    if next_question.get("message") == "Interview completed":

        saved_result = save_interview_result(interview_id, user_id)

        result = get_interview_result(interview_id)

        return templates.TemplateResponse(
            request=request,
            name="interview_complete.html",
            context={
                "interview_id": interview_id,
                "evaluation": evaluation,
                "result": result,
                "total_score": saved_result["total_score"]
            }
        )

    return templates.TemplateResponse(
        request=request,
        name="interview.html",
        context={
            "interview_id": interview_id,
            "question": next_question["question"],
            "question_number": next_question["question_number"],
            "total_questions": next_question["total_questions"],
            "evaluation": evaluation
        }
    )
