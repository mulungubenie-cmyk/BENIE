import random

print("🎲 Jeu de devinette 🎲")
nombre_secret = random.randint(1, 100)
essais = 0

while True:
    essai = int(input("Devine le nombre (1 à 100) : "))
    essais += 1

    if essai < nombre_secret:
        print("Trop petit !")
    elif essai > nombre_secret:
        print("Trop grand !")
    else:
        print(f"Bravo  🎉 ! Tu as trouvé en {essais} essais.")
        break