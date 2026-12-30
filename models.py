class Note:
    def __init__(self, title: str, text: str, tags=None):
        self._title = title
        self._text = text
        self._tags = tags or []

    def __str__(self) -> str:
        return f"{self._title}: {self._text}"
