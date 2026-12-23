# AI Resume-Based Interviewer 🤖

An AI-powered technical interview platform built with **Python, FastAPI, and Google Gemini**.

The goal of this project is to automate technical interviews by analyzing candidate resumes, generating personalized interview questions, conducting interviews, and evaluating candidate answers using Generative AI.

## 🚀 Project Overview

The AI Interviewer analyzes a candidate's resume and generates technical interview questions based on their skills, experience, frameworks, and projects.

Candidates can answer questions, and AI evaluates their responses to provide scores, feedback, strengths, and areas for improvement.

## ✨ Features

### 1. Resume Upload
- Upload candidate resumes in PDF format.
- Extract text from uploaded PDF files.
- Prepare resume content for AI analysis.

### 2. Resume Analysis
- Extract technical skills from resumes.
- Identify technologies and frameworks.
- Analyze candidate experience and background.

### 3. AI Question Generation
- Generate dynamic technical interview questions using Google Gemini.
- Generate questions based on resume content.
- Avoid fixed or hardcoded interview questions.
- Match questions with the candidate's technical experience.

### 4. Interview Management
- Create unique interview sessions.
- Generate unique interview IDs.
- Display questions one by one.
- Store candidate answers.
- Track answered and remaining questions.
- Manage interview progress.

### 5. AI Answer Evaluation (In Development)
- Evaluate candidate answers using AI.
- Generate scores out of 10.
- Provide feedback on technical knowledge.
- Identify strengths and areas for improvement.

## 🛠️ Technologies Used

- Python
- FastAPI
- Google Gemini API
- Google GenAI SDK
- PyPDF
- Pydantic
- Python Dotenv
- REST API

## 📂 Project Structure

```text
ai-interviewer/
│
├── main.py
├── resume_analyzer.py
├── question_generator.py
├── answer_evaluator.py
├── interview_manager.py
├── gemini_client.py
│
├── test_analyzer.py
├── test_questions.py
├── test_gemini.py
├── test_interview.py
├── test_evaluator.py
│
├── uploads/
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/sanjay-jsm-official/ai-interviewer.git
```

### 2. Navigate to the project

```bash
cd ai-interviewer
```

### 3. Create a virtual environment

```bash
python3 -m venv venv
```

### 4. Activate the virtual environment

```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Gemini API

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Get your API key from Google AI Studio:

https://aistudio.google.com/

### 7. Run the application

```bash
uvicorn main:app --reload
```

Open the API documentation:

http://127.0.0.1:8000/docs

## 🔌 Current API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Application status |
| POST | `/upload-resume` | Upload candidate resume |
| GET | `/read-resume` | Extract resume text |
| GET | `/analyze-resume` | Analyze resume skills |
| GET | `/generate-questions` | Generate AI interview questions |

## 🗺️ Development Roadmap

- [x] FastAPI application setup
- [x] PDF resume upload
- [x] Resume text extraction
- [x] Basic resume skill analysis
- [x] Google Gemini API integration
- [x] Dynamic interview question generation
- [x] Interview session management
- [x] Next question functionality
- [x] Candidate answer submission
- [ ] AI-powered answer evaluation
- [ ] Follow-up questions based on candidate answers
- [ ] Database integration for interview sessions
- [ ] Candidate interview reports
- [ ] Voice-based interviews
- [ ] Speech-to-text integration
- [ ] Text-to-speech integration
- [ ] Frontend dashboard
- [ ] Deployment

## 🎯 Project Goal

Build a complete AI-powered interview platform that can act as a virtual technical interviewer.

The system will understand candidate resumes, ask relevant technical questions, interact with candidates, evaluate their knowledge, and generate detailed interview reports.

This is an ongoing learning and development project focused on Python, Generative AI, LLM integration, and real-world AI application development.

## 👨‍💻 Author

**Sanjay Goyal**

GitHub: https://github.com/sanjay-jsm-official

---

*Built with Python and Generative AI.*
