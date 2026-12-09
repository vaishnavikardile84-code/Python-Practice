import random


def password(charset , length):
    result = ""
        
    for i in range(length):
        char = random.choice(charset)
        result = result + char 
    print(result)
        
password("ABCDEFGH", 4)        
    
    

    