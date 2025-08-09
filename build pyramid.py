print("As a programm, I want to calculate the pyramid height you can build")
blocks = (int(input("Please enter the number of blocks you have: ")))
print("\nokay, you have",blocks,"blocks")
height = 0
blocks_per_layer = 0
block = 0
while block <= blocks:
    block = block + blocks_per_layer
    if block <= blocks:
        total_height = height
        height += 1
        blocks_per_layer += 1
        extra = blocks - block
    else:break
print("\nThe pyramid height you can build with",blocks,"blocks is",total_height,"layers")
if block > blocks: print("The remaining",extra,"blocks can not build another layer")