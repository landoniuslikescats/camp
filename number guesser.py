import random
randnum = random.randint(1, 100)


Guessed = False
while not Guessed:
    guessnum=int(input("\nEnter a number:"))
    if guessnum > randnum:
        print("Your guess is too high")
    if guessnum < randnum:
        print("Your guess is too low")
    if guessnum == randnum:
        Guessed = True
        print("You guessed the number")




