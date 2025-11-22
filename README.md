# Quote Scraper - quotes.toscrape.com

A simple and respectful web scraper that extracts famous quotes, their authors, and tags from the practice website [http://quotes.toscrape.com](http://quotes.toscrape.com).

This site is specifically designed for learning web scraping — so no worries about terms of service!

## Features

- Scrapes the first N pages (default: 10 pages = ~100 quotes)
- Extracts quote text, author, and all associated tags
- Saves results to a clean `quotes.csv` file
- Includes polite delay (`1 second` between requests)
- Uses only standard, reliable libraries

## Output Example (`quotes.csv`)

```csv
text,author,tags
“The world as we have created it is a process of our thinking. It cannot be changed without changing our thinking.”,Albert Einstein,change,deep-thoughts,thinking,world
“It is our choices, Harry, that show what we truly are, far more than our abilities.”,J.K. Rowling,abilities,choices
“There are only two ways to live your life. One is as though nothing is a miracle. The other is as though everything is a miracle.”,Albert Einstein,inspirational,life,live,miracle,miracles