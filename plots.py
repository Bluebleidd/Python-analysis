import pandas as pd
import matplotlib.pyplot as plt

def analyze_and_plot(github_data, tiobe_data):
    
    github_data.index = github_data.index.str.lower()
    tiobe_data.index = tiobe_data.index.str.lower()

    comparison = pd.DataFrame({
        "GitHub": github_data,
        "TIOBE": tiobe_data
    }).dropna() 

    comparison = comparison.sort_values(by="GitHub", ascending=False).head(10)

    plt.figure(figsize=(12, 6))
    comparison.plot(kind="bar", width=0.8, color=['blue', 'red'], ax=plt.gca())
    
    plt.title("Popularity (Last Month): GitHub vs TIOBE Index")
    plt.ylabel("Percentage (%)")
    plt.xlabel("Programming Language")
    plt.xticks(rotation=45)
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.tight_layout()
    plt.savefig("github_vs_tiobe_popularity.png", bbox_inches='tight')
    print("Wykres został zapisany do pliku: github_vs_tiobe_popularity.png")
    plt.show()