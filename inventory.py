class Inventory():
    def __init__(self, stored: dict[str, int] | None = None) -> None:
        """
        >>> inv = Inventory({'apples': 8})
        """
        self._storage = {}
        if stored:
            self._storage.update(stored)
    