secrete_number = 15
guess = 0
while guess != secrete_number:
    guess = int(input("guess the secrete:"))
    if guess == secrete_number:
        print("congratulations you made it !  ")
    elif guess > secrete_number:
        print("too high! try again.")
    else:
        print("too low! try again.")

