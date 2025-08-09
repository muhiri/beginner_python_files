#store the largest number
largest_no = -9999999
counter = 0
#input the first value
number = int(input("Enter a number or type -1 to stop the request: "))
#when the number is not -1, continue
while number != -1:
    if number == -1:
        continue
    counter += 1
    if number > largest_no:
    #update largest number
        largest_no = number
    #input the next number
    number = int(input("Enter a number or type -1 to stop the request: "))
if counter != 0:
    print("The largest number is: ", largest_no)
else: print("You have not entered any number")