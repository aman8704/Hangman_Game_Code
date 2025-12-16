# hangman
import random

wordlist = ["apple", "banana", "mango", "orange", "pineapple"]
word = random.choice(wordlist)
print(word)

leng = len(word)
gameOver = False

s = ["_"] * leng
attemp = 0
max_attempt = 3

while not gameOver:
    print("".join(s))

    user_char = input("enter your character: ").lower()
    found = False

    for i in range(0, leng):
        if user_char == word[i]:
            s[i] = word[i]
            found = True

    if not found:
        attemp += 1
        print("wrong character")
        print("Attempts left:", max_attempt - attemp)

    if attemp >= max_attempt:
        gameOver = True
        print("Game Over!")
        print("Word was:", word)

    if "_" not in s:
        gameOver = True
        print("You won!")
