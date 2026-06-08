import random
while True:
    game = random.randint(1, 10)
    i = 0
    while i < 5:
        a = int(input("Enter the Guessing number (1-10): "))
        if game > a:
            print(f"{a} is too low")
        elif game < a:
            print(f"{a} is too high")
        else:
            print("You guessed the number!")
            break
        i += 1

    ready = input("Still wanna play? (Yes/No): ")

    if ready != "Yes":
        break