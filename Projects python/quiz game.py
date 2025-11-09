print("welcome to my quiz -^-")
playing = input("Do you want to play?")
if playing.lower()!="yes":
    quit()
print("let's play :")
question = 0
score =0
question+=1
answer1 = input("What planet is closest to the sun?")
if answer1.lower() == "mercury":
    score+=1
    print("correct!")
else:
    print("incorrect!")
question+=1
answer1 = input("Who wrote the book Chitty-Chitty-Bang-Bang: The Magical Car?")
if answer1.lower() == "lan fleming":
    score+=1
    print("correct!")
else:
    print("incorrect!")
question+=1
answer1 = input("In which part of your body would you find the cruciate ligament?")
if answer1.lower() == "knee":
    score+=1
    print("correct!")
else:
    print("incorrect!")
question+=1
answer1 = input("What is the most populated city in Australia?")
if answer1.lower() == "sydney":
    score+=1
    print("correct!")
else:
    print("incorrect!")
print(f"You got {score} answers correct!")
print(f"You got {(score/ question)*100}% answers correct!")





