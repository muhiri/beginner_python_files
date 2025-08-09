step = 0
c0 = int(input("Enter a non-negative and non-zero integer here:"))
while c0 != 1:
    if c0 % 2 != 1 : c0 = c0/2
    else: c0 = 3 * c0 + 1
    print(int(c0))
    step += 1
else: print("\nsteps =",step)