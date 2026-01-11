# Online Python Playground
# Use the online IDE to write, edit & run your Python code
# Create, edit & delete files online

import random

# Dictionary to store ASCII art for each dice face
dice_faces = {
    1: (
        "┌─────────┐",
        "│         │",
        "│    ●    │",
        "│         │",
        "└─────────┘",
    ),
    2: (
        "┌─────────┐",
        "│  ●      │",
        "│         │",
        "│      ●  │",
        "└─────────┘",
    ),
    3: (
        "┌─────────┐",
        "│  ●      │",
        "│    ●    │",
        "│      ●  │",
        "└─────────┘",
    ),
    4: (
        "┌─────────┐",
        "│  ●   ●  │",
        "│         │",
        "│  ●   ●  │",
        "└─────────┘",
    ),
    5: (
        "┌─────────┐",
        "│  ●   ●  │",
        "│    ●    │",
        "│  ●   ●  │",
        "└─────────┘",
    ),
    6: (
        "┌─────────┐",
        "│  ●   ●  │",
        "│  ●   ●  │",
        "│  ●   ●  │",
        "└─────────┘",
    ),
}

print("Welcome to the Dice Roller!")

play_choice = input("Roll the dice? (y/n): ").strip()

while play_choice.lower() == "y":
    # Ask how many dice to roll
    while True:
        try:
            num_dice = int(input("How many dice do you want to roll (1–4)? ").strip())
            if 1 <= num_dice <= 4:
                break
            else:
                print("Please enter a number between 1 and 4.")
        except ValueError:
            print("Invalid input. Please enter a number between 1 and 4.")

    # Roll the dice and store results
    rolls = [random.randint(1, 6) for _ in range(num_dice)]
    total = sum(rolls)

    print(f"\nYou rolled: {', '.join(map(str, rolls))}")
    print(f"Total: {total}\n")

    # Display dice faces side-by-side
    for i in range(5):  # Each dice face has 5 lines
        print("   ".join(dice_faces[r][i] for r in rolls))

    play_choice = input("\nRoll again? (y/n): ").strip()

print("Thanks for playing! Goodbye!")
