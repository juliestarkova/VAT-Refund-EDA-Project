import pandas as pd
import glob
import os

# 1. Nastavení cest a parametrů
# Pokud máš soubory v podsložce, uprav cestu (např. "raw_excel/*.xlsx")
path = "/Users/uliakirillova/Desktop/DA/Projects/VAT refund/raw_excel/*.xlsx" 
files = [f for f in glob.glob(path) if not os.path.basename(f).startswith('~$')]

# Slovník pro sjednocení názvů v tomto listu
sjednoceni_doklady_dict = {
    'Datum podání': 'Datum podání žádosti'
}

# Seznam sloupců k odstranění (citlivé údaje)
sloupce_ke_smazani = ['DIČ']

all_doklady = []

# 2. Cyklus pro zpracování souborů
for file in sorted(files):
    # Pro tento list je záhlaví vždy na 1. řádku (index 0)
    df = pd.read_excel(file, sheet_name='evidence dokladů (fa,pa)', header=0, engine='openpyxl')

    # Čištění názvů sloupců (odstranění mezer a Unnamed)
    df.columns = df.columns.astype(str).str.strip()
    df = df.loc[:, ~df.columns.str.contains('^Unnamed')]

    # Sjednocení názvů a smazání nepotřebných sloupců
    df = df.rename(columns=sjednoceni_doklady_dict)
    cols_to_drop = [c for c in sloupce_ke_smazani if c in df.columns]
    df = df.drop(columns=cols_to_drop)

    # Přidání informace o zdroji
    df['Zdroj_soubor'] = os.path.basename(file)

    all_doklady.append(df)
    print(f"Zpracováno: {os.path.basename(file)}")

# 3. Finální spojení
master_doklady = pd.concat(all_doklady, ignore_index=True)

# 4. Uložení výsledku do CSV
master_doklady.to_csv("master_doklady_clean.csv", index=False)

print(f"\nHotovo! Celkový počet řádků: {len(master_doklady)}")
print(f"Počet sloupců: {len(master_doklady.columns)}")