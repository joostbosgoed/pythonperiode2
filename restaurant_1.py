menu = {
    "pizza": 10,
    "pasta": 12,
    "salade": 8,
    "soep": 6,
    "broodjes": 5,
    "ijs": 4
}

def hoofdmenu():
    print("1. toon het menu")
    print("2. doe een bestelling")
    print("3. rond de bestelling af")
    keuze = input("maak een keuze: ")
    return keuze
def toon_menu():
    for item in menu.items():
        print(item)

def doe_bestelling():
    bestelende = False
    while bestelende == False:
        besteling = input("wat wilt u bestellen?")
        bestelende = (besteling in menu)
        if bestelende == False:
            print("dat item staat niet op het menu")
        else:
            print(f"u heeft {besteling} besteld, dat kost {menu[besteling]} euro")


kiezen = True

print("welkom in restorand Joost")
while kiezen == True:
    hoofdmenu_keuze = hoofdmenu()

    match hoofdmenu_keuze:
        case "1":
            toon_menu()
        case "2":
            doe_bestelling()
        case "3":
            kiezen = False
        case _:
            print("ongeldige keuze, probeer opnieuw")
