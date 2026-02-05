import json
import sys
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
    contact_test = [Contact(), Contact()]
    #buffer = "\n".join(json.dumps(con.__dict__, indent=4) for con in contact_test)
    #print(buffer)
    #for contact in contact_test:
    #    buffer += json.dumps(contact.__dict__, indent=3)
    #print(buffer)
    #with open("contacts_database.json", "w") as contacts_file:
        #for contact in contact_test:
        #    json.dump(contact.__dict__, contacts_file)
        #contacts_file.write(str('{\n"contacts":[\n' + json.dumps((con.__dict__ for con in contact_test), indent=4) + "\n]\n}"))
        #contacts_buffer = []
        #with open("contacts_database.json", "r") as contacts_file:
        #    contacts_buffer.append(
        #      json.loads(contacts_file.read())
        #    )
        #print(contacts_buffer)

