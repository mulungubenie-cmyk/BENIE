# résolution d' une equation du seconde degré
import math

print("Résolution d'une équation du second degré : ax² + bx + c = 0")
a = float(input("Entrez le coefficient a : "))
b = float(input("Entrez le coefficient b : "))
c = float(input("Entrez le coefficient c : "))
delta = b**2 - 4*a*c
print(f"\nÉquation : {a}x² + {b}x + {c} = 0")
print(f"Discriminant Δ = {delta}")
if delta < 0:
    print("Aucune solution réelle.")
elif delta == 0:
    x0 = -b / (2*a)
    print(f"Une solution unique : x = {x0:.2f}")
else:
    x1 = (-b - math.sqrt(delta)) / (2*a)
    x2 = (-b + math.sqrt(delta)) / (2*a)
    print(f"Deux solutions distinctes :")
    print(f"x1 = {x1:.2f}")
    print(f"x2 = {x2:.2f}")
