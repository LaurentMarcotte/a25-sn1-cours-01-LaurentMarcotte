pressionMatin = float(input("Entrez la pression systolique matin: "))
pressionMidi = float(input("Entrez la pression systolique midi: "))
pressionSoir = float(input("Entrez la pression systolique soir: "))

moyenne = (pressionMatin + pressionMidi + pressionSoir) / 3
print(f"La moyenne de la pression systolique est de {moyenne} mmHg")