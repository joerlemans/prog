class Phonebook():
    def __init__(self, conact_list=None):
        """
        >>> list = Phonebook({"henk": 0657})
        """
        self._contacts = {}
        if conact_list:
            self._contacts.update({conact_list})