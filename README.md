# Wine-Searcher

Wine listing aggregator.

## What this is

Python scraper that collects structured data from **Wine-Searcher**. Pages are fetched, parsed, and written to a JSON/CSV dataset.

## Script

- `winesearcher.py` — entry point.

Run:

```bash
python winesearcher.py
```

You may need to `pip install` the libraries the script imports (requests / httpx / playwright / selenium / pandas / beautifulsoup4 — see the top of the script).

## Data

- `wine_searcher_links0.1.csv` — scraped output (~1.5 MB).

## Status

Personal scraping project. Code is provided as-is.

## Notes

- This project was written for educational purposes.
- Respect the target site's `robots.txt` and terms of service before re-running.
