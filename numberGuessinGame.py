secret_number = 7
guess = int(input("guess the secret number : "))
if guess == secret_number:
    print("congratulations! you guessed the secrete number.")
else:
    print("Wrong guess. try again.")
    