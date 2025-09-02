# ceci est une fonction, nous verrons au prochain cours comment les écrire
# l'indentation de la 2e ligne est importante (les espaces au début de la ligne)
def calcul_complexe(a, b, c):
    return a + c * (b - a)

print("Arrêter le temps, c'est impossible Marty.")
a = calcul_complexe(3, 5, 6)
#a = 15
b = calcul_complexe(a, 6, 4)
#b = -21
c = calcul_complexe(b, a, b)
#c = -777
a = calcul_complexe(a, a, a)
#a = 15
print("Le resultat est ", calcul_complexe(a, b, c))