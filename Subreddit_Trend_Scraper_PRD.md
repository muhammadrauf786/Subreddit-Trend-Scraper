# Product Requirements Document (PRD)

**Project Title:** Subreddit Trend Scraper
**Category:** Python - Advanced Scrapers & Automation
**Target Audience:** Dropshippers, Marketers.

## 1. Executive Summary & Objective
Finding the next viral product requires analyzing niche communities. The "Subreddit Trend Scraper" uses the Reddit API to scrape the top 100 posts from a specific subreddit (e.g., `r/malefashionadvice`). It uses AI to identify emerging trends, brands, or recurring product complaints, exporting a "Trend Report" to CSV.

## 2. Core Features & Capabilities
- **Reddit PRAW Integration:** Authenticates via the official Reddit API to avoid IP bans associated with web scraping.
- **Trend Identification:** The LLM receives the text of the top 100 posts and is prompted to identify statistically significant patterns (e.g., "7 posts mention Chelsea Boots").
- **CSV Export:** Outputs a structured Pandas dataframe detailing the Trend, Frequency, and Example Quotes.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Paradigm:** API Integration & NLP.
- **Dependencies:** `praw`, `pandas`, `openai`, `python-dotenv`.

### 3.1 Required Directory Structure
```text
Subreddit_Trend_Scraper/
├── Subreddit_Trend_Scraper_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   ├── __init__.py
│   ├── reddit_fetcher.py
│   ├── trend_ai.py
│   └── report_writer.py
└── tests/
    ├── __init__.py
    └── test_scraper.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** "Market Research" style.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Start Subreddit Trend Scraper`.
  - **Commit 2:** Message: `Integrate PRAW for authenticated Reddit API access`.
  - **Commit 3:** Message: `Add LLM trend identification and Pandas CSV export`.

## 5. Security & Edge Cases
- **API Rate Limits:** PRAW handles basic rate limiting, but fetching comments for 100 posts can still hit thresholds. The script must implement exponential backoff if a 429 Too Many Requests status is returned.
