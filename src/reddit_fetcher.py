import os
import time
import praw
from prawcore.exceptions import TooManyRequests
from dotenv import load_dotenv

load_dotenv()

class RedditFetcher:
    def __init__(self):
        client_id = os.getenv("REDDIT_CLIENT_ID")
        client_secret = os.getenv("REDDIT_CLIENT_SECRET")
        user_agent = os.getenv("REDDIT_USER_AGENT", "TrendScraper/1.0")
        
        self.mock_mode = not (client_id and client_secret)
        
        if not self.mock_mode:
            self.reddit = praw.Reddit(
                client_id=client_id,
                client_secret=client_secret,
                user_agent=user_agent
            )
        else:
            print("Warning: Reddit credentials missing. Running in mock mode.")

    def get_top_posts(self, subreddit_name, limit=100):
        if self.mock_mode:
            return [
                "Does anyone know where to buy good Chelsea Boots?",
                "Chelsea boots are trending this fall, any recommendations?",
                "My experience with Dr. Martens vs Blundstones.",
                "Best affordable Chelsea Boots?",
                "Denim jackets are coming back in style",
                "Fit check: Chelsea boots and skinny jeans.",
                "Another post about Chelsea boots.",
                "I hate the new oversized shirt trend.",
                "Review of Thursday Boot Co Chelsea Boots."
            ] * 10

        print(f"Fetching top {limit} posts from r/{subreddit_name}...")
        posts = []
        retries = 3
        backoff = 2
        
        for attempt in range(retries):
            try:
                subreddit = self.reddit.subreddit(subreddit_name)
                for submission in subreddit.top(time_filter="month", limit=limit):
                    posts.append(submission.title + " " + submission.selftext)
                break
            except TooManyRequests as e:
                print(f"Rate limited: 429 Too Many Requests. Retrying in {backoff} seconds...")
                time.sleep(backoff)
                backoff *= 2
            except Exception as e:
                print(f"PRAW Error: {e}")
                break
                
        return posts
