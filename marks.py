# 10. Create a module named marks.py containing functions to calculate
# total marks, average marks, and percentage. Import and use these
# functions in another file.


def total(a,b):
    return a + b

def percentage(a,b):
    return (( a / b ) * 100)

def avg(*args):
    
    count = 0 
    sums = 0
    for i in args:
        count = count + 1
        sums = sums + i
        
    return sums / count    
    