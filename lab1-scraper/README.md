# Lab 1 — OmSTU department scraper

Scrapes the list of departments from the OmSTU website and writes it to
`Список кафедр.txt`, one department per line.

## Source

<https://www.omgtu.ru/general_information/the-structure/the-department-of-university.php>

## Run

```bash
pip install requests beautifulsoup4 lxml
python Start.py
```

The script prints every department as it writes it and finishes with
`Файл "Список кафедр.txt" создан`.

## Files

- `Parser.py` — the scraping logic (`parse()`)
- `Start.py` — entry point that calls `Parser.parse()`
- `Список кафедр.txt` — a sample of the produced output
