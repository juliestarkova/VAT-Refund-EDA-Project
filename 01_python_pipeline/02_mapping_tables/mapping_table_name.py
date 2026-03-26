import pandas as pd

# Načteme původní clean soubory
df_zakaznici = pd.read_csv("master_zakaznici_clean.csv")
df_zadosti = pd.read_csv("master_zadosti_clean.csv")
df_doklady = pd.read_csv("master_doklady_clean.csv")

# Funkce pro lehkou normalizaci
def normalizuj_jmeno(df, sloupec):
    # Převedeme na string, ořežeme mezery a dáme na velká písmena
    df[sloupec] = df[sloupec].astype(str).str.strip().str.upper()
    return df

# Aplikujeme na všechny tři tabulky
df_zakaznici = normalizuj_jmeno(df_zakaznici, 'Zákazník')
df_zadosti = normalizuj_jmeno(df_zadosti, 'Firma')
df_doklady = normalizuj_jmeno(df_doklady, 'Klient')

# 1. Sesbíráme unikátní jména (pozor na název 'Klient' u dokladů)
vsechna_jmena_unikatni = pd.concat([
    df_zakaznici['Zákazník'], 
    df_zadosti['Firma'], 
    df_doklady['Klient']  # Tady je ta změna! 🔄
]).unique()

# 2. Seřadíme je pomocí funkce sorted (vyhne se chybě AttributeError)
vsechna_jmena_sorted = sorted([str(j) for j in vsechna_jmena_unikatni if pd.notna(j)])

# 3. Vytvoříme mapping_df
mapping_df_norm = pd.DataFrame({
    'Puvodni_Jmeno': vsechna_jmena_sorted,
    'Firma_ID': [f"F_{i+1:04d}" for i in range(len(vsechna_jmena_sorted))]
})

# 4. Uložíme jako verzi 2
mapping_df_norm.to_csv("mapping_table_v2.csv", index=False)

print(f"Nový číselník vytvořen po normalizaci!")
print(f"Původní počet entit: 671")
print(f"Nový počet entit: {len(mapping_df_norm)}")