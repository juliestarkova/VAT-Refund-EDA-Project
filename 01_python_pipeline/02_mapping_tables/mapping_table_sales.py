import pandas as pd

# 1. Načtení dat
df_zadosti = pd.read_csv("master_zadosti_clean.csv")
df_doklady = pd.read_csv("master_doklady_clean.csv")
df_zakaznici = pd.read_csv("master_zakaznici_clean.csv")

# 2. Sběr jmen bez normalizace
# Jen převedeme na string, aby se s tím dalo pracovat, ale obsah necháme
obchodnici_list = pd.concat([
    df_zadosti['Obchodník'].astype(str),
    df_doklady['Ochodník'].astype(str),
    df_zakaznici['obchodník'].astype(str)
])

# 3. Odstranění duplicit a prázdných hodnot
# Použijeme pd.notna() pro bezpečné odfiltrování prázdných hodnot
unikatni_obchodnici = sorted([str(o) for o in obchodnici_list.unique() if pd.notna(o) and str(o).strip() not in ['nan', 'None', '']])

# 4. Vytvoření mapping tabulky
mapping_obchodnici = pd.DataFrame({
    'Puvodni_Jmeno_Obchodnik': unikatni_obchodnici,
    'Obchodnik_ID': [f"OB_{i+1:03d}" for i in range(len(unikatni_obchodnici))]
})

# 5. Uložení
mapping_obchodnici.to_csv("mapping_obchodnici.csv", index=False)

print(f"Mapping pro obchodníky (bez normalizace) hotov!")
print(f"Počet unikátních záznamů: {len(mapping_obchodnici)}")