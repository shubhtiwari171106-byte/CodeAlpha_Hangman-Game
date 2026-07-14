import random

# Predefined list of words
words = ["apple", "banana", "orange", "grapes", "mango"]

# Randomly choose a word
word = random.choice(words)
guessed_letters = []
attempts = 6  # Number of wrong guesses allowed

# Create a display version of the word with underscores
display_word = ["_"] * len(word)

print("Welcome to Hangman!")
print("Guess the word, one letter at a time.")
print("You have", attempts, "wrong attempts allowed.")
print("Word:", " ".join(display_word))

# Game loop
while attempts > 0 and "_" in display_word:
    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single alphabet letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("Good guess!")
        for i in range(len(word)):
            if word[i] == guess:
                display_word[i] = guess
    else:
        attempts -= 1
        print("Wrong guess! Attempts left:", attempts)

    print("Word:", " ".join(display_word))

# End of game
if "_" not in display_word:
    print("Congratulations! You guessed the word:", word)
else:
    print("Game over! The word was:", word)
