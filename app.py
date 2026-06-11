"""
Library Catalogue System - Backend (app.py)
============================================
A Flask web application that connects to the Open Library API
to search and display book information.
"""

import requests
from flask import Flask, render_template, request

# --- Initialize the Flask application ---
app = Flask(__name__)


# ============================================================
# PYTHON CLASSES (Object-Oriented Programming)
# ============================================================

class Book:
    """
    Represents a single Book object with details
    parsed from the Open Library API response.
    """

    def __init__(self, title, authors, publish_year, cover_id, key):
        self.title = title                  # Book title (str)
        self.authors = authors              # List of author names (list of str)
        self.publish_year = publish_year    # First publish year (int or None)
        self.cover_id = cover_id            # Open Library cover image ID (int or None)
        self.key = key                      # Open Library work key e.g. "/works/OL123W"

    @property
    def cover_url(self):
        """Returns a cover image URL, or a placeholder if no cover exists."""
        if self.cover_id:
            # Open Library cover image endpoint — 'M' = medium size
            return f"https://covers.openlibrary.org/b/id/{self.cover_id}-M.jpg"
        return None

    @property
    def open_library_url(self):
        """Returns the full URL to this book's page on Open Library."""
        if self.key:
            return f"https://openlibrary.org{self.key}"
        return "https://openlibrary.org"

    @property
    def author_display(self):
        """Returns a comma-separated string of author names."""
        if self.authors:
            return ", ".join(self.authors)
        return "Unknown Author"

    def __repr__(self):
        return f"<Book: '{self.title}' by {self.author_display}>"


class Library:
    """
    Represents the Library system. Responsible for querying
    the Open Library API and returning a list of Book objects.
    """

    # Base URL for the Open Library Search API
    SEARCH_API_URL = "https://openlibrary.org/search.json"

    def __init__(self):
        # We store the most recent search results as a list of Book objects
        self.books = []

    def search(self, query, limit=18):
        """
        Searches the Open Library API for books matching the query.

        Args:
            query (str): The search term (title, author, or ISBN).
            limit (int): Maximum number of results to return.

        Returns:
            list[Book]: A list of Book objects parsed from the API response.
        """
        self.books = []  # Reset results before each new search

        # Build the query parameters for the API request
        params = {
            "q": query,         # The user's search term
            "limit": limit,     # How many results to fetch
            "fields": "key,title,author_name,first_publish_year,cover_i"
        }

        try:
            # Make the GET request to the Open Library API
            response = requests.get(self.SEARCH_API_URL, params=params, timeout=10)
            response.raise_for_status()  # Raise an error for bad HTTP responses (4xx, 5xx)

            data = response.json()       # Parse the JSON response body
            docs = data.get("docs", [])  # 'docs' is the list of book results

            # Parse each raw document dictionary into a clean Book object
            for doc in docs:
                book = self._parse_book(doc)
                self.books.append(book)

        except requests.exceptions.Timeout:
            print("Error: The request to Open Library timed out.")
        except requests.exceptions.RequestException as e:
            print(f"Error connecting to Open Library API: {e}")

        return self.books

    def _parse_book(self, doc):
        """
        Private helper method. Parses a single raw API result dictionary
        into a Book object.

        Args:
            doc (dict): A single book document from the API response.

        Returns:
            Book: A populated Book instance.
        """
        title        = doc.get("title", "Untitled")
        authors      = doc.get("author_name", [])   # This is already a list
        publish_year = doc.get("first_publish_year") # Could be None if unknown
        cover_id     = doc.get("cover_i")            # Cover image ID (int or None)
        key          = doc.get("key", "")            # e.g. "/works/OL12345W"

        return Book(
            title=title,
            authors=authors,
            publish_year=publish_year,
            cover_id=cover_id,
            key=key
        )


# ============================================================
# FLASK ROUTES
# ============================================================

# Create a single shared Library instance for the app
library = Library()


@app.route("/", methods=["GET", "POST"])
def index():
    """
    Main route. Handles both:
    - GET: Display the homepage with an empty search bar.
    - POST: Receive the search form, query the API, pass results to the template.
    """
    books = []
    query = ""
    error = None

    if request.method == "POST":
        query = request.form.get("query", "").strip()

        if query:
            books = library.search(query)
            if not books:
                error = f"No books found for \"{query}\". Try a different search term."
        else:
            error = "Please enter a search term."

    return render_template(
        "index.html",
        books=books,
        query=query,
        error=error
    )


# ============================================================
# RUN THE APP
# ============================================================

if __name__ == "__main__":
    # debug=True enables auto-reload on code changes and shows errors in the browser
    app.run(debug=True)
