#wordle

import nltk
from nltk.corpus import words # check if guess is existing
from colorama import Fore, Style, init # colored words
from wonderwords import RandomWord # select a random word
from time import sleep
from collections import Counter

# setup
nltk.download('words')
dictionary = set(words.words())
init(autoreset=True)
r = RandomWord()

word = r.word(word_min_length=5, word_max_length=5)
print(word)

while True:
    # user input
    guess = "".join(input("Enter a word: ").split()).lower()
    # while not (guess in dictionary and len(guess) == 5):
    #     guess = input().strip("Invalid. Try again. ")

    word_counter = Counter(word)
    result = ['red'] * 5
    used = Counter()

    for i in range(5):
        if guess[i] == word[i]:
            result[i] = 'green'
            used[guess[i]] += 1

    for i in range(5):
        if result[i] != 'green':
            if guess[i] in word and used[guess[i]] < word_counter[guess[i]]:
                result[i] = 'yellow'
                used[guess[i]] += 1

    for i in range(5):
        if result[i] == 'red':
            print(Fore.RED + guess[i].upper(), end=' ')
        elif result[i] == 'yellow':
            print(Fore.YELLOW + guess[i].upper(), end=' ')
        elif result[i] == 'green':
            print(Fore.GREEN + Style.BRIGHT + guess[i].upper(), end=' ')
        sleep(0.3)

    print("\n")

    if guess == word:
        break

#print: "YOU WIN!"
print(Fore.MAGENTA + "Y", end='')
print(Fore.CYAN + "O", end='')
print(Fore.YELLOW + "U ", end='')
print(Fore.RED + "W", end='')
print(Fore.GREEN + "I", end='')
print(Fore.YELLOW + "N", end='')