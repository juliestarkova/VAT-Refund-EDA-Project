import pandas as pd

# 1. Načtení dat
df_zadosti = pd.read_csv("master_zadosti_clean.csv")
map_firmy = pd.read_csv("mapping_table_v2.csv")
map_obchodnici = pd.read_csv("mapping_obchodnici.csv")

# 2. Propojení (Merge) - používáme původní česká jména
df_zadosti['Firma_norm'] = df_zadosti['Firma'].astype(str).str.strip().str.upper()
df_zadosti = pd.merge(df_zadosti, map_firmy, left_on='Firma_norm', right_on='Puvodni_Jmeno', how='left')

df_zadosti['Obchodnik_str'] = df_zadosti['Obchodník'].astype(str)
df_zadosti = pd.merge(df_zadosti, map_obchodnici, left_on='Obchodnik_str', right_on='Puvodni_Jmeno_Obchodnik', how='left')

# 3. Definice anglických názvů (Translation Dictionary)
rename_map = {
    'Spravuje PRA/TŘA': 'Managed_By',
    'Poř. číslo žádosti': 'Request_Order_Num',
    'Datum podání žádosti': 'Submission_Date',
    'Referenční číslo žádosti': 'Reference_Num',
    'Předplatba ano/ne': 'Is_Prepaid',
    'Země': 'Country',
    'Období': 'Period',
    'Částka na žádosti': 'Request_Amount',
    'Měna na žádosti': 'Request_Currency',
    'Rozhodnutí z FÚ': 'Tax_Office_Decision',
    'Poznámka': 'Note',
    'Vrácení externích dokladů': 'Ext_Docs_Returned',
    'Vráceno z Fú DNE': 'Tax_Office_Return_Date',
    'Částka vrácena z FÚ': 'Amount_Returned_Tax_Office',
    'Částka vrácená zákazníkovi po odečtení provize vč. DPH': 'Client_Refund_Net',
    'Měna vrácené částky': 'Refund_Currency',
    'Provize %': 'Commission_Pct',
    'Předpokládaná provize': 'Estimated_Commission',
    'Erneks provize': 'Internal_Commission',
    'DPH z provize 21 %': 'Commission_VAT_21',
    'Provize celkem vč. DPH': 'Total_Commission_VAT',
    'Měna provize': 'Commission_Currency',
    'Částka vrácena zákazníkovi (bez DPH)': 'Client_Refund_Excl_VAT',
    'Provizní faktura': 'Commission_Invoice_Num',
    'Číslo postoupení': 'Assignment_Num',
    'Datum provizní faktury': 'Commission_Invoice_Date',
    'Poznámka k provizi': 'Commission_Note',
    'Zdroj_soubor': 'Source_File',
    'Potvrzení o přijetí z ČR': 'Receipt_Confirmation_CZ',
    'Potvrzení o přijetí z EU': 'Receipt_Confirmation_EU',
    'Částka na žádosti v EUR v den podání': 'Request_Amount_EUR',
    'Firma_ID': 'Company_ID',
    'Obchodnik_ID': 'Salesperson_ID'
}

# 4. Čištění a finální úprava
# Smažeme sloupce, které obsahují osobní údaje nebo byly jen pomocné
to_drop = ['Firma', 'Firma_norm', 'Puvodni_Jmeno', 'Obchodník', 'Obchodnik_str', 'Puvodni_Jmeno_Obchodnik']
df_final = df_zadosti.drop(columns=to_drop)

# Přejmenujeme zbytek na angličtinu
df_final = df_final.rename(columns=rename_map)

# 5. Uložení
df_final.to_csv("anonym_requests_en.csv", index=False)

print("Mapping proběhl úspěšně! 🚀")
print(f"Finální sloupce: {df_final.columns.tolist()}")