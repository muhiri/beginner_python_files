def is_year_leap(year):
    #
    # Your code from the previous LAB.
    #
    if year < 1582 : return False
    elif year % 4 != 0 : return False
    elif year % 100 != 0 : return True
    elif year % 400 != 0 : return False
    else: return True 
    
def days_in_month(year, month):
    #
    # Write your new code here.
    #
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
                
            
mnth = int(input("Please enter the month number: "))
yr = int(input("Now enter the year of that month: "))

print("\nMonth number ",mnth,"has ",days_in_month(yr,mnth), "days")
