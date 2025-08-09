numbers = [10,5,7,2,1]
print("The original list contents:",numbers)
numbers[0] = 111
print("The new list is",numbers)
numbers[1] = numbers[4]
print("\nAnother list is",numbers)
del numbers[1]
print("the length is",len(numbers), "and values are:",numbers)