
from itertools import count

class Contact:
    _number_of_contacts=0
    _id = count(0)

    def __init__(self, name=None, phone_number=None):
        self._id = next(self._id)
        self.name = name
        self.phone_number = phone_number
        self._count_contacts()

    @classmethod
    def _count_contacts(cls):
        """Just counts the total number of created contacts"""
        cls._number_of_contacts+=1

    @classmethod
    def _set_id_to_0(cls):
        """Sets the _id attribute to 0"""
        cls._id = count(0)

    @staticmethod
    def get_number_of_contacts():
        "Returns the total number of created contacts"
        return Contact._number_of_contacts

    def get_id(self):
        """Returns the _id attribute"""
        return self._id

    def __str__(self):
        return(
            f"ID: {self.get_id()}, NAME: {self.name}, PHONE NUMBER: {self.phone_number}"
        )

    def __del__(self):
        Contact._number_of_contacts -= 1

if __name__ == '__main__':
    pass
    #contact_test = [Contact(), Contact()]


