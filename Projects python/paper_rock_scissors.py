import random

# user_wins=0
# computer_wins=0
# options =["rock","paper","scissors"]
# while True:
#     user_input = input("Type rock ,paper,scissors or q to quite").lower()
#     if user_input == 'q':
#         quit()
#     if user_input not in options:
#         continue
    
#     random_number = random.randint(0,2)
#     computer_input = options[random_number]
#     print(f"computer pick {computer_input}")
#     if user_input =='rock' and computer_input=='scissors':
#         user_wins+=1
#         print("you win !")
#     elif user_input =='paper' and computer_input=='rock':
#         user_wins+=1
#         print("you win !")
#     elif user_input =='scissors' and computer_input=='paper':
#         user_wins+=1
#         print("you win !")
#     else:
#         print("you lose !")
#         computer_wins+=1
# print("GOODBYE -^-")


def play():
    user = input("What's a choice? 'r' for rock,'s' for scissors, 'p' for paper\n")
    computer = random.choice(['r','p','s'])
    if user == computer:
        return'It\'s a tie'
    if is_win(user,computer):
        return'You win!'
    else:
        return'You lose!'
    
def is_win(player,opponent):
    if (player=='r' and opponent=='s')or(player=='p'and opponent=='r')or(player=='s'and opponent=='p'):
        return True
print(play())    