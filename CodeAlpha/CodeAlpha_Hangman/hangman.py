import random

print("===== HANGMAN GAME =====")

words = ["python", "computer", "science", "keyboard"]

secret_word = random.choice(words)

guessed_letters = []

lives = 6

while lives > 0:

    display = ""

    for letter in secret_word:

        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)

    if "_" not in display:
        print("\n🎉 You Won!")
        break

    guess = input("Enter a letter: ").lower()

    if guess in guessed_letters:
        print("Already guessed.")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("Correct Guess ✅")
    else:
        lives -= 1
        print("Wrong Guess ❌")
        print("Remaining lives:", lives)

if lives == 0:
    print("\nGame Over")
    print("Correct word was:", secret_word)