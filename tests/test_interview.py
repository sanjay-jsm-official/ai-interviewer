from app.services.interview_manager import (
    create_interview,
    get_next_question,
    submit_answer
)

questions = """
1. What is PHP?
2. Explain WordPress hooks.
3. What is MySQL?
"""

# Create interview
result = create_interview(questions)

interview_id = result["interview_id"]

# Get first question
question = get_next_question(interview_id)
print("Question:", question)

# Submit candidate answer
answer = "PHP is a server-side scripting language."

result = submit_answer(interview_id, answer)

print("\nAnswer submission:", result)

# Get second question
question = get_next_question(interview_id)

print("\nNext question:", question)
