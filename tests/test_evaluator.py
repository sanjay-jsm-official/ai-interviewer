from app.services.answer_evaluator import evaluate_answer

question = "What is PHP?"

answer = "PHP is a server-side scripting language used to develop dynamic websites."

result = evaluate_answer(question, answer)

print("AI Evaluation:")
print(result)
