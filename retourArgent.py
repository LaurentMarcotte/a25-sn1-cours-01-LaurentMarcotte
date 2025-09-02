
montant_initial = float(input("Saisir un montant : "))
montant_restant = montant_initial


nb_billets100 = int(montant_restant // 100)
montant_restant = montant_restant - (nb_billets100 * 100)


nb_billets50 = int(montant_restant // 50)
montant_restant = montant_restant - (nb_billets50 * 50)


nb_billets20 = int(montant_restant // 20)
montant_restant = montant_restant - (nb_billets20 * 20)


nb_billets10 = int(montant_restant // 10)
montant_restant = montant_restant - (nb_billets10 * 10)


nb_billets5 = int(montant_restant // 5)
montant_restant = montant_restant - (nb_billets5 * 5)


print("Billets :")
print(f"{nb_billets100} x 100$")
print(f"{nb_billets50} x 50$")
print(f"{nb_billets20} x 20$")
print(f"{nb_billets10} x 10$")
print(f"{nb_billets5} x 5$")
print(f"Reste {montant_restant:.2f}$")
