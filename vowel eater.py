user_word = input("Enter a word here: ")
wrd_without_vowels = ""
user_word = user_word.upper()
print("You entered: ",user_word+"!")
print("I will eat the vowels in",user_word,"\n")
for let in user_word:
    if let == "A": continue
    elif let == "E": continue
    elif let == "I": continue
    elif let == "O": continue
    elif let == "U": continue
    wrd_without_vowels += let
print("your word without vowels is:",wrd_without_vowels)