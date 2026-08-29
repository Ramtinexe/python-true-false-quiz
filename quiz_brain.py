class Brain:
    def __init__(self , question_data):
        self.question_number = 0
        self.score = 0
        self.question_list = question_data



    def still_have_a_question(self):
        return self.question_number < len(self.question_list)




    def next_question(self):
        current_question = self.question_list[self.question_number]
        user_answer = input(f"Q.{self.question_number+1} : {current_question.text} 'True or False' : \n").lower()
        self.check_answer(user_answer, current_question.answer)
        self.question_number += 1




    def check_answer(self , user_answer , correct_answer):
        if user_answer == correct_answer.lower():
            print("Correct!")
            self.score += 1
        else:
            print("Incorrect!")
        print(f"the correct answer is {correct_answer}.")
        print(f"Your current score is {self.score}/{self.question_number+1}.")
        print("\n")
