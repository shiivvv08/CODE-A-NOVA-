import string
import random

print("welcome to random password generator:")

def my_password():
    length = int(input("enter the length of your password:"))
    s1 = string.ascii_lowercase
    s2 = string.ascii_uppercase
    s3 = string.digits
    s4 = string.punctuation

    combine = s1+s2+s3+s4
    x = random.sample(combine , length)
    password = "".join(x)
    print(password)

    print("password generated !!")
    my_password()
    
my_password()



    


    
    

    
    