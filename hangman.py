import random

def play_hangman():
    words = ["python", "algorithm", "compiler", "variable", "function"]
    secret_word = random.choice(words)
    guessed_letters = []
    incorrect_guesses = 0
    max_attempts = 6

    print("=== Welcome to Hangman! ===")
    print(f"Guess the word one letter at a time. You have {max_attempts} incorrect attempts.\n")

    while incorrect_guesses < max_attempts:
        # Build current display state of the word
        display_word = [letter if letter in guessed_letters else "_" for letter in secret_word]
        print("Word:", " ".join(display_word))
        print("Guessed letters:", ", ".join(guessed_letters) if guessed_letters else "None")
        print(f"Remaining attempts: {max_attempts - incorrect_guesses}")

        # Check win condition
        if "_" not in display_word:
            print(f"\nCongratulations! You guessed the word: '{secret_word}'")
            return

        guess = input("\nEnter a single letter: ").strip().lower()

        # Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input. Please enter a single alphabet letter.\n")
            continue

        if guess in guessed_letters:
            print(f"You already guessed '{guess}'. Try another letter.\n")
            continue

        guessed_letters.append(guess)

        if guess in secret_word:
            print(f"Good job! '{guess}' is in the word.\n")
        else:
            incorrect_guesses += 1
            print(f"Wrong guess! '{guess}' is not in the word.\n")

    print(f"Game Over! You ran out of attempts. The word was: '{secret_word}'")

if __name__ == "__main__":
    play_hangman()