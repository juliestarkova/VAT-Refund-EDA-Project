import pandas as pd
import numpy as np

# 1. Načtení dat a mappingů
df_doklady = pd.read_csv("master_doklady_clean.csv")
map_firmy = pd.read_csv("mapping_table_v2.csv")
map_obchodnici = pd.read_csv("mapping_obchodnici.csv")

# 2. Definice překladového slovníku
rename_map = {
    'FA/PAR': 'Invoice_Type',
    'Externí doklady došly': 'External_Docs_Received',
    'Datum faktury': 'Invoice_Date',
    'Číslo faktury': 'Invoice_Number',
    'Kód produktu': 'Product_Code',
    'Vratka standardní / předplacená': 'Refund_Type',
    'Země': 'Country',
    'Období pro DPH': 'VAT_Period',
    'Sazba daně základní': 'Tax_Rate_Base',
    'Základ daně základní  měna': 'Tax_Base_Amount',
    'DPH základní měna': 'VAT_Amount_Base',
    'Celkem    měna': 'Total_Amount_Currency',
    'Měna': 'Currency',
    'INFO 1': 'Info_1',
    'INFO 2': 'Info_2',
    'Datum podání žádosti': 'Application_Submission_Date',
    'Datum vrácení z FÚ': 'Tax_Office_Return_Date',
    'Provize předplatba    %': 'Prepaid_Commission_Pct',
    'Datum předplatby': 'Prepayment_Date',
    'Oznámení o poskytnutí zálohy VS': 'Advance_Notice_VS',
    'číslo postoupení': 'Assignment_Number',
    'Předplaceno: částka DPH snížená o ERNEKS  provize včetně DPH': 'Prepaid_VAT_Net_Commission',
    'provize  % dle smlouvy (bez DPH)': 'Contract_Commission_Pct',
    'DPH z provize   21 %': 'Commission_VAT_21',
    'Provize   včetně DPH, SK bez DPH': 'Total_Commission_VAT_Incl',
    'Provize standardní vratka %': 'Standard_Refund_Commission_Pct',
    'Minimální provize': 'Min_Commission',
    'Kontrola': 'Check_Status',
    'Spravne neto': 'Correct_Net_Amount',
    'Spravuje PRA/TŘA': 'Managed_By',
    'Zdroj_soubor': 'Source_File',
    'DPH': 'VAT_Total',
    'Kontrola (správná hodnota = 0,00)': 'Check_Balance',
    'Identifikace dodavatele': 'Supplier_Raw_ID',  # Pomocný název pro anonymizaci
    'Klient': 'Client_Raw_Name',                  # Pomocný název pro mapping
    'Ochodník': 'Salesperson_Raw_Name'             # Pomocný název pro mapping
}

# Aplikace přejmenování a smazání sloupce s překlepem
df_doklady = df_doklady.rename(columns=rename_map)
df_doklady = df_doklady.drop(columns=['Vratka standartní / předplacená'], errors='ignore')

# 3. Maskování a přejmenování dodavatele (Anonymizace)
moje_dic = "CZ27105075" 
conditions = [
    (df_doklady['Supplier_Raw_ID'].astype(str) == moje_dic),
    (df_doklady['Supplier_Raw_ID'].astype(str).str.startswith('P_')),
    (df_doklady['Supplier_Raw_ID'].notna())
]
choices = ["INTERNAL_COMPANY", "RECEIPT_EXTERNAL_SUPPLIER", "EXTERNAL_SUPPLIER"]
df_doklady['Supplier_ID'] = np.select(conditions, choices, default="UNKNOWN")

# 4. Napojení Company_ID
df_doklady['Client_Norm'] = df_doklady['Client_Raw_Name'].astype(str).str.strip().str.upper()
df_doklady = pd.merge(df_doklady, map_firmy, left_on='Client_Norm', right_on='Puvodni_Jmeno', how='left')
df_doklady = df_doklady.rename(columns={'Firma_ID': 'Company_ID'})

# 5. Napojení Salesperson_ID
df_doklady['Salesperson_Str'] = df_doklady['Salesperson_Raw_Name'].astype(str)
df_doklady = pd.merge(df_doklady, map_obchodnici, left_on='Salesperson_Str', right_on='Puvodni_Jmeno_Obchodnik', how='left')
df_doklady = df_doklady.rename(columns={'Obchodnik_ID': 'Salesperson_ID'})

# 6. Odstranění původních a pomocných sloupců
to_drop = [
    'Client_Raw_Name', 'Client_Norm', 'Puvodni_Jmeno', 
    'Salesperson_Raw_Name', 'Salesperson_Str', 'Puvodni_Jmeno_Obchodnik',
    'Supplier_Raw_ID'
]
df_final = df_doklady.drop(columns=to_drop)

# Uložení finálního datasetu
df_final.to_csv("anonym_docs_en.csv", index=False)
print("Hotovo! Dataset má nyní tyto sloupce:", df_final.columns.tolist())