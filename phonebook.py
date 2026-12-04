class Phonebook():
    
    def __init__(self, contact_list: dict[str, str] | None = None) -> None:
        """
        >>> list = Phonebook({"henk": "0657064853"})
        >>> list2 = Phonebook({"henk": "0657064853", "jaap": "67"})
        >>> list3 = Phonebook()
        >>> print(list._contacts)
        {'henk': '0657064853'}
        >>> print(list2._contacts)
        {'henk': '0657064853', 'jaap': '67'}
        >>> print(list3._contacts)
        {}
        """
        self._contacts = {}
        if contact_list:
            self._contacts.update(contact_list)
    
    def add_contact(self, name: str, number: str) -> None:
        """
        >>> list = Phonebook({"henk": "0657064853"})
        >>> list.add_contact("Piet", "987")
        >>> list.add_contact("Piet", "987")
        Traceback (most recent call last):
            ...
        KeyError: 'duplicate key'
        >>> print(list._contacts)
        {'henk': '0657064853', 'Piet': '987'}
        """
        if name in self._contacts:
            raise KeyError(f"duplicate key")
        self._contacts[name] = number
        return
    
    def get_number(self, name: str) -> str | None:
        """
        >>> list = Phonebook({"henk": "0657064853"})
        >>> print(list.get_number("henk"))
        0657064853
        >>> print(list.get_number("jaap"))
        None
        """ 
        try: 
            result = self._contacts[name]
        except KeyError:
            result = None
        return result
    
    def remove_contact(self, name: str) -> None:
        """
        >>> list = Phonebook({"henk": "0657064853"})
        >>> list.remove_contact("Jaap")
        >>> list.remove_contact("henk")
        >>> print(list._contacts)
        {}
        """
        try:
            self._contacts.pop(name)
        except KeyError:
            return
        return
    
    def update_number(self, name: str, new_number: str) -> None:
        """
        >>> list = Phonebook({"henk": "0657064853"})
        >>> list.update_number("henk", "1")
        >>> print(list._contacts)
        {'henk': '1'}
        """
        if name in self._contacts:
            self._contacts.update({name: new_number})
        return
    
    def list_contacts(self) -> list[str]:
        """
        >>> list = Phonebook({"henk": "0657064853"})
        >>> list.add_contact("Piet", "987")
        >>> list.add_contact("arie", "8")
        >>> print(list.list_contacts())
        ['arie', 'henk', 'Piet']
        """
        result = []
        names = list(self._contacts.keys())
        for i in names:
            result.append(i.lower)
        return result
    
    def search_by_prefix(self, prefix: str) -> list[str]:
        """
        >>> list = Phonebook({"henk": "0657064853"})
        >>> list.add_contact("hein", "987")
        >>> print(list.search_by_prefix("he"))
        ['hein', 'henk']
        """
        result = []
        for i in self.list_contacts():
            if i.startswith(prefix):
                result.append(i)
        return result
    
    def reverse_lookup(self, number: str) -> list[str]:
        """
        >>> list = Phonebook({"henk": "987"})
        >>> list.add_contact("hein", "987")
        >>> print(list.reverse_lookup("987"))
        ['henk', 'hein']
        """
        result = []
        for i, j in self._contacts.items():
            if j == number:
                result.append(i)
        return result
    
    def count_contacts(self) -> int:
        """
        >>> list = Phonebook({"henk": "987"})
        >>> print(list.count_contacts())
        1
        """
        return len(self.list_contacts())
    
    def to_dict(self) -> dict[str, str]:
        """
        >>> list = Phonebook({"henk": "987"})
        >>> list.add_contact("hein", "987")
        >>> list.to_dict()
        {'henk': '987', 'hein': '987'}
        """
        return dict(self._contacts)
    
    def merge(self, other_phonebook: 'Phonebook') -> None:
        """
        >>> list = Phonebook({"henk": "987"})
        >>> list2 = Phonebook({"hein": "987"})
        >>> list.merge(list2)
        >>> print(list._contacts)
        {'henk': '987', 'hein': '987'}
        """
        self._contacts.update(other_phonebook.to_dict())
        return