# Lab 3 — Flask word-frequency app

A minimal Flask app: upload a `.txt` file and it reports the most frequent
word in it. Variant 3 of the assignment.

## Run

```bash
pip install flask
python main.py
```

Then open <http://127.0.0.1:5000>, choose a text file and submit.

Uploaded files are stored in `upload/`; `upload/1.txt` is a sample.

## Files

- `main.py` — the route handler (`find_word`)
- `templates/index.html` — upload form and result output
