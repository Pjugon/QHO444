import random

# Lists of words
adjectives = ["magnificent", "brilliant", "legendary", "sparkly"]
nouns = ["coder", "human", "unicorn", "sandwich"]

# Picking a random item from each list
word1 = random.choice(adjectives)
word2 = random.choice(nouns)

name = input("What is your name? ")
print(f"Hello {name}, you are a {word1} {word2}!")
