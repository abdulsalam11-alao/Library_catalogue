# 📚 The Catalogue — Library Search System

A beginner-friendly Flask web app that searches millions of books
via the free Open Library API. No database required!

---

## Project Structure

```
library_catalogue/
│
├── app.py                  ← Python backend (Flask + OOP classes)
├── requirements.txt        ← Python dependencies
├── README.md               ← This file
│
└── templates/
    └── index.html          ← HTML + CSS frontend (Jinja2 template)
```

---

## Quick Setup (3 steps)

### Step 1 — Install Python dependencies

Open your terminal inside the `library_catalogue/` folder and run:

```bash
pip install -r requirements.txt
```

This installs:
- **Flask** — the lightweight Python web framework
- **requests** — for making HTTP calls to the Open Library API

---

### Step 2 — Run the application

```bash
python app.py
```

You should see output like:
```
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

---

### Step 3 — Open in your browser

Visit: **http://127.0.0.1:5000**

Type any book title, author name, or ISBN into the search bar and press Search!

---

## How It Works (Architecture Overview)

```
User types query
      ↓
HTML form (POST /search)
      ↓
Flask route in app.py receives query
      ↓
Library.search() calls Open Library API
      ↓
Raw JSON is parsed → list of Book objects
      ↓
Book objects passed to Jinja2 HTML template
      ↓
Template renders book cards in the browser
```

---

## Key Python Concepts Used

| Concept | Where |
|---|---|
| Classes & OOP | `Book` class, `Library` class |
| Properties (`@property`) | `cover_url`, `open_library_url`, `author_display` |
| Error handling (`try/except`) | `Library.search()` method |
| HTTP requests | `requests.get()` in `Library.search()` |
| JSON parsing | `response.json()` and `doc.get(...)` |
| Flask routing | `@app.route("/")` |
| Jinja2 templating | `{{ book.title }}`, `{% for book in books %}` |

---

## Troubleshooting

**No results showing?**
- Check your internet connection (the app calls openlibrary.org)
- Try a broader search term

**`ModuleNotFoundError: No module named 'flask'`**
- Make sure you ran `pip install -r requirements.txt`
- If using Python 3, try `pip3 install -r requirements.txt`

**Port already in use?**
- Change the port: `app.run(debug=True, port=5001)`
