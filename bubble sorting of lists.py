my_list = [] #list to sort
swapped = True
end = "n"
while end == "n":
    val = float(input("Enter an element into the list you want to sort: "))
    my_list.append(val)
    end = input("Are you done? y/n: ")
print("You have entered: ",my_list)
while swapped:
    swapped = False #no swaps so far
    for i in range(len(my_list) -1):
        if my_list[i] > my_list[i+1]:
            swapped = True #a swap occured
            my_list[i],my_list[i+1] = my_list[i+1],my_list[i]
            

print("After sorting: ",my_list)