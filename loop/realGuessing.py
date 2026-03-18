select_number = 7
guess = 0 
while guess != select_number:
    guess = int(input("guess the secret"))
    if guess == select_number:
        print("congratulations you made it!")
    elif guess >select_number:
        print("too high! Try again.")
    else:
        print("too low! try again")
        