# Subreddit Trend Scraper

An API Integration and NLP pipeline that authenticates with Reddit, scrapes top posts from a niche community, and uses AI to statistically identify emerging product trends.

## Features
- **PRAW Authentication:** Avoids aggressive IP bans by using official OAuth Reddit APIs.
- **Rate-Limit Resilience:** Implements exponential backoff if HTTP 429 (Too Many Requests) is hit.
- **AI Pattern Recognition:** Sends batched text to an LLM to identify recurring trends and extract example quotes.
- **CSV Reporting:** Outputs a clean Pandas DataFrame for e-commerce trend spotting.

## Setup & Installation
1. Ensure Python 3.9+ is installed.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Set your environment variables in `.env`:
   ```text
   OPENAI_API_KEY=sk-...
   REDDIT_CLIENT_ID=...
   REDDIT_CLIENT_SECRET=...
   ```

## Usage
Run the pipeline via CLI:
```bash
python -m src.report_writer --subreddit malefashionadvice --limit 100
```

> **White-Hat Educational Disclaimer:** This tool is for educational purposes. Always use official APIs ethically and adhere strictly to their rate limits and terms of service.
