taux = {
    "USD": 2850,   # Exemple : 1 USD = 2850 CDF
    "EUR": 3100,   # 1 EUR = 3100 CDF
    "FCFA": 4.5    # 1 FCFA = 4.5 CDF
}

print("=== Convertisseur de devises ===")
print("Devises disponibles : USD, EUR, FCFA")

devise = input("Choisis une devise : ").upper()
montant = float(input("Entre le montant à convertir en CDF : "))

if devise in taux:
    resultat = montant * taux[devise]
    print(f"{montant} {devise} = {resultat:.2f} CDF")
else:
    print("Devise inconnue.")