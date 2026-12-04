class Inventory():
    def __init__(self, stored: dict[str, int] | None = None) -> None:
        """
        >>>
        """
        self._storage = {}
        if stored:
            self._storage.update(stored)
    