import random 
letters=["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"
         "A","B","C","D","E","F","G","H","I","J","K","L","M","N","O","P","Q","R","S","T","U","V","W","X","Y","Z"]
numbers=['1','2','3','4','5','6','7','8','9','0']
symbols=['!','@','#','$','%','&','(',')','{','}','[',']']

letters_number=int(input("How many letters do you want:"))
number_number=int(input("How many numbers do you want:"))
symbols_number=int(input("How many symbols do you want:"))

level=input("Which level you want:(Easy/Hard):")
password_list=[]

for i in range (1,letters_number+1):
    char =random.choice(letters)
    password_list.append(char)
for i in range (1,number_number+1):
    char =random.choice(numbers)
    password_list.append(char)
for i in range (1,symbols_number+1):
    char=random.choice(symbols)
    password_list.append(char)
    
if(level=='Easy'):
   easy_password=""
   for char in password_list:
     easy_password+=char
   print("Here your easy password is generated:",easy_password)
else:
    random.shuffle(password_list)
    password=""
    for char in password_list:
       password += char
    print("Here is your hard password is generated:",password)