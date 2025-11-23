nb1 = int (input("entrez le premier nombre:"))
nb2 = int(input("entrez le deuxieme nombre :"))

operateur = input ("choisissez une operation(+,-,*,/):")
if operateur == "+":
    resultat=nb1+nb2
elif operateur =="-":
    resultat=nb1-nb2
elif operateur =="*":
    resultat=nb1*nb2
elif operateur =="/":
    if nb2==0 :
        print("Erreur")
        print("operateur invalide.")
        
    else:
       resultat=nb1/nb2  
    
print(f"{nb1}{operateur}{nb2}={resultat}")  


