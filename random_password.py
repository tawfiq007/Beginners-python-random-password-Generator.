#first importing the essential module 
import random
import string
import secrets 
import pyperclip

# raw matirial of password
value_1 = " "+ string.ascii_letters
value_2 = " "+ string.digits + string.ascii_letters
value_4 = " "+ string.punctuation + string.ascii_letters
value_3 = " "+ string.punctuation + string.digits + string.ascii_letters
value_1 = list(value_1) 
value_2 = list(value_2) 
value_3 = list(value_3) 
value_4 = list(value_4) 


while True:
    user1 = input("Tell me your password length (1,2,3,4,5,6,etc)): ")
    
    # check if the input is a digit first to avoid errors
    if not user1.isdigit():
        print("Please enter a number.")
        continue
    
    user1 = int(user1)
    if True:
        break
    



while True:
    user2 = input("Do you want to add numbers(yes/no): ").lower()
    if user2 in ("yes","no"):
        break
    else:
        print( " try again for strong password")



while True:
    user3 = input("Do you want to add symbols(yes/no): ").lower()
    if user3 in ("yes","no"):
        break
    else:
        print( " try again")

# user directions for value
def directions():
    if user2 == "yes" and user3 =="yes":
     word = "".join(secrets.choice(value_3) for _ in range(user1))
     print(word)
    elif user2 == "yes" and user3 == "no":
     word = "".join(secrets.choice(value_2) for _ in range(user1))
     print(word)
    elif user2 == "no" and user3 == "yes":
     word = "".join(secrets.choice(value_4) for _ in range(user1))
     print(word)
    elif user2 == "no" and user3 == "no":
     word = "".join(secrets.choice(value_1) for _ in range(user1))
     print(word)


while True:
   directions()

   choice = input("\nDo you want to calculate again? (yes/no): ").strip().lower()

   if choice in ("yes","y"):
      print("\n--- New genaration ---\n")
      continue
   elif choice in ("no","n"):
      print("Thanks for using")
      break
   else:
      print("invalid try again please")
      
      
