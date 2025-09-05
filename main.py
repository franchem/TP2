import random as rd
min, max = 0, 1000
number = rd.randint(min, max)

print(f"J'ai choisi au hasard entre {min} et {max}")
print("Essayez et souffrez...")

choice = min-1
while number != choice:
    choice = int(input("Essai: "))

    if choice > number:
        print("Trop grand")
    elif choice < number:
        print("Trop petit")
    else:
        print("Bravo")
