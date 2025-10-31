import sys
from typing import List, Dict

from storage import load_books, load_history, save_history
from recommendation import recommend_books


def print_book(book: Dict[str, object]) -> None:
	genres = ", ".join(book.get("genres", []))
	print(f"[{book.get('id')}] {book.get('title')} — {book.get('author')} ({genres})")


def list_books(books: List[Dict[str, object]], genre_filter: str | None = None) -> None:
	count = 0
	for book in books:
		genres = [str(g).lower() for g in book.get("genres", [])]
		if genre_filter and genre_filter.lower() not in genres:
			continue
		print_book(book)
		count += 1
	if count == 0:
		if genre_filter:
			print(f"No books found for genre: {genre_filter}")
		else:
			print("No books found.")


def print_help() -> None:
	print("Commands:")
	print("  list                - List all books")
	print("  list <genre>        - List books filtered by genre")
	print("  pick <book_id>      - Select a book by its ID")
	print("  reco [k]            - Show top-K recommendations (default 5)")
	print("  history             - Show picked books")
	print("  reset               - Clear your selection history")
	print("  help                - Show this help message")
	print("  exit                - Quit the app")


def main() -> None:
	books = load_books()
	book_id_to_book = {int(b.get("id", -1)): b for b in books}
	picked = load_history()

	print("Library Recommendation System")
	print("Type 'help' for commands.\n")

	while True:
		try:
			line = input("> ").strip()
		except (EOFError, KeyboardInterrupt):
			print("\nExiting.")
			break

		if not line:
			continue

		parts = line.split()
		cmd = parts[0].lower()
		args = parts[1:]

		if cmd == "help":
			print_help()

		elif cmd == "list":
			genre = args[0] if args else None
			list_books(books, genre)

		elif cmd == "pick":
			if not args:
				print("Usage: pick <book_id>")
				continue
			try:
				book_id = int(args[0])
			except ValueError:
				print("Invalid book id")
				continue
			if book_id not in book_id_to_book:
				print("Book not found")
				continue
			if book_id in picked:
				print("Already picked")
				continue
			picked.add(book_id)
			save_history(picked)
			print("Saved.")

		elif cmd == "reco":
			k = 5
			if args:
				try:
					k = max(1, int(args[0]))
				except ValueError:
					print("Invalid K; using default 5")
					k = 5
			recs = recommend_books(books, picked, top_k=k)
			if not recs:
				print("No recommendations available. Try picking a few books first.")
				continue
			for book, score in recs:
				print_book(book)
				print(f"  score={score:.3f}")

		elif cmd == "history":
			if not picked:
				print("No picks yet.")
				continue
			for b_id in sorted(picked):
				print_book(book_id_to_book[b_id])

		elif cmd == "reset":
			picked.clear()
			save_history(picked)
			print("History cleared.")

		elif cmd == "exit":
			print("Goodbye.")
			break

		else:
			print("Unknown command. Type 'help' for a list of commands.")


if __name__ == "__main__":
	main()
