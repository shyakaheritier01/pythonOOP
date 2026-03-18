guess1 = 3
guess2 = 5
guess3 = 7
number = int(input("guess the secret number : "))
if number == guess1 or number == guess2 or number == guess3:
    print("congratulations you made it!")
else:
    print("game over.")
    