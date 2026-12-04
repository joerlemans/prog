class Phonebook():
    def __init__(self, conact_list=None):
        """
        >>> list = Phonebook({})
        """
        self._contacts = {}
        if conact_list:
            self._contacts.update({conact_list})