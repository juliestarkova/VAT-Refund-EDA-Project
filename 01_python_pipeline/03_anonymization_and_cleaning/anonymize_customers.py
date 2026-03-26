import pandas as pd

# 1. Načtení dat a mappingů
df_zakaznici = pd.read_csv("master_zakaznici_clean.csv")
map_firmy = pd.read_csv("mapping_table_v2.csv")
map_obchodnici = pd.read_csv("mapping_obchodnici.csv")

# Očištění názvů sloupců od neviditelných mezer (např. 'Pobočka ')
df_zakaznici.columns = df_zakaznici.columns.str.strip()

# 2. Napojení Company_ID (normalizace pro spojení)
df_zakaznici['Zákazník_norm'] = df_zakaznici['Zákazník'].astype(str).str.strip().str.upper()
df_zakaznici = pd.merge(df_zakaznici, map_firmy, left_on='Zákazník_norm', right_on='Puvodni_Jmeno', how='left')

# 3. Napojení Salesperson_ID
df_zakaznici['obchodník_norm'] = df_zakaznici['obchodník'].astype(str)
df_zakaznici = pd.merge(df_zakaznici, map_obchodnici, left_on='obchodník_norm', right_on='Puvodni_Jmeno_Obchodnik', how='left')

# 4. Odstranění citlivých a nepotřebných sloupců
# Smažeme: Zákazník, obchodník, Poznámka, INFO 2, Agent a pomocné sloupce 🗑️
to_drop = [
    'Zákazník', 'Zákazník_norm', 'Puvodni_Jmeno', 
    'obchodník', 'obchodník_norm', 'Puvodni_Jmeno_Obchodnik',
    'Poznámka', 'INFO 2', 'Agent'
]
df_zakaznici_anonym = df_zakaznici.drop(columns=to_drop)

# 5. Přejmenování zbývajících sloupců do angličtiny
rename_dict = {
    'Firma_ID': 'Company_ID',
    'Obchodnik_ID': 'Salesperson_ID',
    'typ vratek': 'Refund_Type',
    'provize z předplateb': 'Prepayment_Commission',
    'Mini.prov': 'Min_Commission',
    '% stand.provize': 'Standard_Commission_Percentage',
    'období vratky': 'Refund_Period',
    'Datum podpisu': 'Signature_Date',
    'Pobočka': 'Branch'
}
df_zakaznici_anonym = df_zakaznici_anonym.rename(columns=rename_dict)

# Uložení výsledku
df_zakaznici_anonym.to_csv("anonym_customers.csv", index=False)
print("Anonymizace adresáře (bez Agenta) je hotová! 📂")