#miniräknare
#Skrivar ut välkomstmeddelande och ber användaren att välja ett alternativ
print()
print("Välkommen till miniräknaren!")
print("Välj en av följande alternativ: ")

#While loop börjar
while True:
    #anvadaren väljer vad man vill räkna ut
    svarc = input("\nA = Addition\nS = Subtraktion\nM = Multiplikation\nD = Division\nQ = Avsluta\n\nDitt val: ")
    # Avslutar programmet om användaren väljer Q
    if svarc == "Q":
        break
    print()
    # Kontrollerar om användaren har valt ett giltigt alternativ
    if svarc not in ("A", "S", "M", "D", "Q"):
        print("Du kan bara välja A, S, M eller D. Försök igen!")
        continue
    # Frågar användaren om två tal att räkna med igen!
    svar = int(input("Skriv in ett tal: "))
    svarb = int(input("Skriv in ett tal till: "))
    # Utför beräkningen baserat på användarens val
    if svarc == "A":
        #Printar ut resultatet av additionen
        print("Du har valt addition. Resultatet är:", svar + svarb)
        print()
    elif svarc == "S":
        #Printar ut resultatet av subtraktionen
        print("Du har valt subtraktion. Resultatet är:", svar - svarb)
        print()
    elif svarc == "M":
        #Printar ut resultatet av multiplikationen
        print("Du har valt multiplikation. Resultatet är:", svar * svarb)
        print()
    elif svarc == "D":
        #Printar ut resultatet av divisionen
        print("Du har valt division. Resultatet är:", svar // svarb)
        print()
    else:
        #Printar ut ett felmeddelande om användaren har valt ett ogiltigt alternativ
        print("Ogiltigt val. Försök igen.")
        continue
    print()
    # frågar användaren om de vill göra en ny beräkning
    user_svar = input("Vill du göra en ny beräkning? Y/N: ")
    if user_svar == "N":
        break
#Om användaren väljer att avsluta, skrivs ett tackmeddelande ut.
print("Tack för att du använde miniräknaren!")