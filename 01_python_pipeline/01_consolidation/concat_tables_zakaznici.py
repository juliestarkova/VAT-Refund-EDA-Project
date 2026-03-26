import pandas as pd
import glob
import os

path = "/Users/uliakirillova/Desktop/DA/Projects/VAT refund/raw_excel/*.xlsx" 
files = [f for f in glob.glob(path) if not os.path.basename(f).startswith('~$')]

all_zakaznici = []

for file in sorted(files):
    df = pd.read_excel(file, sheet_name='zakaznici soupis', header=0)
    
    # Očištění názvů
    df.columns = df.columns.astype(str).str.strip()
    df = df.loc[:, ~df.columns.str.contains('^Unnamed')]
    
    all_zakaznici.append(df)

# Spojíme vše dohromady
master_zakaznici = pd.concat(all_zakaznici, ignore_index=True)

# Ponecháme si jen nejnovější záznam pro každého zákazníka
# (předpokládáme, že v novějších souborech jsou aktuálnější info)
master_zakaznici_clean = master_zakaznici.drop_duplicates(subset=['Zákazník'], keep='last')

master_zakaznici_clean.to_csv("master_zakaznici_clean.csv", index=False)

print(f"Původní počet řádků (včetně duplicit): {len(master_zakaznici)}")
print(f"Počet unikátních zákazníků: {len(master_zakaznici_clean)}")