#resolution de l'équatin du 3ième degré , Équation : ax³ + bx² + cx + d = 0
import math
def equation_3eme_degre(a, b, c, d):
    p = c / a - b ** 2 / (3 * a ** 2) 
    q = (2 * b ** 3) / (27 * a ** 3) - (b * c) / (3 * a ** 2) + d / a

    delta = (q / 2) ** 2 + (p / 3) ** 3

    print(f"Équation : {a}x³ + {b}x² + {c}x + {d} = 0")
    print(f"Discriminant Δ = {delta}")

    if delta > 0:

        u = (-q / 2 + math.sqrt(delta)) ** (1 / 3)
        v = (-q / 2 - math.sqrt(delta)) ** (1 / 3)

        x1 = u + v - b / (3 * a)
        x2 = -(u + v) / 2 - b / (3 * a) + (u - v) * math.sqrt(3) / 2j
        x3 = -(u + v) / 2 - b / (3 * a) - (u - v) * math.sqrt(3) / 2j

        print("Une solution réelle et deux complexes :")
        print(f"x1 = {x1:.2f}")
        print(f"x2 = {x2:.2f}")
        print(f"x3 = {x3:.2f}")

    elif delta == 0:

        u = (-q / 2) ** (1 / 3)
        v = u

        x1 = 2 * u - b / (3 * a)
        x2 = -u - b / (3 * a)
        x3 = x2

        print("Trois solutions réelles (doubles) :")
        print(f"x1 = {x1:.2f}")
        print(f"x2 = x3 = {x2:.2f}")

    else:

        r = math.sqrt(-(p / 3) ** 3)
        theta = math.acos(-q / (2 * r))

        x1 = 2 * math.pow(r, 1 / 3) * math.cos(theta / 3) - b / (3 * a)
        x2 = 2 * math.pow(r, 1 / 3) * math.cos((theta + 2 * math.pi) / 3) - b / (3 * a)
        x3 = 2 * math.pow(r, 1 / 3) * math.cos((theta + 4 * math.pi) / 3) - b / (3 * a)

        print("Trois solutions réelles differentes :")
        print(f"x1 = {x1:.2f}")
        print(f"x2 = {x2:.2f}")
        print(f"x3 = {x3:.2f}")



print("Résolution d'équation du 3ème degré de la forme : ax³ + bx² + cx + d = 0")
a = float(input("Entrez a : "))
b = float(input("Entrez b : "))
c = float(input("Entrez c : "))
d = float(input("Entrez d : "))