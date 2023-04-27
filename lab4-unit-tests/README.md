# Lab 4 — Unit tests for the word-frequency app

Assignment: write unit tests for the application from lab 3. The app code is
duplicated here so the directory is runnable on its own.

## Run

```bash
pip install flask
python -m unittest test.py -v
```

Four tests cover the happy path and the upload route:

- `test_home` — the index page returns 200
- `test_form` and `test_txt_file` — the upload form is rendered
- `test_file` — posting a file returns the most frequent word
  (`Самое часто встречаемое слово "3"` for the bundled `1.txt`)

## Files

- `main.py` — the application under test (same as lab 3)
- `test.py` — the test suite
- `1.txt` — the fixture used by `test_file`
