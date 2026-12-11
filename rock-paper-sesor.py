import random
computer_choice=random.randint(0,2)
print("computer's choice:",computer_choice)
user_choice=int(input("Enter a number(0,1,2):"))
if(user_choice<0):
    print("Invalid choice")
if(computer_choice==user_choice):
    print("Draw!!!😭")
elif(computer_choice==0 and user_choice==2):
    print("You lose!!!😥")
elif(user_choice==0 and computer_choice==2):
    print("You won🐱")
elif(computer_choice>user_choice):
    print("Computer wins!!!🤖")
elif(user_choice>computer_choice):
    print("You wins!!!😁")
