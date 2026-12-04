class Phonebook():
    
    def __init__(self, contact_list=None):
        """
        >>> list = Phonebook({"henk": "0657064853"})
        >>> list2 = Phonebook({"henk": "0657064853", "jaap": "67"})
        >>> print(list._contacts)
        {'henk': '0657064853'}
        >>> print(list2._contacts)
        {'henk': '0657064853', 'jaap': '67'}
        """
        self._contacts = {}
        if contact_list:
            self._contacts.update(contact_list)
    
    def add_contact(self, name: str, number: str) -> None:
        """
        >>> list = Phonebook({"henk": "0657064853"})
        >>> list.add_contact("Piet", "987")
        >>> print(list._contacts)
        {'henk': '0657064853', 'Piet': '987'}
        """
        return self._contacts.update({name: number})
    
    def get_number(self, name):
        """
        >>> list = Phonebook({"henk": "0657064853"})
        >>> print(list.get_number("henk"))
        0657064853
        >>> print(list.get_number("jaap"))
        None
        """ 
        try: self._contacts[name]:
            result = self._contacts[name]
        else:
            result = None
        return result