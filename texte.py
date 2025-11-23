texte = input("entrez un mot ou une phrase:")
print("longueur:",len(texte))
print("Majuscules:",texte.upper())
print("miniscules",texte.lower())
print("inverse:",texte[::-1])
if texte.lower()==texte[::-1].lower():
    print("c est un palindrome.")
else:
    print("ce n est pas un palindrome.")