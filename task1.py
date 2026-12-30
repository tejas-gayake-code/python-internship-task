import random

words = ["python", "apple", "mango", "school", "hello"]
word = random.choice(words)
guessed = ""
chances = 6

while chances > 0:
    for letter in word:
        print(letter if letter in guessed else "_", end=" ")
    print()

    if all(letter in guessed for letter in word):
        print("You Won!")
        break

    guess = input("Guess a letter: ")

    if guess in word:
        guessed += guess
    else:
        chances -= 1
        print("Wrong! Chances left:", chances)

if chances == 0:
    print("Game Over!")
    print("Word was:", word)