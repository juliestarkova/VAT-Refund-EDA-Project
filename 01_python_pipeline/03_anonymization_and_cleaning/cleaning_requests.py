import pandas as pd
import numpy as np
import glob
import os
import re
import calendar
from datetime import date

# --- MAPPING SETTINGS ---
# 1. Salesperson Standardization Dictionary 🤝
salesperson_mapping = {
    'OB_001': 'OB_001',
    'OB_002': 'OB_002',
    'OB_003': 'OB_003', 'OB_004': 'OB_003',
    'OB_005': 'OB_004', 'OB_006': 'OB_004', 'OB_007': 'OB_004',
    'OB_008': 'OB_005',
    'OB_009': 'OB_006', 'OB_010': 'OB_006', 'OB_011': 'OB_006',
    'OB_012': 'OB_007',
    'OB_013': 'OB_008', 'OB_014': 'OB_008', 'OB_015': 'OB_008', 'OB_016': 'OB_008',
    'OB_017': 'OB_009',
    'OB_018': 'OB_010', 'OB_019': 'OB_010', 'OB_020': 'OB_010',
    'OB_021': 'OB_011',
    'OB_022': 'OB_012', 'OB_023': 'OB_012', 'OB_024': 'OB_012', 'OB_025': 'OB_012',
    'OB_026': 'OB_012', 'OB_027': 'OB_012', 'OB_028': 'OB_012', 'OB_029': 'OB_012',
    'OB_030': 'OB_012', 'OB_031': 'OB_012', 'OB_032': 'OB_012', 'OB_033': 'OB_012',
    'OB_034': 'OB_012', 'OB_035': 'OB_012'
}

# 2. Specific Backfill for Requests 🏗️
company_to_sales_fill = {
    'F_0296': 'OB_012',
    'F_0383': 'OB_007',
    'F_0352': 'OB_012',
    'F_0056': 'OB_008',
    'F_0188': 'OB_004',
    'F_0292': 'OB_008',
    'F_0176': 'OB_008',
    'F_0271': 'OB_006'
}

# 1. SETUP PATHS AND FIND FILE 🔍
folder_path = 'github'
file_pattern = os.path.join(folder_path, 'anonym_requests*.csv')
files = glob.glob(file_pattern)

if not files:
    print(f"No files found matching: {file_pattern}")
else:
    file_path = files[0]
    print(f"Processing: {file_path}")
    df = pd.read_csv(file_path)

    # --- SALESPERSON TRANSFORMATION ---
    # A. Map existing IDs (standardize)
    df['Salesperson_ID'] = df['Salesperson_ID'].map(salesperson_mapping)
    # B. Fill missing based on Company_ID (after mapping)
    df['Salesperson_ID'] = df['Salesperson_ID'].fillna(df['Company_ID'].map(company_to_sales_fill))

    # Prepare Commission_Note
    df['Commission_Note'] = df['Commission_Note'].fillna('').astype(str)

    # HELPER: Parse Period into Start/End dates and standardized text 🗓️
    def parse_period(period_str):
        if pd.isna(period_str): return None, None, period_str
        s = str(period_str).strip()
        
        regex_two_years = r'(\d{1,2})[-/\s]+(\d{4})\s*[-/]\s*(\d{1,2})[-/\s]+(\d{4})'
        match_a = re.search(regex_two_years, s)
        if match_a:
            m1, y1, m2, y2 = map(int, match_a.groups())
            if 1 <= m1 <= 12 and 1 <= m2 <= 12:
                start = date(y1, m1, 1)
                end = date(y2, m2, calendar.monthrange(y2, m2)[1])
                standard = f"{m1:02d} {y1} - {m2:02d} {y2}"
                return start, end, standard

        regex_one_year = r'(\d{1,2})\s*[-/]\s*(\d{1,2})\s*[-/\s]+(\d{4})'
        match_b = re.search(regex_one_year, s)
        if match_b:
            m1, m2, y = map(int, match_b.groups())
            if 1 <= m1 <= 12 and 1 <= m2 <= 12:
                start = date(y, m1, 1)
                end = date(y, m2, calendar.monthrange(y, m2)[1])
                standard = f"{m1:02d}-{m2:02d} {y}"
                return start, end, standard

        return None, None, s

    # HELPER: Clean Invoice/ID numbers (Keep only the first one) 📝
    def keep_first_id(val):
        if pd.isna(val): return None
        s = str(val).strip()
        first_part = re.split(r'[\.\s,;]', s)[0]
        cleaned = "".join(filter(str.isdigit, first_part))
        return int(cleaned) if cleaned else None

    # 2. TRANSFORM PERIOD 🗓️
    print("Normalizing periods...")
    period_results = df['Period'].apply(parse_period)
    df['Period_Start'], df['Period_End'], df['Period'] = zip(*period_results)

    # 3. TRANSFORM SOURCE_FILE 📁
    df['Source_File'] = df['Source_File'].astype(str).str[:4]

    # 4. TRANSFORM NUMERIC COLUMNS (FLOAT) 🔢
    float_cols = ['Request_Amount', 'Amount_Returned_Tax_Office', 'Client_Refund_Net', 
                  'Commission_Pct', 'Internal_Commission', 'Commission_VAT_21', 
                  'Client_Refund_Excl_VAT', 'Request_Amount_EUR']
    for col in float_cols:
        is_text = pd.to_numeric(df[col], errors='coerce').isna() & df[col].notna()
        df.loc[is_text, 'Commission_Note'] = df.loc[is_text, 'Commission_Note'] + f" | {col}: " + df.loc[is_text, col].astype(str)
        df[col] = pd.to_numeric(df[col], errors='coerce')

    # 5. TRANSFORM INTEGER COLUMNS 🔢
    int_cols = ['Request_Order_Num', 'Commission_Invoice_Num', 'Assignment_Num']
    for col in int_cols:
        df[col] = df[col].apply(keep_first_id).astype('Int64')

    # 6. TRANSFORM DATE COLUMNS 📅
    date_cols = ['Submission_Date', 'Tax_Office_Decision', 'Tax_Office_Return_Date', 
                 'Commission_Invoice_Date', 'Receipt_Confirmation_CZ', 
                 'Receipt_Confirmation_EU', 'Ext_Docs_Returned']
    for col in date_cols:
        is_not_date = pd.to_datetime(df[col], errors='coerce').isna() & df[col].notna()
        df.loc[is_not_date, 'Commission_Note'] = df.loc[is_not_date, 'Commission_Note'] + f" | {col}: " + df.loc[is_not_date, col].astype(str)
        df[col] = pd.to_datetime(df[col], errors='coerce').dt.date

    # 7. SAVE RESULTS 💾
    output_path = os.path.join(folder_path, 'cleaned_requests.csv')
    df.to_csv(output_path, index=False, encoding='utf-8')
    print(f"Success! Final cleaned requests saved to {output_path}")

    
    '''
    # Ořežeme sloupec country na poslední část (např. z '2. BE' udělá 'BE')
    df['Country'] = df['Country'].str.split().str[-1]

    # Pro jistotu zkontrolujeme, zda jsou teď všechny kódy dlouhé max 2 znaky
    print(df['Country'].unique())

    # Uložíme vyčištěný soubor
    df.to_csv('requests_final_for_sql.csv', index=False)'''