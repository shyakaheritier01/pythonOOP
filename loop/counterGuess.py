secrete_number = 7
guess = 0
tries = 0

while guess != secrete_number:
    guess = int(input("guess the secrete number: "))
    tries = tries + 1
    if guess == secrete_number:
        print("congratulations! you guessedn the number !")
        print("you guessedn the number in ", tries , "tries!")
    elif guess > secrete_number:
        print("Too high ! try again.")
    else:
        print("too low! try again.")

    