hat_list = [1,2,3,4,5]
hat_list[2] = int(input("enter number here: "))
print("the new list is: ",hat_list)
del hat_list[-1]
print("The new legth is: ",len(hat_list))
print(hat_list)
hat_list.insert(1,int(input("Enter a number to enter slot 1: ")))
print("after inserting: ",hat_list)