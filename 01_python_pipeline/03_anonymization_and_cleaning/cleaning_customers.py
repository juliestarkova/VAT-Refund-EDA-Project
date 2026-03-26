import pandas as pd
import numpy as np
import glob
import os
import re

# 1. SALESPERSON MAPPING DICTIONARY 🤝
# Reusing the standardization logic from previous steps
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

# 2. SETUP PATHS 🔍
folder_path = 'github'
input_file = os.path.join(folder_path, 'anonym_customers_en.csv')
df = pd.read_csv(input_file)

# 3. SALESPERSON STANDARDIZATION & FILL 👤
# First map existing IDs
df['Salesperson_ID'] = df['Salesperson_ID'].map(salesperson_mapping)
# Then fill remaining empty spots with 'OB_001' as requested
df['Salesperson_ID'] = df['Salesperson_ID'].fillna('OB_001')

# 4. REFUND_PERIOD CLEANING 📅
def clean_refund_period(val):
    if pd.isna(val) or val == 'Q': 
        return None
    s = str(val).strip().lower()
    # Special cases handling
    if 'od 1.1.2019, pl 2018' in s: return '2019-01-01'
    if 'od 2.q 2025' in s: return '2025-04-01' # Start of Q2
    
    # Standard date extraction (removing 'od ' and non-date text)
    s = s.replace('od ', '').strip()
    try:
        # Converting Czech date format D.M.YYYY to standard ISO
        return pd.to_datetime(s, dayfirst=True, errors='coerce').date()
    except:
        return None

df['Refund_Period'] = df['Refund_Period'].apply(clean_refund_period)
df['Signature_Date'] = pd.to_datetime(df['Signature_Date'], errors='coerce').dt.date

# 5. MIN_COMMISSION (INTEGER) 🔢
# Handle strings like "60/0 pro V bonusy" -> "60"
df['Min_Commission'] = df['Min_Commission'].astype(str).str.split('/').str[0]
df['Min_Commission'] = pd.to_numeric(df['Min_Commission'].str.extract('(\d+)', expand=False), errors='coerce').astype('Int64')

# 6. STANDARD_COMMISSION_PERCENTAGE (FLOAT & NOTES) 📊
note_col = '% stand.provize nebo u ZIBIL/Tax zákazníků % pro V-bonusy'
df[note_col] = df[note_col].fillna('').astype(str)

def process_commission(row):
    val = str(row['Standard_Commission_Percentage'])
    if val == 'nan': return None
    
    # If it's a plain number (e.g., "0.05"), just return it as float
    try:
        return float(val)
    except ValueError:
        # If it's text (e.g., "5%, min. 60€"), move it to notes and try to extract decimal
        row[note_col] = (row[note_col] + " | " + val).strip(' |')
        # Try to find first percentage or number in string
        match = re.search(r'(\d+)\s*%', val)
        if match:
            return float(match.group(1)) / 100
        return None

df['Standard_Commission_Percentage'] = df.apply(process_commission, axis=1)

# 7. SAVE CLEANED DATA 💾
output_path = os.path.join(folder_path, 'cleaned_customers.csv')
df.to_csv(output_path, index=False, encoding='utf-8')

print(f"Hotovo! Soubor '{output_path}' byl vyčištěn a připraven pro databázi.")