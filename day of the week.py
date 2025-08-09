def is_year_leap(year):
    if year < 1582 : return None
    elif year % 4 != 0 : return False
    elif year % 100 != 0 : return True
    elif year % 400 != 0 : return False
    else: return True 
def days_in_month(year, month):
    if month in [1,3,5,7,8,10,12]:
        return 31
    elif month in [1,4,6,9,11]:
            return 30
    elif is_year_leap(year) == True:
        if month == 2:
                    return 29
    elif is_year_leap(year) == False:
        if month == 2:
                    return 28

def day_of_year(yr, mnth, dy):
    days = 0
    for mnth in range(1,mnth):
            days += days_in_month(yr,mnth)
    return days + dy
yr = int(input("Year? "))
mnth = int(input("Month? "))
dy = int(input("Day? "))

print("Day of the year: ", day_of_year(yr, mnth, dy))
