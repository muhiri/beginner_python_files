def is_prime(num):
    if num > 1:
        check = []
        for n in range(2,num):
            an = num % n 
            check.append(an)
        if 0 in check:
                return False
        elif 0 not in check:
                return True

entered = int(input("Enter suspected number: "))
print(is_prime(entered))