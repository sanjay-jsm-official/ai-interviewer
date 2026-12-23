from app.services.resume_analyzer import analyze_resume

resume = """
I have 5 years of experience in Python,
Django, MySQL and FastAPI development.
"""

result = analyze_resume(resume)

print(result)
