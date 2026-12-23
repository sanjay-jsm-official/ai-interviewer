from app.services.question_generator import generate_questions

resume_text = """
I have 14 years of experience in web development.

Skills:
PHP, WordPress, Joomla, MySQL, JavaScript, Laravel.

Experience:
Developed custom WordPress plugins,
Joomla extensions, and PHP applications.
Worked with MySQL databases and REST APIs.
"""

questions = generate_questions(resume_text)

print("\nGenerated Interview Questions:\n")
print(questions)
