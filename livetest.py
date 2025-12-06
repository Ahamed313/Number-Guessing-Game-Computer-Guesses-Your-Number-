print("Think of a number between 1 and 100.")

low = 1
high = 100
count = 0
found = False

while not found:
    guess = (low + high) // 2
    count += 1
    print("Computer guesses:", guess)

    feedback = input("Enter your feedback (H = high, L = low, C = correct):")

    if feedback == "H":
        high = guess -1
    
    elif feedback == "L":
        low = guess + 1

    elif feedback == "C":
        found = True

        print("Computer guess your number in", count, "tries")

    else:
        print("Please enter H, L or C only.")