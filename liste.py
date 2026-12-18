import statistics
from random import shuffle
# creer une liste qui va stocker les pseudo pour simuler un jeu en ligne
# Oriane, Ananas, Cleymax
online_players = ["Oriane", "Ananas", "Cleymax"]
# afficher les elements d'une liste
print(online_players)
# print(online_players[0])
print(online_players[len(online_players )-1] )

#modifier une valeur dans la liste
online_players[0] = "Lucrece"
# print(online_players[0])

# pour injecter une valeur a un tableau
online_players.insert(2, "base")
print(online_players)

# pour modifier plusieurs valeurs dans un tableau grace a leur indice
online_players[2 : 4] = ["salut" , "bye"]
print(online_players)

# en ajouter d'autres
#  on imagine qu'un joueur gameur2 se connecte il doit etre a la fin du tableau
online_players.append("gameur2")
# ajouter plusieurs a la fois
online_players.extend(["premiere", "meilleure"])

# Imagine que le joueur ananas se deconnecte donc on le supprime
# premiere hypothese
 # del online_players[1] # ou
 # online_players.pop(1)
# deuxieme hypothese avec "salut"
online_players.remove("salut")
# pour tous supprimer les elements de la liste
# del online_players[:] # ou
online_players.clear()
print(online_players)

# exemple :jouer a la maitresse
notes = [5, 6, 4, 5, 9]
# pour melanger les notes dans le tableau
shuffle(notes)
print(notes)
# modules: statistique
result = statistics.mean(notes)
print("la moyenne de l'eleve est {}".format(result))

# autres maniere de creer une liste
login = input("entrer une chaine de forme (email-pseudo-motdepasse)").split("-")
print(login)
print( "salut {}, ton email {}, ton mot de passe {}" .format(login[1], login[0], login[2]))

# exercies: generateur de phrases
# demander une chaine de la forme "mot1/mot2/... et la transformer en liste
phrase = input("entrer votre phrase (mot1/mot2/...)").split("/")
print (phrase)
# la melanger
shuffle(phrase)
print(phrase)
if len(phrase) < 5:
    print("nous avons le premier mot {} et le deuxieme mot {}" .format(phrase[0], phrase[1]))
elif len(phrase) >=5:
    print("nous avons le dernier mot {}, le suivant {} et l avant suivant{}" .format(phrase[len(phrase)-1],
        phrase[len(phrase)-2], phrase[len(phrase)-3]))
