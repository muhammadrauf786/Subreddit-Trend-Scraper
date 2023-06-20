import pandas as pd
import argparse
from src.reddit_fetcher import RedditFetcher
from src.trend_ai import TrendAnalyzer

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--subreddit", type=str, default="malefashionadvice")
    parser.add_argument("--limit", type=int, default=100)
    args = parser.parse_args()

    fetcher = RedditFetcher()
    posts = fetcher.get_top_posts(args.subreddit, limit=args.limit)
    
    if not posts:
        print("No posts fetched.")
        return
        
    print(f"Fetched {len(posts)} posts. Analyzing trends...")
    analyzer = TrendAnalyzer()
    
    trends = analyzer.analyze_trends(posts)
    
    if trends:
        df = pd.DataFrame(trends)
        output_file = f"r_{args.subreddit}_trends.csv"
        df.to_csv(output_file, index=False)
        print("\n--- Top Trends Identified ---")
        print(df.to_string())
        print(f"\nSaved report to {output_file}")
    else:
        print("No trends identified.")

if __name__ == "__main__":
    main()
