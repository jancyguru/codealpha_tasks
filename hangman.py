#Hangman Game
#simple python hangman game using random words.

import random
words =["apple","orange","banana","graphs"]
word=random.choice(words)
i=0
cc=0
while(i<6):
    a=input("guess a letter")
    if a in word:
        cc=cc+1
        print("Correct")
    else:
        print("Wrong")
    i+=1
print("Game Over")
print("No of correct letters:",cc)
print("The word is",word)
