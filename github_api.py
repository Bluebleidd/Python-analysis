import requests
import pandas as pd
from config import GITHUB_HEADERS, GITHUB_API_URL

def get_github_data(start_date, end_date, max_repos):

    print(f"[GitHub] downloading data (from {start_date} to {end_date})...")
    
    query = f"created:{start_date}..{end_date}"
    url = GITHUB_API_URL
    
    languages = []
    page = 1
    per_page = 100
    
    while len(languages) < max_repos:
        params = {
            "q": query,
            "sort": "stars",
            "order": "desc",
            "per_page": per_page,
            "page": page
        }
        
        response = requests.get(url, headers=GITHUB_HEADERS, params=params)
        
        if response.status_code != 200:
            print(f"API GitHub ERROR: {response.status_code}")

            
        data = response.json()
        items = data.get("items", [])
        
        if not items:
            break
            
        for item in items:
            lang = item.get("language")
            if lang:
                languages.append(lang)
        
        print(f"    ... {len(languages)} repos")
        page += 1

    df = pd.DataFrame(languages, columns=["Language"])
    counts = df["Language"].value_counts(normalize=True) * 100
    return counts.head(10)