beatles = []
print("step 1: ",beatles) #creating a variable
beatles.append("John Lennon")
beatles.append("Paul McCartney")
beatles.append("George Harrison")
print("step 2: ",beatles) #inserted three names
print("Please add Stu Sutcliffe, and Pete Best to the list.")
for i in range(2):
    beatles.append(input("Press enter after entering one of them: "))
print("step 3: ",beatles) #asked the user to enter two names
del beatles[-1]
del beatles[-1]
print("step 4: ",beatles) #removed the added names
beatles.insert(0,"Ringo Starr")
print("step 5: ",beatles) #the final result with one name added