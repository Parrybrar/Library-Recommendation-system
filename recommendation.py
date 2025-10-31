from collections import Counter, defaultdict
from typing import Dict, List, Set, Tuple

Book = Dict[str, object]


def build_genre_popularity(books: List[Book]) -> Counter:
	genre_counts: Counter = Counter()
	for book in books:
		for genre in book.get("genres", []):
			genre_counts[str(genre)] += 1
	return genre_counts


def compute_user_genre_preferences(history_book_ids: Set[int], books: List[Book]) -> Counter:
	"""Compute genre weights based on user's picked book history.

	- Each pick adds +1 to each genre of that book
	- Apply slight diminishing returns per-genre
	"""
	genre_weights: Counter = Counter()
	for book in books:
		book_id = int(book.get("id", -1))
		if book_id in history_book_ids:
			for genre in book.get("genres", []):
				genre_str = str(genre)
				# Increment
				genre_weights[genre_str] += 1.0

	# Diminishing returns: weight = w^(0.9)
	for genre, weight in list(genre_weights.items()):
		genre_weights[genre] = weight ** 0.9

	return genre_weights


def score_book(
	book: Book,
	user_genre_prefs: Counter,
	genre_popularity: Counter,
	popularity_prior: float = 0.15,
) -> float:
	"""Score a book based on user preferences and a small popularity prior."""
	score = 0.0
	for genre in book.get("genres", []):
		genre_str = str(genre)
		score += float(user_genre_prefs.get(genre_str, 0.0))

	# Popularity prior scaled by how common the book's genres are
	if book.get("genres"):
		avg_pop = sum(genre_popularity.get(str(g), 0) for g in book["genres"]) / max(
			1, len(book["genres"]) 
		)
		score += popularity_prior * (avg_pop ** 0.5)

	return score


def recommend_books(
	books: List[Book],
	history_book_ids: Set[int],
	top_k: int = 5,
) -> List[Tuple[Book, float]]:
	"""Return top-k recommended books with scores, excluding already picked ones."""
	user_prefs = compute_user_genre_preferences(history_book_ids, books)
	genre_pop = build_genre_popularity(books)

	scored: List[Tuple[Book, float]] = []
	for book in books:
		book_id = int(book.get("id", -1))
		if book_id in history_book_ids:
			continue
		scored.append((book, score_book(book, user_prefs, genre_pop)))

	scored.sort(key=lambda x: x[1], reverse=True)
	return scored[:top_k]
