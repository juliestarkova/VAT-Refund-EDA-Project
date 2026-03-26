import pandas as pd
import glob
import os

# 1. Nastavení cest a parametrů
path = "raw_excel/*.xlsx"
files = [f for f in glob.glob(path) if not os.path.basename(f).startswith('~$')]

# Slovník pro sjednocení názvů
sjednoceni_dict = {
    'Datum podání': 'Datum podání žádosti',
    'Poznámky (výjimky ohledně provizí apod.)': 'Poznámka k provizi'
}

# Seznam sloupců k odstranění
sloupce_ke_smazani = [
    'Paragony za celý rok 2019', 'Paragony za celý rok 2020', 
    'Paragony za celý rok 2021', 'Paragony za celý rok 2022', 
    'Paragony za celý rok 2023', 'Paragony za celý rok 2024',
    'DIČ'
]

all_df = []

# 2. Cyklus pro zpracování souborů
for file in sorted(files):
    # Dynamické záhlaví: 2021 začíná 2. řádkem (index 1), ostatní 4. řádkem (index 3)
    header_row = 1 if "2021" in file else 3
    
    # Načtení listu
    df = pd.read_excel(file, sheet_name='přehled podaných žádostí', header=header_row, engine='openpyxl')
    
    # Čištění názvů sloupců (odstranění mezer a Unnamed)
    df.columns = df.columns.str.strip()
    df = df.loc[:, ~df.columns.str.contains('^Unnamed')]
    
    # Sjednocení názvů a smazání nepotřebných sloupců
    df = df.rename(columns=sjednoceni_dict)
    cols_to_drop = [c for c in sloupce_ke_smazani if c in df.columns]
    df = df.drop(columns=cols_to_drop)
    
    # Přidání informace o zdroji
    df['Zdroj_soubor'] = os.path.basename(file)
    
    all_df.append(df)
    print(f"Zpracováno: {os.path.basename(file)}")

# 3. Finální spojení
master_zadosti = pd.concat(all_df, ignore_index=True)

print(f"\nHotovo! Celkový počet řádků: {len(master_zadosti)}")
print(f"Počet sloupců: {len(master_zadosti.columns)}")

master_zadosti.to_csv("master_zadosti_clean.csv", index=False)