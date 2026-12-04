class Phonebook():
    def __init__(self, conact_list=None):
        """
        >>> list = Phonebook({"henk": "0657064853"})
        >>> print(self._contacts)
        {"henk": "0657064853"}
        """
        self._contacts = {}
        if conact_list:
            self._contacts.update({contact_listact_list})