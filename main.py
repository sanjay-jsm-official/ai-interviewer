from fastapi import FastAPI, UploadFile, File, HTTPException
from pypdf import PdfReader
import os
from resume_analyzer import analyze_resume
from question_generator import generate_questions

app = FastAPI(title="AI Resume Interviewer")

UPLOAD_FOLDER = "uploads"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.get("/")
def home():
    return {
        "message": "Welcome to AI Resume Interviewer",
        "status": "Application is running"
    }


@app.post("/upload-resume")
async def upload_resume(file: UploadFile = File(...)):

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed"
        )

    file_path = os.path.join(UPLOAD_FOLDER, file.filename)

    content = await file.read()

    with open(file_path, "wb") as f:
        f.write(content)

    return {
        "message": "Resume uploaded successfully",
        "filename": file.filename
    }
    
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
