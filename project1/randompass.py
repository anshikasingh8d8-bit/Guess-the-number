print("       WELCOME TO THE GAME")
import random
target=random.randint(1,100)
while True:
    choice=input("Guess the target number or Quit(Q) ")
    if(choice=="Q"):
        break
    choice=int(choice)
    if(choice==target):
        print("Success! correct guess :)")
        break
    elif(choice<target):
        print("Your number was too small. Take a bigger guess..")
    else:
        print("Your number was too big. Take a smaller guess..")

print("------GAME OVER------")