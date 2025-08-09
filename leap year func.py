def is_year_leap(year):
    if year < 1582 : return False
    elif year % 4 != 0 : return False
    elif year % 100 != 0 : return True
    elif year % 400 != 0 : return False
    else: return True 

yr = int(input("enter a year here: "))
print("is the year leap?", is_year_leap(yr))