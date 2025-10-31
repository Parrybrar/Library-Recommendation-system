import json
from pathlib import Path
from typing import Dict, List, Set


DATA_DIR = Path("data")
BOOKS_PATH = DATA_DIR / "books.json"
HISTORY_PATH = Path("user_history.json")


def load_books() -> List[Dict[str, object]]:
	with BOOKS_PATH.open("r", encoding="utf-8") as f:
		return json.load(f)


def load_history() -> Set[int]:
	if not HISTORY_PATH.exists():
		return set()
	try:
		with HISTORY_PATH.open("r", encoding="utf-8") as f:
			data = json.load(f)
		return set(int(x) for x in data.get("picked_book_ids", []))
	except json.JSONDecodeError:
		return set()


def save_history(picked_book_ids: Set[int]) -> None:
	payload = {"picked_book_ids": sorted(int(x) for x in picked_book_ids)}
	with HISTORY_PATH.open("w", encoding="utf-8") as f:
		json.dump(payload, f, indent=2)
