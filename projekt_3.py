"""
projekt_3.py:

author: Filip Hazuka
email: hazuk89224@mot.sps-dopravni.cz
discord: HazukaF #8818
"""

import sys
import csv
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup


def zkontroluj_argumenty():
    if len(sys.argv) != 3:
        print("Chyba: Musíš zadat 2 argumenty.")
        print("Použití: py projekt_3.py <odkaz> <vystupni_soubor.csv>")
        quit()

    odkaz = sys.argv[1]
    vystupni_soubor = sys.argv[2]

    if not odkaz.startswith("https://www.volby.cz/"):
        print("Chyba: První argument musí být odkaz na stránku www.volby.cz.")
        quit()

    if not vystupni_soubor.endswith(".csv"):
        print("Chyba: Druhý argument musí být název souboru s koncovkou .csv.")
        quit()

    return odkaz, vystupni_soubor


def stahni_html(odkaz):
    odpoved = requests.get(odkaz)

    if odpoved.status_code != 200:
        print("Chyba: Nepodařilo se stáhnout stránku.")
        quit()

    return BeautifulSoup(odpoved.text, "html.parser")


def ziskej_obce(html, hlavni_odkaz):
    radky = html.find_all("tr")
    obce = []

    for radek in radky:
        bunky = radek.find_all("td")

        if len(bunky) >= 2:
            odkaz_tag = bunky[0].find("a")
            kod_obce = bunky[0].get_text(strip=True)
            nazev_obce = bunky[1].get_text(strip=True)

            if kod_obce.isdigit() and odkaz_tag:
                detail_odkaz = urljoin(hlavni_odkaz, odkaz_tag["href"])

                obce.append({
                    "code": kod_obce,
                    "location": nazev_obce,
                    "url": detail_odkaz
                })

    return obce


def ziskej_zakladni_udaje(detail_html):
    bunky = detail_html.find_all("td", {"class": "cislo"})

    registrovani = bunky[3].get_text(strip=True).replace("\xa0", "")
    obalky = bunky[4].get_text(strip=True).replace("\xa0", "")
    platne_hlasy = bunky[7].get_text(strip=True).replace("\xa0", "")

    return {
        "registered": registrovani,
        "envelopes": obalky,
        "valid": platne_hlasy
    }


def ziskej_strany_a_hlasy(detail_html):
    nazvy_stran = detail_html.find_all("td", {"class": "overflow_name"})
    hlasy_stran = detail_html.find_all(
        "td",
        {"headers": ["t1sa2 t1sb3", "t2sa2 t2sb3"]}
    )

    vysledky_stran = {}

    for strana, hlasy in zip(nazvy_stran, hlasy_stran):
        nazev_strany = strana.get_text(strip=True)
        pocet_hlasu = hlasy.get_text(strip=True).replace("\xa0", "")

        vysledky_stran[nazev_strany] = pocet_hlasu

    return vysledky_stran


def zpracuj_obec(obec):
    detail_html = stahni_html(obec["url"])

    zakladni_udaje = ziskej_zakladni_udaje(detail_html)
    strany_a_hlasy = ziskej_strany_a_hlasy(detail_html)

    vysledek_obce = {
        "code": obec["code"],
        "location": obec["location"],
        **zakladni_udaje,
        **strany_a_hlasy
    }

    return vysledek_obce


def uloz_do_csv(vysledky, vystupni_soubor):
    hlavicka = vysledky[0].keys()

    with open(vystupni_soubor, mode="w", newline="", encoding="utf-8-sig") as soubor:
        zapisovac = csv.DictWriter(soubor, fieldnames=hlavicka)
        zapisovac.writeheader()
        zapisovac.writerows(vysledky)


def main():
    odkaz, vystupni_soubor = zkontroluj_argumenty()

    print("Zadaný odkaz:", odkaz)
    print("Výstupní soubor:", vystupni_soubor)

    html = stahni_html(odkaz)
    print("Stránka byla úspěšně stažena.")

    obce = ziskej_obce(html, odkaz)
    print("Počet nalezených obcí:", len(obce))

    if not obce:
        print("Chyba: Nebyly nalezeny žádné obce.")
        quit()

    vysledky = []

    for obec in obce:
        print("Zpracovávám obec:", obec["location"])
        vysledek_obce = zpracuj_obec(obec)
        vysledky.append(vysledek_obce)

    print("Hotovo. Počet zpracovaných obcí:", len(vysledky))

    uloz_do_csv(vysledky, vystupni_soubor)

    print("Data byla uložena do souboru:", vystupni_soubor)
    print("První zpracovaná obec:")
    print(vysledky[0])


if __name__ == "__main__":
    main()