def toon_menu():
    print("\n--- FEEST ORGANISATIE MENU ---")
    print("1: Registreer aanmeldingen")
    print("2: Bekijk aanmeldingen")
    print("3: Voeg je favoriete muzieknummer toe aan de playlist")
    print("4: Bekijk playlist")
    print("5: Verwerk betaling")
    print("6: Verwerk aanwezigheid")
    print("7: Bekijk status")
    print("8: Einde programma")


def registreer_aanmeldingen(aanmeldingen, status_dict):
    invoer = input("Voer komma-gescheiden namen in (bijv. Jan, Piet, Klaas): ")
    namen = invoer.split(",")

    for naam in namen:
        schone_naam = naam.strip()
        if schone_naam:  
            if schone_naam not in aanmeldingen:
                aanmeldingen.add(schone_naam)
                status_dict[schone_naam] = (False, False)
                print(f"- {schone_naam} is aangemeld.")
            else:
                print(f"- {schone_naam} was al aangemeld.")


def bekijk_aanmeldingen(aanmeldingen):
    print("\n--- AANGEMELDE PERSONEN ---")
    if not aanmeldingen:
        print("Er zijn nog geen aanmeldingen.")
    else:
        for naam in aanmeldingen:
            print(naam)


def voeg_nummer_toe(playlist):
    titel = input("Wat is de titel van het nummer? ").strip()
    artiest = input("Wie is de artiest? ").strip()
    
    nummer_tuple = (artiest, titel)
    playlist.append(nummer_tuple)
    print(f"'{titel}' van {artiest} is toegevoegd aan de playlist!")


def bekijk_playlist(playlist):
    print("\n--- PLAYLIST ---")
    if not playlist:
        print("De playlist is nog leeg.")
    else:
        for index, (artiest, titel) in enumerate(playlist, start=1):
            print(f"{index}. {artiest} - {titel}")


def verwerk_betaling(aanmeldingen, status_dict):
    naam = input("Voor welke persoon is er betaald? ").strip()
    if naam in aanmeldingen:
        _, aanwezig = status_dict[naam]
        status_dict[naam] = (True, aanwezig)
        print(f"Betaling voor {naam} is verwerkt.")
    else:
        print(f"Fout: {naam} is niet aangemeld voor het feest.")


def verwerk_aanwezigheid(aanmeldingen, status_dict):
    naam = input("Welke persoon is aangekomen op het feest? ").strip()
    if naam in aanmeldingen:
        betaald, _ = status_dict[naam]
        status_dict[naam] = (betaald, True)
        print(f"Aanwezigheid voor {naam} is geregistreerd.")
    else:
        print(f"Fout: {naam} is niet aangemeld voor het feest.")


def bekijk_status(aanmeldingen, status_dict):
    naam = input("Voor welke naam wil je de status zien? ").strip()
    if naam in aanmeldingen:
        betaald, aanwezig = status_dict[naam]
        betaald_tekst = "Ja" if betaald else "Nee"
        aanwezig_tekst = "Ja" if aanwezig else "Nee"
        print(f"\nStatus van {naam}:")
        print(f"- Aangemeld: Ja")
        print(f"- Betaald:   {betaald_tekst}")
        print(f"- Aanwezig:  {aanwezig_tekst}")
    else:
        print(f"{naam} is niet aangemeld voor het feest.")


def main():
    aanmeldingen = set()
    playlist = []
    status_dict = {}

    while True:
        toon_menu()
        nummer = input("Kies je optie: ").strip()

        match nummer:
            case "1":
                registreer_aanmeldingen(aanmeldingen, status_dict)
            case "2":
                bekijk_aanmeldingen(aanmeldingen)
            case "3":
                voeg_nummer_toe(playlist)
            case "4":
                bekijk_playlist(playlist)
            case "5":
                verwerk_betaling(aanmeldingen, status_dict)
            case "6":
                verwerk_aanwezigheid(aanmeldingen, status_dict)
            case "7":
                bekijk_status(aanmeldingen, status_dict)
            case "8":
                print("Einde programma. Veel plezier op het feest!")
                break
            case _:
                print("Ongeldige input, kies een getal van 1 t/m 8.")


if __name__ == "__main__":
    main()
