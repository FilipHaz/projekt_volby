# Scraper výsledků voleb 2017

## Popis projektu

Tento projekt slouží ke stažení výsledků voleb do Poslanecké sněmovny Parlamentu České republiky z roku 2017 z webu volby.cz.

Program stáhne výsledky pro zvolený územní celek a uloží je do CSV souboru. Každý řádek ve výstupním souboru obsahuje výsledky pro jednu obec.

## Autor

Filip Hazuka  
email: hazuk89224@mot.sps-dopravni.cz  
discord: HazukaF #8818

## Instalace knihoven

Nejdříve je potřeba vytvořit virtuální prostředí:

```powershell
py -m venv venv
```

Aktivace virtuálního prostředí ve Windows PowerShellu:

```powershell
.\venv\Scripts\Activate.ps1
```

Pokud PowerShell nepovolí spuštění prostředí, je možné v aktuálním okně zadat:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
```

Poté znovu aktivovat virtuální prostředí:

```powershell
.\venv\Scripts\Activate.ps1
```

Instalace potřebných knihoven ze souboru `requirements.txt`:

```powershell
pip install -r requirements.txt
```

## Spuštění programu

Program se spouští pomocí dvou argumentů:

```powershell
py projekt_3.py "odkaz_na_uzemni_celek" "nazev_vystupniho_souboru.csv"
```

První argument je odkaz na stránku územního celku na webu volby.cz.

Druhý argument je název výstupního CSV souboru.

## Ukázka spuštění

Ukázka pro okres Benešov:

```powershell
py projekt_3.py "https://www.volby.cz/pls/ps2017nss/ps32?xjazyk=CZ&xkraj=2&xnumnuts=2101" "vysledky_benesov.csv"
```

## Ukázka průběhu programu

```text
Zadaný odkaz: https://www.volby.cz/pls/ps2017nss/ps32?xjazyk=CZ&xkraj=2&xnumnuts=2101
Výstupní soubor: vysledky_benesov.csv
Stránka byla úspěšně stažena.
Počet nalezených obcí: 114
Zpracovávám obec: Benešov
Zpracovávám obec: Bernartice
...
Hotovo. Počet zpracovaných obcí: 114
Data byla uložena do souboru: vysledky_benesov.csv
```

## Výstup

Výstupem programu je CSV soubor. Každý řádek obsahuje výsledky pro jednu obec.

Soubor obsahuje například tyto sloupce:

```text
code, location, registered, envelopes, valid, Občanská demokratická strana, Řád národa - Vlastenecká unie, ...
```

Význam základních sloupců:

- `code` — kód obce
- `location` — název obce
- `registered` — voliči v seznamu
- `envelopes` — vydané obálky
- `valid` — platné hlasy
- další sloupce — kandidující strany a počet hlasů pro každou z nich

## Soubory v projektu

Projekt obsahuje:

- `projekt_3.py` — hlavní Python soubor
- `requirements.txt` — seznam použitých knihoven
- `README.md` — dokumentace projektu
- `vysledky_benesov.csv` — ukázkový výstup
