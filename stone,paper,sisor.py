import random

youDict = {
    "stone": 0,
    "paper": 1,
    "scissors": 2
}

reverseDict = {
    0: "stone",
    1: "paper",
    2: "scissors"
}

computer = random.randint(0, 2)

you = input("Enter your choice (stone, paper, scissors): ").lower()

if you not in youDict:
    print("Invalid choice... Please select stone, paper, or scissors.")

else:
    you = youDict[you]

    print(f"\nYou chose: {reverseDict[you]}")
    print(f"Computer chose: {reverseDict[computer]}")

    if you == computer:
        print("It's a tie!")

    elif you == 0 and computer == 2:
        print("You win! Stone crushes scissors.")

    elif you == 0 and computer == 1:
        print("Computer wins! Paper covers stone.")

    elif you == 1 and computer == 0:
        print("You win! Paper covers stone.")

    elif you == 1 and computer == 2:
        print("Computer wins! Scissors cut paper.")

    elif you == 2 and computer == 0:
        print("Computer wins! Stone crushes scissors.")

    elif you == 2 and computer == 1:
        print("You win! Scissors cut paper.")