wallet = 5000
computer_price = 9000
#  le prix de l'ordinateur est inferieur a 1000
if computer_price <=wallet and computer_price < wallet:
    print("le prix de l'ordinateur est inferieur a 1000")
else:
    print("l'achat est impossible, vous n'avez que {}" + format(wallet))
print(wallet)
#  les conditions ternaires
test =("l'achat est possible", "l'achat est impossible") [computer_price <= 1000]
print(test)
# exemple : systeme de verification de mot de passe
password = input("entrer le mot de passe")
password_lenght = len(password)
# verifier si le mot de passe est inferieur a 8 caractere

if password_lenght == 8:
    print("mot de passe parfait!")
elif 8 < password_lenght <= 12:
    print("mot de passe valide!")
else:
    print("mot de passe court ")
print(password_lenght)

# exercice place de cinema
# recolter l'age du client
age = int(input("Quel est votre age?"))

if age < 18:
    prix_total = 7
else:
    prix_total = 12
manger = input("souhaitez vous du pop corn?")
if manger == "oui":
    prix_total = prix_total + 5
    print("le prix est :" + str(prix_total))
else:
    print("bonne seance a vous!")
print(prix_total)