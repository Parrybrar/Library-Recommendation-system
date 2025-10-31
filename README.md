# Library Recommendation System

A simple Python CLI app that recommends books based on a user's genre preferences and previous selections using straightforward scoring logic.

## Features
- Track user selections in `user_history.json` (auto-created)
- Recommend books based on:
  - User genre preferences derived from past picks
  - Light popularity signal from sample data
  - Diversity via small decay on repeated genres
- Excludes already selected books from recommendations
- List books by genre, select books, view recommendations, reset history

## Requirements
- Python 3.9+
- No external dependencies

## Quick Start
```bash
# From the project root
python app.py
```

## Commands
- `list` — Show all books
- `list <genre>` — Show books filtered by genre (e.g., `list fantasy`)
- `pick <book_id>` — Mark a book as selected (e.g., `pick 12`)
- `reco [k]` — Show top-K recommendations (default 5)
- `history` — Show your selection history
- `reset` — Clear your selection history
- `help` — Show available commands
- `exit` — Quit the app

## Data
Sample books live in `data/books.json`. You can extend this file to add more titles and genres. Each book has:
```json
{
  "id": 1,
  "title": "The Name of the Wind",
  "author": "Patrick Rothfuss",
  "genres": ["fantasy"]
}
```

## Recommendation Logic (Simple)
- Compute a genre preference score from history: each pick increments the genre's weight.
- Apply a diminishing-return factor so repeated genres don’t overwhelm diversity.
- Score each candidate book by summing its genres' weights and a small popularity prior.
- Remove books already picked; sort remaining by score descending.

## Resetting
Delete `user_history.json` or run the `reset` command.

## Note
This is intentionally minimal to keep the focus on the core recommendation idea.
