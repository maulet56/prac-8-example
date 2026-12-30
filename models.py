class Note:
    def __init__(self, title: str, text: str, tags=None):
        if not title or not title.strip():
            raise ValueError("title бос болмауы керек")
        self._title = title.strip()
        self._text = text
        self._tags = tags or []

    def word_count(self) -> int:
        return len(self._text.split())

    def __str__(self) -> str:
        return f"{self._title}: {self._text}"
"""Note класы."""
