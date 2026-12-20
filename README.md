# G2 Product and Review Collection

A Python project for discovering product links from G2 categories and storing product, category, and review records in SQLite.

## Collection flow

[main.py](main.py) reads child category URLs from `category.json` and prompts for a thread ID. The ID identifies the saved progress record. [files.py](files.py) manages category and progress data, while [browser.py](browser.py) processes category pages and records failed pages in `notDone.txt`.

[db/db.py](db/db.py) provides SQLite operations for products, categories, their relationships, and reviews. [db/utils.py](db/utils.py) includes database merging utilities. Starting link discovery alone does not populate every review table.

## Local checks

- Review [requirements.txt](requirements.txt) and the Playwright browser setup in `browser_base.py`. Use a fresh, authorized browser session and keep session data out of Git.
- Work on copies of `category.json` and `progress.json`. Check that each saved category still appears in the input list before resuming.
- Use one permitted category for a trial. Compare the discovered URLs with that page and inspect the failure log.

The main loop repeats continuously. Stop the process after the trial and inspect its checkpoint before starting another worker.

## Reconcile category counts

Before resuming, compare the saved thread ID with the last category in the output. A product can belong to multiple categories. Count distinct product URLs and category associations separately so a valid second association is not discarded as a duplicate.

---

**Topics** · [python](https://github.com/topics/python) · [playwright](https://github.com/topics/playwright) · [sqlite](https://github.com/topics/sqlite) · [data-engineering](https://github.com/topics/data-engineering) · [web-scraping](https://github.com/topics/web-scraping)
