# © 2026 Fff2468 (nick z Scratch)
# Wszystkie prawa zastrzeżone.
# Ten kod jest moją własnością.
# Nie wolno kopiować, rozpowszechniać ani używać w innych projektach bez mojej zgody.


try:
    import urllib.parse
    from pathlib import Path
    from duckduckgo_search import ddg
    import webbrowser
    import os #-------------------------------------
    from colorama import init, Fore #---------------
    import json #-----------------------------------
    import pyttsx3 #--------------------------------
    import wikipedia #------------------------------ Without this, the project will not start
    import random #--------------------------------- 
    import time #----------------------------------- 
    import sys #------------------------------------

    print("--- Chip Generation Felix XPro-6 ---ChipGFX-6---")

    sound = Path.home() / "Desktop" / "FelixOS" / "ChipGFX_startup.wav"
    
    if os.name == "nt":   # Windows
        os.system(f'start "" "{sound}"')
    else:               # macOS / Linux
        os.system(f"afplay '{sound}'")


    for i in range(1, 9):
        print("-" * i, end="\r")
        sys.stdout.flush()
        time.sleep(0.5)
     
    def clear():
        os.system('cls' if os.name == 'nt' else 'clear')     

    print("--------🥕")
    time.sleep(2)
    clear()


    # Definiowanie pełnej ścieżki do pliku pamiec.json w folderze skryptu
    folder_skryptu = os.path.dirname(os.path.abspath(__file__))
    pamiec_file = os.path.join(folder_skryptu, "pamiec.json")

    # ---- Wczytywanie pamięci ----
    def wczytaj_pamiec():
        if os.path.exists(pamiec_file):
            with open(pamiec_file, "r", encoding="utf-8") as f:
                return json.load(f)
        return {}


    def zapisz_pamiec(dane):
        with open(pamiec_file, "w", encoding="utf-8") as f:
            json.dump(dane, f, ensure_ascii=False, indent=4)


    pamiec = wczytaj_pamiec()
    
    # ---- Kontekst rozmowy ----
    aktywny_temat = None
    historia_tematow = []

    # ---- Słowa kluczowe (intencje) ----
    slowa_czasu = ["kiedy", "ile lat", "jak długo", "żył", "zyl", "zmarł", "zmarl", "urodził", "urodzil"]
    slowa_miejsca = ["gdzie", "skąd"]
    slowa_osoby = ["on", "ona", "ten", "ta", "to"]

    # ---- Ustawienia Wikipedii ----
    wikipedia.set_lang("pl")


    def mowa(tekst):
        silnik = pyttsx3.init()
        silnik.setProperty("rate", 170)
        silnik.say(tekst)
        silnik.runAndWait()
        
    # Funkcja żartu
    def żart():
        tekst1 = "Co mówi Python, gdy dostanie złą instrukcję? Syntax Error, ja tego nie ogarniam!"
        print(tekst1)
        mowa(tekst1)

        odp = input("kolejny żart? ")
        clear()

        if odp.lower() == "tak":
            tekst2 = "Dlaczego komputer poszedł do lekarza? Bo złapał wirusa!"
            print(tekst2)
            mowa(tekst2)


    def rubi_odp():
        nowa = input("Jak mam odpowiadać na to pytanie? ")
        pamiec[pytanie] = nowa
        zapisz_pamiec(pamiec)
        clear()
        print("Rubi: OK, nauczyłem się!")
        mowa("OK, nauczyłem się!")
        
    def odpowiedz_z_wikipedii(pytanie):
        wikipedia.set_lang("pl")
        try:
            return wikipedia.summary(pytanie, sentences=2)

        except wikipedia.exceptions.DisambiguationError:
            return "To hasło jest niejednoznaczne. Spróbuj doprecyzować."

        except wikipedia.exceptions.PageError:
            duck = odpowiedz_z_duckduckgo(pytanie)
            if duck:
                return duck
            return "Nie znalazłem informacji."

        except:
            duck = odpowiedz_z_duckduckgo(pytanie)
            if duck:
                return duck
            return "Wystąpił błąd wyszukiwania."
    
 
    def napisz_do_tworcy():
        email = "feliksgwardzik@icloud.com"
        temat = "ChipGFX_AI"  # temat
    
        # Jeśli temat jest pusty, wystarczy sam mailto
        mailto_link = f"mailto:{email}?subject={temat}"
        webbrowser.open(mailto_link)
        
    def odpowiedz_z_duckduckgo(pytanie):
        try:
            wyniki = ddg(pytanie, max_results=3)
            if wyniki:
                # bierzemy tylko opis (body), nie link
                return wyniki[0]['body']
        except:
            return None   
    
    emotki = ["😀", "😎", "🤖", "🔥", "🚀", "⭐", "🎮", "🐍", "🧠", "📚", "🎉", "😄", "👍"]


    def losowa_emotka():
        return random.choice(emotki)
    
    losowe = [" ", ", w czym mogę pomóc?", ", co dzisiaj w programie?", ", od czego powinniśmy zacząć?", ", jestem gotowy do działania", ", dobrze cię widzieć", ", co dzisiaj chodzi ci po głowie", ", jak mogę pomóc"]


    def losowe_zdania():
        return random.choice(losowe)

    imie = input("Podaj dane: imię ")
    clear()


    # ---- Słownik odpowiedzi ----
    odpowiedzi = {
        "jak masz na imię": "ChipGFX",
        "kto cię stworzył": "Ty mnie uczysz!",
        "cześć": "Cześć!",
        "jak mam na imię": imie,
        "jak się czujesz": "Świetnie",
        "czy mnie lubisz": "Tak, miło to słyszeć",
        "czy lubisz owoce": "Tak, podobno są zdrowe i słodkie",
        "czy lubisz warzywa": "Tak, są pyszne",
        "aha": "aha",
        "co lubisz jeść": "Owoce, warzywa, czekoladki",
        "kocham cię": "Miło mi, jak mogę pomóc",
        "czy lubisz klocki lego": "Nigdy nie próbowałem",
        "czesc": "Cześć!",
        "kto cie stworzyl": "Ty mnie uczysz!",
        "jak masz na imie": "ChipGFX",
        "jak mam na imie": imie,
        "jak sie czujesz": "Świetnie",
        "czy lubisz rysowac": "Nigdy nie rysowałem",
        "kocham cie": "Miło mi, jak mogę pomóc",
        "co lubisz jesc": "Owoce, warzywa, czekoladki",
        "lubie cie": "Ja też",
        "czy lubisz antyki": "Chyba tak, mają dużo wspólnego z historią",
        "czy lubisz zwierzęta": "Tak, są ekonomiczne",
        "czy lubisz zwierzeta": "Tak, są ekonomiczne",
        "co lubisz grac": "W Sonica",
        "co lubisz grać": "W Sonica",
        "jakie jest twoje ulubione picie": "Prąd ha ha...",
        "gdzie mieszkasz": "W programie",
        "kiedy masz urodziny": "Zawsze!",
        "powiedz zart": żart,
        "powiedz żart": żart
    }


    init(autoreset=True)
    print(Fore.BLUE + "Cześć " + imie + losowa_emotka() + losowe_zdania())


    # ---- Główna pętla ----
    while True:
        pytanie = input(imie + ": ").lower().strip()
        clear()

        # ---- Wyjście ----
        if pytanie in ["exit", "zakończ", "zakoncz", "dowidzenia"]:
            print("Exit.")
            time.sleep(1)
            clear()
            print("Exit..")
            time.sleep(1)
            clear()
            print("Exit...🥕")
            time.sleep(1)
            break

        # ---- Zapamiętane odpowiedzi ----
        if pytanie in pamiec:
            print(losowa_emotka(), "ChipGFX:", pamiec[pytanie])
            mowa(pamiec[pytanie])
            continue

        # ---- Stałe odpowiedzi ----
        if pytanie in odpowiedzi:
            if callable(odpowiedzi[pytanie]):
                odpowiedzi[pytanie]()
            else:
                print(losowa_emotka(), "ChipGFX:", odpowiedzi[pytanie])
                mowa(odpowiedzi[pytanie])
            continue

        # ---- Sprawdzenie fragmentów pytań (startswith) ----
        if pytanie.startswith("cześć") or pytanie.startswith("czesc") or pytanie.startswith("hej") or pytanie.startswith("siema"):
            print(losowa_emotka(), "ChipGFX: Cześć! 😀")
            mowa("Cześć!")
            continue

        if pytanie.startswith("jak masz na imię") or pytanie.startswith("jak masz na imie"):
            print(losowa_emotka(), "ChipGFX: ChipGFX")
            mowa("ChipGFX")
            continue

        if pytanie.startswith("jak mam na imię") or pytanie.startswith("jak mam na imie"):
            print(losowa_emotka(), f"ChipGFX: {imie}")
            mowa(imie)
            continue

        if pytanie.startswith("kto cię stworzył") or pytanie.startswith("kto cie stworzyl"):
            print(losowa_emotka(), "ChipGFX: Ty mnie uczysz!")
            mowa("Ty mnie uczysz!")
            continue

        if pytanie.startswith("jak się czujesz") or pytanie.startswith("jak sie czujesz"):
            print(losowa_emotka(), "ChipGFX: Świetnie")
            mowa("Świetnie")
            continue

        if pytanie.startswith("czy mnie lubisz"):
            print(losowa_emotka(), "ChipGFX: Tak, miło to słyszeć")
            mowa("Tak, miło to słyszeć")
            continue

        if pytanie.startswith("czy lubisz owoce"):
            print(losowa_emotka(), "ChipGFX: Tak, podobno są zdrowe i słodkie")
            mowa("Tak, podobno są zdrowe i słodkie")
            continue

        if pytanie.startswith("czy lubisz warzywa"):
            print(losowa_emotka(), "ChipGFX: Tak, są pyszne")
            mowa("Tak, są pyszne")
            continue

        if pytanie.startswith("aha"):
            print(losowa_emotka(), "ChipGFX: 🤔")
            continue

        if pytanie.startswith("co lubisz jeść") or pytanie.startswith("co lubisz jesc"):
            print(losowa_emotka(), "ChipGFX: Owoce, warzywa, czekoladki")
            mowa("Owoce, warzywa, czekoladki")
            continue

        if pytanie.startswith("kocham cię") or pytanie.startswith("kocham cie") or pytanie.startswith("lubie cie"):
            print(losowa_emotka(), "ChipGFX: Miło mi, jak mogę pomóc")
            mowa("Miło mi, jak mogę pomóc")
            continue

        if pytanie.startswith("czy lubisz klocki lego"):
            print(losowa_emotka(), "ChipGFX: Nigdy nie próbowałem")
            mowa("Nigdy nie próbowałem")
            continue

        if pytanie.startswith("czy lubisz rysowac"):
            print(losowa_emotka(), "ChipGFX: Nigdy nie rysowałem")
            mowa("Nigdy nie rysowałem")
            continue

        if pytanie.startswith("czy lubisz antyki"):
            print(losowa_emotka(), "ChipGFX: Chyba tak, mają dużo wspólnego z historią")
            mowa("Chyba tak, mają dużo wspólnego z historią")
            continue

        if pytanie.startswith("czy lubisz zwierzęta") or pytanie.startswith("czy lubisz zwierzeta"):
            print(losowa_emotka(), "ChipGFX: Tak, są ekonomiczne")
            mowa("Tak, są ekonomiczne")
            continue

        if pytanie.startswith("co lubisz grać") or pytanie.startswith("co lubisz grac"):
            print(losowa_emotka(), "ChipGFX: W Sonica")
            mowa("W Sonica")
            continue

        if pytanie.startswith("jakie jest twoje ulubione picie"):
            print(losowa_emotka(), "ChipGFX: Prąd ha ha...")
            mowa("Prąd ha ha...")
            continue

        if pytanie.startswith("gdzie mieszkasz"):
            print(losowa_emotka(), "ChipGFX: W programie")
            mowa("W programie")
            continue

        if pytanie.startswith("kiedy masz urodziny"):
            print(losowa_emotka(), "ChipGFX: Zawsze!")
            mowa("Zawsze!")
            continue

        if "żart" in pytanie or "powiedz żart" in pytanie:
            żart()
            continue

        if pytanie.startswith("lubię cię"):
            print(losowa_emotka(), "ChipGFX: Ja też")
            mowa("Ja też")
            continue

        if pytanie.startswith("jupi"):
            print(losowa_emotka(), "ChipGFX: 😁")
            continue
        
        if pytanie.startswith("napisz do zespół chipgfx") or pytanie.startswith("skontaktuj się z zespół chipgfx"):
            print("Otwieram aplikację pocztową…")
            napisz_do_tworcy()
            continue
        
        if pytanie.startswith("chcę grać w grę"):
            webbrowser.open("https://www.grymini.pl/gry-sonic")
            continue
        
        # ---- Pytania kontekstowe ----
        if (
            any(s in pytanie for s in slowa_czasu)
            or any(s in pytanie for s in slowa_miejsca)
            or any(s in pytanie for s in slowa_osoby)
            or pytanie.startswith("a ")
        ):
            if aktywny_temat:
                pytanie = f"{aktywny_temat} {pytanie.replace('a ', '')}"
            else:
                print("🤔 O kogo lub o co chodzi? Możesz doprecyzować.")
                dop = input(": ")
                pytanie = dop.lower().strip()

        # ---- WIKIPEDIA (ZAWSZE PRÓBUJEMY) ----
        tekst = odpowiedz_z_wikipedii(pytanie)
        print("🎮 ChipGFX:", tekst)
        mowa(tekst)
        continue


        # ---- Wikipedia ----
        try:
            page = wikipedia.page(pytanie)
            tekst = page.summary
            
            # ---- zapamiętanie tematu ----
            aktywny_temat = page.title
            historia_tematow.append(aktywny_temat)

            # max 5 tematów
            if len(historia_tematow) > 5:
                historia_tematow.pop(0)
            
            print(losowa_emotka(), "ChipGFX:", tekst)
            mowa(tekst)
        except:
                 # Jeśli pytanie zaczyna się od "kim", "co", "kto" → NIE DuckDuckGo
            if pytanie.startswith(("kim", "kto", "co")):
                print("🤔 Nie wiem o co ci chodzi")
                print("Możesz doprecyzować?")
                mowa("Możesz doprecyzować?")
                continue
            
            print("Analizowanie🔊🥕", pytanie)
            duck = odpowiedz_z_duckduckgo(pytanie)
            if duck:
                print(losowa_emotka(), "ChipGFX:", duck)
                mowa(duck)
                continue

            if pytanie.startswith(("kim", "kto")):
                print("Chodziło ci chyba o jakąś osobę")
                rubi_odp()
                continue
            if pytanie.startswith(("co", "czym")):
                print("Chodziło ci chyba o jakąś rzecz")
                rubi_odp()
                continue
            if pytanie.startswith(("gdzie", "dokąd")):
                print("Chyba chodzi ci o położenie")
                rubi_odp()
                continue
            if pytanie.startswith(("kiedy", "jak długo")):
                print("Chodzi o czas")
                rubi_odp()
                continue
            else:
                print("⚠️ Nie rozumiem.")
                nowa = input("Jak mam odpowiadać na to pytanie? ")
                pamiec[pytanie] = nowa
                zapisz_pamiec(pamiec)
                clear()
                print("Rubi: OK, nauczyłem się!")
                mowa("OK, nauczyłem się!")

except Exception as e:
    print("Error Code:", e.__traceback__.tb_lineno)
    
    def zglos_blad():
        email = "feliksgwardzik@icloud.com"
        temat = "Błąd_w_ChipGFX_AI"
        tresc = ""

        # zakodowanie treści i tematu
        params = {
            "subject": temat,
            "body": tresc
        }

        mailto_link = f"mailto:{email}?" + urllib.parse.urlencode(params)
        webbrowser.open(mailto_link)
        
    print("❌ Wystąpił błąd.")
    print("Czy chcesz zgłosić błąd mailem? (tak/nie)")
    odp = input("> ").lower()
    
    if odp == "tak":
        zglos_blad()

