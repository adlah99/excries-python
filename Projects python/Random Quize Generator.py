#Trivia Game
#List of questions
#store the answers
#randomly pick questions
#see if they are correct
#keep track of the score
#tell the user their score



import random
import json
import time


def load_questions():
    with open("c:/Users/WAFAco/Desktop/vs code/Projects python/questions.json","r")as f:
        data = json.load(f)["questions"]
        return data
# quiz=load_questions()
# print(quiz)
def get_random_question(questions,num_questions):
    if num_questions>len(questions):
        num_questions=len(questions)
    random_question=random.sample(questions,num_questions)
    return random_question
def ask_question(question):
    print(question["question"])
    for i,option in enumerate(question["choices"]):
        print(str(i+1) + ".", option)
    number = int(input("Select your correct number:"))
    if number <1 or number>len(question["choices"]):
        print("Invalid choees")
        return False
    correct = question["choices"][number-1]==question["answer"]
    return correct



questions =load_questions()
totol_questions= int(input("Enter the number questions:"))
random_questions=get_random_question(questions, totol_questions)
# print(ran)
correct=0
start_time=time.time()
for question in random_questions:
    is_correct=ask_question(question)
    print("------------------------------>")
    if is_correct:
        correct+=1
completed_time=time.time()-start_time
print("summary")
print(f"total question:{totol_questions}")
print(f"the correct answer:{correct}")
print("Score :",(correct/totol_questions)*100,"%")
print(f"completed time:{completed_time}")


