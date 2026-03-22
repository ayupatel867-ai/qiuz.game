class Question:
    def __init__(self,question,options,answer):
        self.question = question
        self.options =  options
        self.answer = answer
    
class quizgame:
    def __init__(self):
        self.question = []
        self.score = 0
    def add_question(self,question):
        self.question.append(question)
    
    def start(self):
        for q in self.question:
            print("\n" + q.question)
            for option in q.options:
              print(option)
            user_answer = input("enter youe answeer :")

            if user_answer.lower() == q.answer.lower():
                print("correct")
                self.score += 1
            else:
                print("wrong answer ")
            
            
        print("\n your final score",self.score,"/",len(self.question))


q1 = Question(
    "what is the capital of india ",
    ["A. delhi","B .mumbai","C.chennai","D. calcutta"],
    "A"
    )
q2 = Question(
    "what is the famous place in bhopal",
    ["A. old city","B. lake view","C.kerwa dam","D. van vihar"],
    "B"
    )
q3 = Question(
    "what is the famous food of bhopal",
    ["A.Chai","B.poha","c.samsoa","D.aloo bada"],
    "A"
    )
q4 = Question(
    "who is famous person oriental",
    ["A. Ayush patel","B. Abhishek chouhan","C.Arpit patel","D. Sidduuu Don"],
    "A"
    )


game = quizgame()
game.add_question(q1)
game.add_question(q2)
game.add_question(q3)
game.add_question(q4)

game.start()