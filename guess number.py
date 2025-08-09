secret_no = 777
print(
"""
+=============================+
| Welcome to my game, muggle! |
| Guess my secret number      |
+=============================+
""")

while secret_no:
    number = int(input("enter a number here: "))
    if number != secret_no: print(
     """
    @****************************************@
    * HA!HA!HA! you are now stuck in my loop *
    @****************************************@
    """)
    elif number == secret_no: break 
print(
    """
*/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\*
| well done! you are now free  |
*\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/*
""")