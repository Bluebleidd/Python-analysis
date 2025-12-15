import requests
import pandas as pd
from bs4 import BeautifulSoup
from config import TIOBE_URL

def get_tiobe_index():
    print("[TIOBE] downloading data...")
    url = TIOBE_URL
    
    try:
        response = requests.get(url)
        soup = BeautifulSoup(response.text, "html.parser")
        
        table = soup.find("table", {"id": "top20"})
        if not table:
            print("TIOBE table not found")
            return pd.Series()

        tiobe_data = {}
        rows = table.find("tbody").find_all("tr")
        
        for row in rows:
            cols = row.find_all("td")
            if len(cols) >= 5:
                name = cols[4].text.strip()
                rating = cols[5].text.strip().replace("%", "")
                tiobe_data[name] = float(rating)
                
        return pd.Series(tiobe_data)
        
    except Exception as e:
        print(f"TIOBE scraping ERROR: {e}")
        return pd.Series()