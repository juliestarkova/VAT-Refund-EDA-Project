import pandas as pd
import numpy as np
import glob
import os

# 1. SALESPERSON MAPPING DICTIONARY 🗺️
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

# 2. COMPANY TO SALESPERSON FILL (BACKFILL) 🏗️
company_to_sales_fill = {
    'F_0141': 'OB_008',
    'F_0281': 'OB_001',
    'F_0456': 'OB_011',
    'F_0110': 'OB_004',
    'F_0276': 'OB_011',
    'F_0275': 'OB_011',
    'F_0028': 'OB_012'
}

# 3. SETUP PATHS AND FIND FILE 🔍
folder_path = 'github'
file_pattern = os.path.join(folder_path, 'anonym_docs*.csv')
files = glob.glob(file_pattern)

if not files:
    print(f"No files found matching pattern: {file_pattern}")
else:
    input_file = files[0]
    print(f"Processing file: {input_file}")
    
    # LOAD DATA 📥
    df = pd.read_csv(input_file)

    # 4. SALESPERSON TRANSFORMATION 🤝
    # Step A: Apply mapping (standardize)
    df['Salesperson_ID'] = df['Salesperson_ID'].map(salesperson_mapping)
    
    # Step B: Backfill missing IDs using Company_ID map
    # fillna acts only where Salesperson_ID is NaN (null)
    df['Salesperson_ID'] = df['Salesperson_ID'].fillna(df['Company_ID'].map(company_to_sales_fill))

    # 5. DATA CLEANING & FILTERING 🧹
    df = df[df['Invoice_Date'] != 'ZAČERNĚNO'].copy()

    # 6. RENAME COLUMNS 🏷️
    df = df.rename(columns={'Provize předplatba   %': 'Prepayment_Commission_Pct'})

    # 7. TEXT TRANSFORMATIONS ✍️
    df['Source_File'] = df['Source_File'].astype(str).str[:4]

    # 8. DATE PROCESSING 📅
    date_cols = ['External_Docs_Received', 'Invoice_Date', 'Tax_Office_Return_Date', 'Prepayment_Date']
    temp_dates = pd.to_datetime(df['Application_Submission_Date'], errors='coerce')
    df['Application_Submission_Note'] = np.where(
        temp_dates.isna() & df['Application_Submission_Date'].notna(),
        df['Application_Submission_Date'],
        None
    )
    for col in date_cols + ['Application_Submission_Date']:
        source = df[col] if col != 'Application_Submission_Date' else temp_dates
        df[col] = pd.to_datetime(source, errors='coerce').dt.date

    # 9. NUMERIC CONVERSION (FLOATS) 🔢
    float_cols = [
        'Tax_Rate_Base', 'Tax_Base_Amount', 'VAT_Amount_Base', 'Total_Amount_Currency',
        'Prepayment_Commission_Pct', 'Prepaid_VAT_Net_Commission', 'Contract_Commission_Pct',
        'Commission_VAT_21', 'Total_Commission_VAT_Incl', 'Standard_Refund_Commission_Pct',
        'Min_Commission', 'Check_Status', 'Correct_Net_Amount', 'VAT_Total', 'Check_Balance'
    ]
    for col in float_cols:
        df[col] = pd.to_numeric(df[col], errors='coerce')

    # 10. INTEGER CONVERSION 🔢
    int_cols = ['Advance_Notice_VS', 'Assignment_Number']
    for col in int_cols:
        df[col] = pd.to_numeric(df[col], errors='coerce').astype('Int64')

    # 11. SAVE CLEANED DATA 💾
    output_filename = 'cleaned_docs.csv'
    output_path = os.path.join(folder_path, output_filename)
    df.to_csv(output_path, index=False, encoding='utf-8')

    print(f"Success! Cleaned file with mapped salespersons saved to: {output_path}")