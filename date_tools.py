import datetime

def today_date():
    print("todays date", datetime.date.today())
    
def calculate_Age(birth_year):
    current_year = datetime.datetime.now().year
    age = birth_year - current_year
    print("your age", age)
    
    
        
    