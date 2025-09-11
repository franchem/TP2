"""
Par Mika Franche
2025/09/3
Devineur de nombres
"""

import random
min, max = 0, 1000
number = random.randint(min, max)

print(f"J'ai choisi au hasard entre {min} et {max}")
print("Essayez et souffrez...")

guess = min - 1
while number != guess:
    guess = int(input("Essai: "))

    if guess > number:
        print("Trop grand")
    elif guess < number:
        print("Trop petit")
    else:
        print("Bravo")
