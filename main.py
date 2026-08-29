from data import question_data
from question_model import Question
from quiz_brain import  Brain

question_bank = []

for item in question_data:
    question_bank.append(Question(item["text"], item["answer"]))


quiz = Brain(question_bank)
while quiz.still_have_a_question():
    quiz.next_question()


print("You've completed the quiz\n")
print(f"Your final score was: {quiz.score}/{quiz.question_number}")