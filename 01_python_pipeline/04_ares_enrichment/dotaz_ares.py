import pandas as pd
import requests
import time

# 1. NASTAVENÍ A NAČTENÍ DAT 📂
input_file = 'mapping_table_v2.csv'
output_file = 'company_ares_data.csv'

# Načtení tvé tabulky (sloupce Firma_ID a Puvodni_Jmeno)
df_mapping = pd.read_csv(input_file)

def ziskej_data_z_aresu(nazev):
    """Dotáže se Aresu na PSČ a kategorii velikosti podle názvu."""
    url = "https://ares.gov.cz/ekonomicke-subjekty-v-be/rest/ekonomicke-subjekty/vyhledat"
    payload = {
        "obchodniJmeno": nazev, 
        "pocet": 1  # Bereme nejlepší shodu
    }
    
    try:
        # Timeout 10s pro případ, že by ARES neodpovídal
        response = requests.post(url, json=payload, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        if data.get('pocetCelkem', 0) > 0:
            subjekt = data['ekonomickeSubjekty'][0]
            return {
                'PSC': subjekt.get('sidlo', {}).get('psc'),
                'Velikost_Kod': subjekt.get('kategoriePocetZamestnancu')
            }
    except Exception as e:
        # V případě chyby (např. výpadek sítě) vypíšeme varování
        return None
    return None

# 2. PROCES VYHLEDÁVÁNÍ 🕵️‍♀️
results = []
print(f"Začínám zpracovávat {len(df_mapping)} firem přes ARES API... 🚀")

for index, row in df_mapping.iterrows():
    cid = row['Firma_ID']
    nazev = row['Puvodni_Jmeno']
    
    ares_data = ziskej_data_z_aresu(nazev)
    
    if ares_data:
        results.append({
            'Company_ID': cid,
            'PSC': ares_data['PSC'],
            'Velikost_Kod': ares_data['Velikost_Kod']
        })
    else:
        # Pokud nic nenajde, zapíšeme aspoň ID s prázdnými hodnotami
        results.append({
            'Company_ID': cid,
            'PSC': None,
            'Velikost_Kod': None
        })
    
    # Průběžné info o pokroku
    if (index + 1) % 10 == 0:
        print(f"✅ Zpracováno {index + 1}/{len(df_mapping)} firem...")
    
    # Důležitá pauza 0.5s, abychom nebyli zablokováni 🛡️
    time.sleep(0.5)

# 3. ULOŽENÍ VÝSLEDKŮ 💾
df_results = pd.DataFrame(results)
df_results.to_csv(output_file, index=False)

print(f"\nHotovo! 🎉 Obohacená data jsou v souboru: {output_file}")