# Wiki

## About

This project is a Wikipedia-like online encyclopedia built with Django. Users can view, search, create, and edit encyclopedia entries, which are stored as Markdown files and rendered as HTML.

This was built as Project 1 for Harvard's CS50W (Web Programming with Python and JavaScript).

## Features

- **Entry Page**: Visiting `/wiki/TITLE` displays the contents of that encyclopedia entry, converted from Markdown to HTML. If no entry with that title exists, an error page is shown instead.
- **Index Page**: The homepage lists all encyclopedia entries, each linking directly to its own entry page.
- **Search**: The sidebar search box redirects to the matching entry on an exact title match, or shows a list of entries that contain the search term on a partial match.
- **New Page**: Users can create a new encyclopedia entry by providing a title and Markdown content. If an entry with that title already exists, an error is shown instead of overwriting it.
- **Edit Page**: Users can edit the Markdown content of an existing entry from its entry page.
- **Random Page**: Takes the user to a randomly selected encyclopedia entry.

## File Structure

- `encyclopedia/views.py`: contains all view functions (index, entry, search, new_page, edit, random_page)
- `encyclopedia/urls.py`: maps each URL route to its view function
- `encyclopedia/util.py`: provided helper functions for listing, saving, and retrieving entries (unmodified)
- `encyclopedia/templates/encyclopedia/`: all HTML templates, extending a shared `layout.html`
- `encyclopedia/static/encyclopedia/styles.css`: styling for the site, including the sidebar layout

## How to Run

1. Create and activate a virtual environment:
python3 -m venv venv
source venv/bin/activate

2. Install dependencies: 
pip install django markdown2

3. Apply migrations: 
python manage.py migrate

4. Run the development server: 
python manage.py runserver

5. Visit `http://127.0.0.1:8000/` in your browser.