menu = {
    "pizza": 12.50,
    "soep": 6.00,
    "pasta": 11.00,
    "salade": 8.50,
    "ijs": 4.50
}

def toon_menu(menu_dict):
    print("\n--- Ons Menu ---")
    for gerecht, prijs in menu_dict.items():
        print(f"{gerecht.capitalize():<10} : €{prijs:.2f}")
    print("----------------")

def doe_bestelling(menu_dict):
    gerecht = input("\nWat wilt u bestellen? ").strip().lower()
    if gerecht in menu_dict:
        prijs = menu_dict[gerecht]
        print(f"Uw bestelling voor '{gerecht}' (€{prijs:.2f}) is geplaatst!")
    else:
        print(f"Sorry, '{gerecht}' staat helaas niet op ons menu.")

def main():
    print("Welkom bij Restaurant Domino's!")

    while True:
        print("\nHoofdmenu:")
        print("1 - toon het menu")
        print("2 - doe een bestelling")
        print("3 - rond de bestelling af")

        keuze = input("\nMaak een keuze (1, 2 of 3): ").strip()

        if keuze == "1":
            toon_menu(menu)
        elif keuze == "2":
            doe_bestelling(menu)
        elif keuze == "3":
            print("\nBedankt voor uw bestelling en tot ziens!")
            break
        else:
            print("\nOngeldige invoer. Kies alstublieft 1, 2 of 3.")

if __name__ == "__main__":
    main()
