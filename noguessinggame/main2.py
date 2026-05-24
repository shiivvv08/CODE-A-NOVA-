import random 

computer_number = random.randrange(1,101)


def guess_no():   
    user_number = int(input("Enter you no: "))
    if user_number > computer_number:
        print("computer no: ", computer_number)
        print("Your no is high ! , Try again....")
    elif user_number == computer_number:
        print("computer no: " , computer_number)
        print("You won......!")
    else:
        print("computer no: ", computer_number)
        print("Your no is low ! , Try again....")
        
    guess_no()
    
guess_no()

    
        
    

    

