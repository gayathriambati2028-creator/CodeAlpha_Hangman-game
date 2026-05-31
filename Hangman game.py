import random

# Welcome message
print("🎮 Welcome to Hangman Game 🎮")
print("Guess the hidden word letter by letter.")
print("You have only 6 incorrect guesses!\n")

# 5 predefined words
words = ["python", "coding", "laptop", "school", "garden"]

# Randomly choose a word
word = random.choice(words)

guessed = ""
chances = 6

# Game loop
while chances > 0:

    display = ""

    # Display guessed letters
    for letter in word:
        if letter in guessed:
            display += letter
        else:
            display += "_"

    print("Word:", display)

    # Win condition
    if display == word:
        print("\n🎉 Congratulations! You Win!")
        break

    # User input
    guess = input("Enter a letter: ").lower()

    # Check guess
    if guess in word:
        guessed += guess
        print("✅ Correct Guess\n")
    else:
        chances -= 1
        print("❌ Wrong Guess")
        print("Remaining Chances:", chances, "\n")

# Lose condition
if chances == 0:
    print("\n💀 Game Over!")
    print("The word was:", word)
    