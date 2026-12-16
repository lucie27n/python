def main():
    #creation d'une variable 'username' avec pour nom Oriane
    username = "Oriane"
    #creation d'une variable 'age' avec pour age 21
    age = 21
    #affiche la valeurage avec username
    print(username, age)
    # change la valeur age
    age = 26
    #affiche la nouvelle valeur age
    print(age)
    #ajoute une annee de plus a l age
    age = age + 1
    print(age)
    print(" salut " + username + ",vous avez " + str(age) + " ans ")

    #variable booleen
    ishappy = 'true'

    print(" nous allons faire le calcul de moyenne")
    #recolter la premiere note
    note1 = int(input("entrer la premiere note"))
    #recolter la deuxieme note
    note2 = int(input("entrer la deuxieme note"))
    # recolter la troisieme note
    note3 = int(input("entrer la troisieme note"))
    #calcul de la moyenne
    moyenne = (note1 + note2 + note3)/3
    print("la moyenne est" + str(moyenne))

    #Exercice
    #recoltons une valeur
    # variable porte monnaie
    wallet = int(input("entrer le montant que vous avez"))
    # achat un Produit
    produit = 50
    # afficher la prochaine valeur du porte monnaie apres achat
    wallet = wallet - produit
    print("il te reste en poche " + str(wallet))
if __name__ == '__main__':
    main()