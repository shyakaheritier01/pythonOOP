secrete_number = 7
guess1 = int(input("guess1: "))
guess2 = int(input("guess2: "))
guess3 = int(input("guess3: "))
if guess1 == secrete_number or guess2 == secrete_number or guess3 == secrete_number:
    print("congratulations you made it!")
else:
    print("game over.")
    