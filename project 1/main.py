import random

# Mapping user input to values
youDict = {
    "s": -1,   # stone
    "p": 0,    # paper
    "si": 1    # scissors
}

# Reverse mapping for printing
reverseDict = {
    -1: "Stone",
    0: "Paper",
    1: "Scissors"
}

# Take user input
youstr = input("Enter your choice (s = stone, p = paper, si = scissors): ").lower()

# Validate input
if youstr not in youDict:
    print("Invalid input. Try again.")
    exit()

# Convert user choice
you = youDict[youstr]

# Generate computer choice
computer = random.choice([-1, 0, 1])

# Show choices
print(f"You chose {reverseDict[you]}")
print(f"Computer chose {reverseDict[computer]}")

# Game logic
if computer == you:
    print("It's a draw")
elif (you == 1 and computer == 0) or \
     (you == 0 and computer == -1) or \
     (you == -1 and computer == 1):
    print("You win!")
else:
    print("You lose!")