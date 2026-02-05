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
        cls._number_of_contacts+=1

    @staticmethod
    def get_number_of_contacts():
        return Contact._number_of_contacts

    def get_id(self):
        return self._id

    def __str__(self):
        return(
            f"{self.get_id()}, {self.name}, {self.phone_number}"
        )

if __name__ == '__main__':
    pass