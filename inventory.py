class Inventory():
    
    def __init__(self, stored: dict[str, int] | None = None) -> None:
        """
        >>> inv = Inventory({'apples': 8})
        >>> print(inv._storage)
        {'apples': 8}
        """
        self._storage = {}
        self.maxed = float('inf')
        if stored:
            self._storage.update(stored)
    
    def add_item(self, name: str, amount: int = 1) -> None:
        """
        >>> inv = Inventory({'apples': 8})
        >>> inv.add_item('apples', 9)
        >>> print(inv._storage)
        {'apples': 17}
        >>> inv2 = Inventory({'bananas': 8})
        >>> inv2.add_item('apples', 9)
        >>> print(inv2._storage)
        {'bananas': 8, 'apples': 9}
        """
        if name in self._storage.keys():
            for i, j in self._storage.items():
                if name == i:
                    new = j + amount
                    break
            self._storage.update({name: new})
        else:
            if len(self._storage.keys()) < self.maxed:
                self._storage.update({name: amount})
        return
    
    def remove_item(self, name: str, amount: int = 1) -> None:
        """
        >>> inv = Inventory({'apples': 8})
        >>> inv.remove_item('apples', 9)
        >>> print(inv._storage)
        {'apples': 0}
        """
        if name in self._storage.keys():
            for i, j in self._storage.items():
                if name == i:
                    new = j - amount
                    break
            if new < 0:
                new = 0
                self._storage.update({name: new})
        else:
            return
        return
    
    def get_quantity(self, name: str) -> int:
        """
        >>> inv = Inventory({'apples': 8})
        >>> inv.get_quantity('apples')
        8
        """
        return self._storage[name]
    
    def __contains__(self, name: str) -> bool:
        """
        >>> inv = Inventory({'apples': 8})
        >>> print('apples' in inv)
        True
        """
        return name in self._storage.keys()
    
    def __len__(self) -> int:
        """
        >>> inv = Inventory({'apples': 8})
        >>> len(inv)
        1
        """
        return len(self._storage.items())
    
    def list_items(self, sortd: bool = False) -> list[str]:
        """
        >>> inv = Inventory({'bananas': 8})
        >>> inv.add_item('apples', 9)
        >>> print(inv._storage)
        {'bananas': 8, 'apples': 9}
        >>> inv.list_items(True)
        ['apples', 'bananas']
        """
        if sortd == True:
            result = sorted(list(self._storage.keys()))
        else:
            result = list(self._storage.keys())
        return result
    
    def set_limit(self, maximum: int) -> None:
        """
        >>> inv = Inventory({'bananas': 8})
        >>> inv.set_limit(1)
        >>> inv.add_item('apples', 1)
        >>> print(inv._storage)
        {'bananas': 8}
        """
        self.maxed = maximum
        return
    
    def find_by_min_quantity(self): -> list[str]:
        """
        >>> inv = Inventory({'bananas': 8})
        >>> inv.add_item('apples', 1)
        >>> inv.add_item('pears', 1)
        >>> print(inv.find_by_min_quantity())
        ['apples', 'pears']
        """
        result = []
        lowest = min(list(self._storage.values()))
        for i, j in self._storage.items():
            if j == lowest:
                result.append(i)
        return result