# Subreddit Trend Scraper: Reddit Market Research Sketch

A Python sketch of community trend research: fetch top submissions from a subreddit through the official Reddit API, ask a language model for product trends, and write a CSV report. The shape is real. The default evidence is not.

Write-up with honest limits: https://muhammadrauf.com/subreddit-trend-scraper-reddit-market-research/

## Honest scope first

This is an educational pipeline sketch, not a buying signal. Read this before using it for product decisions.

- Without Reddit credentials, the fetcher returns ninety invented posts: nine titles repeated ten times, sixty of them mentioning Chelsea boots, whatever subreddit or limit was requested. The mock warning prints to the terminal only and never reaches the CSV report.
- Without a model key, the analyser returns one fixed trend, Chelsea Boots with frequency score eight, whatever the posts say. Construction happens before the key check, so a clean machine with no key can raise before that branch.
- The real fetch keeps only title plus body text from top submissions of the past month. Comments, score, comment count, date, author, flair, and post address are discarded, so quotes cannot be traced and posts cannot be deduplicated or weighted.
- Top of the month is what already won, not what is emerging. There is no recent window, rising signal, or repeated question detection.
- The frequency score is a model impression from a sample truncated at ten thousand characters. Nothing is counted and there is no denominator.
- Example quotes are returned by the model and never verified verbatim against fetched posts. Community text rides into the prompt with no separation from analyst instructions.
- Rate limit retries can append the same posts twice, partial fetches return as if complete, model errors read as no trends, and there is no failure exit code.
- The CSV filename is built from the unsanitised subreddit argument, overwritten every run, with no date, subreddit, sample size, or model metadata. Trend change over time cannot be measured.
- The old README contained key shaped values in its setup example, removed here. If any were real, revoke and rotate them, because history keeps them.
- Requirements are unpinned and the test runner is missing from them. The limit flag is unvalidated. The model name is hardcoded with no timeout, retry, or cost cap.

## What is in the code

- Reddit fetcher: PRAW top submissions, or invented mock posts without credentials.
- Trend analyser: model or fixed mock trend list with scores and quotes.
- Report writer: command line entry point, printed table, CSV export.

## Installation

```bash
git clone https://github.com/muhammadrauf786/Subreddit-Trend-Scraper.git
cd Subreddit-Trend-Scraper
pip install -r requirements.txt
python -m src.report_writer --subreddit malefashionadvice --limit 100
```

## Configuration

Environment variable names referenced by the code:

- `REDDIT_CLIENT_ID`
- `REDDIT_CLIENT_SECRET`
- `REDDIT_USER_AGENT`
- `OPENAI_API_KEY`

Use placeholders only in documentation, never a real secret or key. Post text leaves your machine in the model request when a key is set.

## Testing

One test covers the no key mock path. No test covers mock labelling, retry duplication, quote verification, invalid limits, or missing credentials, and the test runner is missing from requirements.

Reddit, dependencies, and the model were not run in the 27 December 2026 check. This README is based on a static trace of the committed source.

## Build order

1. Mock data labelled inside every output file, or removed from the default path.
2. Post context kept: address, date, score, comment count, flair, plus comments where buying intent appears.
3. Emergence sampling: recent windows and rising posts, with the sampling rule recorded in the report.
4. Counted frequencies with denominators first, model explanation second, quotes verified verbatim and linked.
5. Dated comparable reports that never overwrite, metadata in every row, sanitised filename, formula escaping.
6. Honest failures: retry deduplication, partial fetch reporting, failure exit codes, pinned requirements with test runner.

## Disclaimer

Use the official Reddit API within its terms and rate limits, with honest identification. Community posts are people's words: quote sparingly, attribute by link, and never present invented or unverified text as community evidence.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Mock posts must never be presented as community evidence, and no trend ships without counts, denominator, and verified quotes.

## License

MIT, see [LICENSE](LICENSE).
