anmeldingen = set()
muziek = {}
anmeldingenbetaald = set ()
persoonaangekomen = set()
def begin():
    print("wat will je doen \n 1. iemand aanmelden \n 2. bekijk aanmeldingen \n 3. voeg je favoriete muziek nummer toe aan de playlist \n 4. bekijk playlist \n 5. verwerk betaling \n 6. verwerk aanwezigheid \n 7. bekijk status \n 8. eindprograma")
    keuze = input("wat wil je doen? ")
    return keuze


def aanmelden():
    personen = input("wie will je aanmelden")
    personen = [item.strip() for item in personen.split(",")]
    anmeldingen.update(personen)
    print(anmeldingen)

def showaanmeldingen():
    for item in anmeldingen:
        print(item)
        
def muziektoevoegen():
    artiest = input ("wat is de artiest van je numer? ")
    liedje = input ("wat is de naam van het liedje? ")
    muziek[artiest] = liedje

def printmuziek():
    for key, value in muziek.items():
        print(f"{key}: {value}")

def betaling():
    betaalt = input ("voor wie is er betaald? ")
    if betaalt in anmeldingen:
        anmeldingenbetaald.add(betaalt)

    else:
        print ("die zit er niet in")

def aangekomen():
    aankomen = input ("voor wie is aangekomen? ")
    if aankomen in anmeldingen:
        persoonaangekomen.add(aankomen)
    else:
        print ("die heeft zig niet aangemeld") 


def status():
    statuscheck = input ("voor welke naam wil je de status zien? ")
    if statuscheck in anmeldingen:
        print ("hij is aangemeld")
    if statuscheck in anmeldingenbetaald:
        print("hij heeft betaald")
    if statuscheck in persoonaangekomen:
        print("hij is aangekomen")
        
        
organiserende = True
while organiserende == True:
    keuze = begin()
    match keuze:
        case '1':
            aanmelden()
        case '2':
            showaanmeldingen()
        case '3':
            muziektoevoegen()
        case '4':
            printmuziek()
        case '5':
            betaling()
        case '6':
            aangekomen()
        case '7':
            status()
        case '8':
            organiserende = False
        case _:
            print("die bestaat niet")
