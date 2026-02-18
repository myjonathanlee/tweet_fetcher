import requests
import sys
import os
from dotenv import load_dotenv

load_dotenv()  # Load variables from .env file

def search_tweets(keyword, bearer_token, count=10):
    url = "https://api.twitter.com/2/tweets/search/recent"
    headers = {"Authorization": f"Bearer {bearer_token}"}
    params = {
        "query": keyword,
        "max_results": count,
        "tweet.fields": "text,created_at"  # Fetch text and timestamp
    }
    response = requests.get(url, headers=headers, params=params)
    if response.status_code == 200:
        return response.json().get('data', [])
    else:
        print(f"Error: {response.status_code} - {response.text}")
        return []

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 tweet_fetcher.py <keyword>")
        sys.exit(1)
    
    keyword = sys.argv[1]
    bearer_token = os.getenv('TWITTER_BEARER_TOKEN')
    if not bearer_token:
        print("Error: TWITTER_BEARER_TOKEN not set in environment or .env file.")
        sys.exit(1)

    tweets = search_tweets(keyword, bearer_token)
    
    if tweets:
        with open("latest_tweets.txt", "w") as file:
            for tweet in tweets:
                file.write(f"Tweet: {tweet['text']}\n")
                file.write(f"Created at: {tweet['created_at']}\n")
                file.write("-" * 80 + "\n")
        print(f"Saved {len(tweets)} tweets to latest_tweets.txt")
    else:
        print("No tweets found or API error.")