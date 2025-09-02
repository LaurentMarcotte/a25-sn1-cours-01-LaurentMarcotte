import random
min = int(input("Entrez le nombre minimum: "))
max = int(input("Entrez le nombre maximum: "))

randomNumber = random.randint(min, max)
print(f"Le nombre aléatoire est de {randomNumber}")