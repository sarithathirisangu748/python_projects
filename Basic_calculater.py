print("Hey!there")

number_1=int(input("Enter a number:"))
number_2=int(input("Enter another number:"))

def calculator_choice(choice):
        match choice:
            case 1:
                print("Addition of the givenn numbers:",number_1+number_2)
            case 2:
                print("Subraction of the given number:",number_1-number_2)
            case 3:
                print("Multiplication of the given number:",number_1*number_2)
            case 4:
                if(number_2==0):
                   print("Ivalid number for this choice!!")
                else:
                   print("Divition:",number_1/number_2)
            case _:
                print("Invalid choice!!")
                
option='y'

while option!='n':
   print("\n1.Addition\n2.Subraction \n3.Multiplication \n4.Divition")
   choice=int(input("Enter your choice:"))
   calculator_choice(choice)
   option=(input("Do you want to continue(y/n)?:"))