def menu():
    print("\nBienvenue dans le convertisseur universel !")
    print("\nChoisissez une catégorie de conversion.")
    print("1. Température")
    print("2. Masse")
    print("3. Longueur")
    print("4. Vitesse")
    print("5. Temps")
    print("6. Volume")
    print("7. Surface")
    print("8. Stockage")    
    print("0. Quitter")
    choix = input ("\nEntrez le numéro de votre choix : " )
    return choix

def formatvaleur (val):
    if val == 0:
        return "0"
    elif abs(val) < 0.001 or abs(val) > 1_000_000:
        return f"{val:.3e}"
    else:
        return f"{val:.4f}"
    
def ressayer (conversions):
    while True:
        try:
            valeur = float(input("Entrez la valeur : "))
            unité = str(input("Entrez l'unité :")).strip().lower()
            if unité not in conversions:
                print("Unité incorrecte. Réessayez.")
                continue
            return valeur, unité
        except ValueError:
            print("Valeur numérique invalide. Réessayez.")
    
def ConvTemp ():
    print ("\nConversion de Température :")
    print ("1. Fahrenheit en Celsius.")
    print ("2. Celsius en Fahrenheit.")
    choix = input ("\nIndiquez le numéro de votre choix : ")
    if choix == "1":
        fahr = float(input ("\nEntrez la Température en Fahrenheit : "))
        Celsius = ( fahr - 32 ) * 5 /9
        print (f"{formatvaleur(Celsius)} °C")
    elif choix == "2":
        celsius = float(input ("\nEntrez la Température en Celsius : "))
        fahr = celsius * 9 / 5 + 32
        print (f"\n{formatvaleur(fahr)} °Fahrenheit")

def ConvMasse():
    print("\nConversion de Masse :")
    conversion = {"mg": 1 / 1000,
                  "g": 1,
                  "kg": 1000,
                  "t": 1_000_000,
                  "lb": 453.59237,
                  "oz": 28.349523125}
    print("Unités disponibles :", ", ".join(conversion.keys()))
    valeur, unité = ressayer(conversion)
    valeurg = valeur * conversion[unité]
    resultat = {u: valeurg / facteur for u, facteur in conversion.items()}
    print(f"{valeur} {unité} équivaut à :")
    for u, val in resultat.items():
        if u != unité:
            print(f"\n{formatvaleur(val)} {u}")

def ConvLongueur ():
    print ("\nConversion de Longueur :")
    udisponibles = ["mm", "cm", "m", "km", "in", "ft", "yd", "mi"]
    print ("Unités disponibles :", ", ".join (udisponibles))
    metre = {"mm" : 1 / 1000,
             "cm" : 1 / 100,
             "m" : 1,
             "km" : 1 * 1000,
             "in" : 1 * 0.0254,
             "ft" : 1 * 0.3048,
             "yd" : 1 * 0.9144,
             "mi" : 1 * 1609.344}
    valeur, unité = ressayer(metre)
    valeurm = valeur * metre [unité]
    resultat = {u: valeurm / f for u, f in metre.items()}
    print(f"{valeur} {unité} équivaut à :")
    for u, val in resultat.items():
            if u != unité:
                print(f"\n{formatvaleur(val)} {u}")

def ConvVolume () :
    print ("\nConversion de Volume :")
    udisponibles = ["ml", "cl","L", "m3", "in3", "ft3", "gal", "pt", "cup", "bbl"]
    print ("Unités disponibles :", ", ".join(udisponibles))
    litre = {"ml": 1 / 1000,
              "cl": 1 / 100,
              "l" : 1,
              "m3": 1 * 1000,
              "in3": (2.54/100)**3,
              "ft3": (12*2.54/100)**3,
              "gal": 231 * (2.54/100)**3,
              "pt": (1/8) * 231 * (2.54/100)**3,
              "cup": (1/16) * 231 * (2.54/100)**3,
              "bbl": 42 * 231 * (2.54/100)**3}
    valeur, unité = ressayer(litre)
    valeurl = valeur * litre [unité]
    resultat = {u: valeurl / f for u, f in litre.items()}
    print(f"{valeur} {unité} équivaut à :")
    for u, val in resultat.items():
        if u != unité:
            print(f"\n{formatvaleur(val)} {u}")

def ConvTemps():
    print("\nConversion de Temps :")
    udisponibles = ["s", "min", "h", "j", "sem", "mois", "an"]
    print("Unités disponibles :", ", ".join(udisponibles))
    secondes = {"s": 1,
                "min": 60,
                "h": 60 *60,
                "j": 24 * 60 * 60,
                "sem": 7 * 24 * 60 * 60,
                "mois": 30.44 * 24 * 60 * 60,
                "an": 365.24 * 24 * 60 *60}
    valeur, unité = ressayer(secondes)
    valeursec = valeur * secondes [unité]
    resultat = {u: valeursec / f for u, f in secondes.items()}
    for u, val in resultat.items():
        if u != unité:
            print(f"\n{formatvaleur(val)} {u}")

def ConvSurface():
    print("\nConversion de Surface :")
    udisponibles = ["m2", "cm2", "km2", "ha", "acre", "ft2", "in2"]
    print("Unités disponibles :", ", ".join(udisponibles))
    m2 = {"m2": 1,
          "cm2": 1 / 10_000,
          "km2": 1_000_000,
          "ha": 10_000,
          "acre": 4840 * 0.3048**2,
          "ft2": (381 / 1250)**2,
          "in2": (127 / 5000)**2}
    valeur, unité = ressayer(m2)
    valeurm2 = valeur * m2 [unité]
    resultat = {u: valeurm2 / f for u, f in m2.items()}
    for u, val in resultat.items():
        if u != unité:
            print(f"\n{formatvaleur(val)} {u}")

def ConvVitesse():
    print("\nConversion de Vitesse :")
    udisponibles = ["m/s", "km/h", "mph", "ft/s", "kn"]
    print("Unités disponibles :", ", ".join(udisponibles))
    facteur = {"m/s": 1,
                "km/h": 1000 / 3600,
                "mph": 1609.344 / 3600,
                "ft/s": 0.3048,
                "kn": 1852 / 3600}
    valeur, unité = ressayer(facteur)
    valeurms = valeur * facteur [unité]
    resultat = {u: valeurms / f for u, f in facteur.items()}
    print(f"{valeur} {unité} équivaut à :")
    for u, val in resultat.items():
        if u != unité:
            print(f"\n{formatvaleur(val)} {u}")

def ConvStockage():
    print("\nConversion de stockage :")
    udisponibles = ["o", "ko", "mo", "go", "to", "b", "kb", "mb", "gb", "tb"]
    print ("Unités disponibles", " ".join(udisponibles))
    octet = {"o": 1,
             "ko": 1000,
             "mo": 1000**2,
             "go": 1000**3,
             "to": 1000**4,
             "b": 1/8,
             "kb": 1000/8,
             "mb": 1000**2 / 8,
             "gb": 1000**3 / 8,
             "tb": 1000**4 / 8}
    valeur, unité = ressayer(octet)
    valeuroctet = valeur * octet[unité]
    resultat = {u: valeuroctet / f for u, f in octet.items()}
    print(f"{valeur} {unité} équivaut à :") 
    for u, val in resultat.items():
        if u != unité:
            print(f"\n{formatvaleur(val)} {u}")
            
def main():
    while True:
        choix = menu()
        if choix == "1":
            print ("\nVous avez choisi la Température.")
            ConvTemp ()
        elif choix == "2":
            print ("\nVous avez choisi la Masse.")
            ConvMasse ()
        elif choix == "3":
            print ("\nVous avez choisi la Longueur.")
            ConvLongueur ()
        elif choix == "4":
            print ("\nVous avez choisi la Vitesse.")
            ConvVitesse()
        elif choix =="5":
            print ("\nVous avez choisi le Temps.")
            ConvTemps ()
        elif choix =="6":
            print ("\nVous avez choisi le Volume.")
            ConvVolume ()
        elif choix =="7":
            print ("\nVous avez choisi la Surface.")
            ConvSurface ()        
        elif choix == "8":
            print ("\nVous avez choisi le Stockage.")
            ConvStockage()
        elif choix =="0":
            print("\nAu revoir!")
            break
        else:
            print ("Choix invalide. Veuillez recommencer.")
main()