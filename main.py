from datetime import datetime, timedelta
from github_api import get_github_data
from tiobe_scraper import get_tiobe_index
from plots import analyze_and_plot

def main():
    
    today = datetime.now()
    month_ago = today - timedelta(days=30)

    end_date_str = today.strftime("%Y-%m-%d")
    start_date_str = month_ago.strftime("%Y-%m-%d")

    github_stats = get_github_data(
        start_date=start_date_str, 
        end_date=end_date_str, 
        max_repos=800
    )
    
    tiobe_stats = get_tiobe_index()
    
    if not github_stats.empty and not tiobe_stats.empty:
        analyze_and_plot(github_stats, tiobe_stats)

if __name__ == "__main__":
    main()