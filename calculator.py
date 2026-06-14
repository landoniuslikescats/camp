
print("Welcome to the calculator!")
asmd = input("Addition, subtraction, multiplication, division, or modulo? \nIf you don't know what modulo is, enter \"?modulo\".")
number1 = int(input("Enter the first number (No decimals for now):"))
number2 = int(input("\nEnter the second number:"))
if asmd == "Addition":
    print("\n\nYour answer is: " + str(number1 + number2))
if asmd == "Subtraction":
    print("\n\nYour answer is: " + str(number1 - number2))
if asmd == "Multiplication":
    print("\n\nYour answer is: " + str(number1 * number2))
if asmd == "Division":
    print("\n\nYour answer is: " + str(number1 / number2))
if asmd == "Modulo":
    print("\n\nYour answer is: " + str(number1 % number2))
if asmd == "?modulo":
    print("Modulo is the remainder of 2 numbers after they're divided.")



