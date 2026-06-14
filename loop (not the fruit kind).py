guessed = False

while not guessed:
    password = input("What is your password?")
    if password == "cats_are_awesome":
        guessed = True
        print("access granted")
    else:
        print("access denied")