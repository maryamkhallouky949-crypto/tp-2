print("A-Celsius vers fahrenheit et Kelvin")
print("B-Fahrenheit vers Celsius et Kelvin")
Choix=input("votre choix:")
if  Choix== "A" :
    c = float(input("temperature en Celsius:"))
    f = c*9/5+32
    k= c+273.15
    print(f"{c}°c={f}°f={k}k")
elif Choix== "B" :
    f =float(input("temperature en fahrenheit:"))
    c = (f-32)*5/9
    k = c+273.15
    print(f"{f}°f={c}°c={k}k")
else :
    print("choix invalide.")




