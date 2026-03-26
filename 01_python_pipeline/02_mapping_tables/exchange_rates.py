import pandas as pd
import requests
import io
from datetime import datetime

# Seznam měn
currencies = ['DKK', 'BGN', 'SEK', 'NOK', 'GBP', 'PLN', 'HUF', 'RON', 'CZK', 'HRK']

def get_ecb_csv(curr):
    # Pro HRK končíme 2023, pro ostatní 2025
    end_date = "2023-12-31" if curr == "HRK" else "2025-12-31"
    
    # URL pro stažení CSV přímo z ECB (M = Monthly, avg rate)
    url = f"https://data-api.ecb.europa.eu/service/data/EXR/M.{curr}.EUR.SP00.A?startPeriod=2020-01&endPeriod={end_date[:7]}&format=csvdata"
    
    response = requests.get(url)
    if response.status_code == 200:
        # Načtení CSV dat do Pandas
        df = pd.read_csv(io.StringIO(response.text))
        # ECB CSV má specifické názvy sloupců
        df = df[['CURRENCY', 'TIME_PERIOD', 'OBS_VALUE']]
        df.columns = ['currency_code', 'period', 'exchange_rate_to_eur']
        
        # Rozdělení periody (YYYY-MM) na rok a měsíc
        df['rate_year'] = df['period'].str.split('-').str[0].astype(int)
        df['rate_month'] = df['period'].str.split('-').str[1].astype(int)
        
        return df[['currency_code', 'rate_year', 'rate_month', 'exchange_rate_to_eur']]
    else:
        print(f"Nepodařilo se stáhnout data pro {curr} (Status: {response.status_code})")
        return None

def main():
    all_data = []
    for curr in currencies:
        print(f"Stahuji {curr}...")
        res = get_ecb_csv(curr)
        if res is not None:
            all_data.append(res)
            
    if all_data:
        final_df = pd.concat(all_data)
        final_df.to_csv('exchange_rates.csv', index=False)
        print("Hotovo! Soubor exchange_rates.csv je připraven.")

if __name__ == "__main__":
    main()