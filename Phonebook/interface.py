from itertools import count

import Phonebook.contacts as con_api
import Phonebook.phonebook as phon_api


class NoCommandFound(Exception):
    pass


class InvalidParams(Exception):
    pass


class NoContactFound(Exception):
    pass


class Interface:
    AVAILABLE_COMMANDS = (
        'add',
        'search',
        'delete',
        'update',
        'show',
        'erase',
        'exit',
        'help'
    )

    SEARCH_KEYS = (
        'name',
        'phone_number',
        'id'
    )

    def __init__(self, filepath="./contacts_database.json"):
        self._buffer_contacts = []
        self.filepath = str(filepath)
        self._data = phon_api.Phonebook(filepath=filepath)
        self._construct_contacts_from_database()

    def _construct_contacts_from_database(self) -> None:
        """Appends constructed 'Contact' object to _buffer_contacts by data, got from contacts_database.json"""
        buffer_json = self._data.get_data()
        max_id = 0

        for contact in buffer_json["contacts"]:
            temp_contact = (
                con_api.Contact(
                    id=contact["_id"],
                    name=contact["name"],
                    phone_number=contact["phone_number"]
                )
            )
            self._buffer_contacts.append(temp_contact)
            max_id = max(max_id, int(contact["_id"]))

        con_api.Contact._id_counter = count(max_id + 1)

    def execute(self, command, *args) -> object:
        """Executes a user commands with user args,
        if command doesn't exist - raises NoContactFound exception"""
        if not command in self.AVAILABLE_COMMANDS:
            raise NoCommandFound('\nInvalid command, type help to see available commands')
        result = getattr(self, command)
        try:
            return result(*args)
        except TypeError:
            raise InvalidParams('\nInvalid params, type help to see available commands')

    def add(self, *args):
        """Add a new contact to the contact_database and buffer"""
        if len(args) > 2:
            raise InvalidParams('\nInvalid params, too many arguments')
        self._buffer_contacts.append(con_api.Contact(*args))
        self._data.write_data(self._buffer_contacts)

        return f"\nNew contact '{self._buffer_contacts[-1].name}' added with id '{self._buffer_contacts[-1]._id}'."

    def search(self, key, search_item=None) -> object:
        if not key in self.SEARCH_KEYS:
            raise InvalidParams('\nInvalid search key, type help to see available commands')
        result = ""
        for contact in self._buffer_contacts:
            if key == "id" and str(contact._id) == search_item:
                result += f"{str(contact)}\n"
            elif key == "name" and contact.name and search_item in contact.name:
                result += f"{str(contact)}\n"
            elif key == "phone_number" and contact.phone_number and search_item in contact.phone_number:
                result += f"{str(contact)}\n"
        if result:
            return f"Found: \n{result}"
        else:
            raise NoContactFound('\nNo contacts found')

    def delete(self, contact_id):
        """Deletes contact by its _id"""
        for contact in self._buffer_contacts:
            if contact_id == str(contact._id):
                self._buffer_contacts.remove(contact)
                self._data.write_data(self._buffer_contacts)
                return f"\nContact with '{contact_id}' deleted."

        raise NoContactFound("\nContact not found")

    def update(self, id, new_name=None, new_phone_number=None):
        """Updates contact data by _id"""
        for contact in self._buffer_contacts:
            if str(contact._id) == id:
                contact.name = new_name
                contact.phone_number = new_phone_number
                return f"\nContact with id '{id}' updated."

        raise NoContactFound("\nContact not found")

    def show(self):
        """Returns all contacts that currently in buffer"""
        result = f"There is {con_api.Contact.get_number_of_contacts()} contacts: \n"
        for contact in self._buffer_contacts:
            result += str(contact) + "\n"

        return f"\n{result}"

    def erase(self):
        """Delete all contacts from database and buffer
        sets Contact._id to 0"""
        self._data.delete_data()
        self._buffer_contacts.clear()
        con_api.Contact._set_id_to_1()

        return "\nAll contacts erased!"

    def exit(self) -> None:
        exit()

    def help(self):
        result = ("""
        
List of available commands:
add *contact_name *contact_number - adds a contact with id, name and phone number to the phonebook;
    add *contact_name - adds a contact with id, name and empty phone number to the phonebook;
    add - adds a empty contact with id.
search *key(id or name or number) *value - search for a specific contact by key and value;
    by default *value is None.
delete *id  - delete a contact from the phonebook by id.
update *id *new_contact_name *new_contact_number - update a specific contact by id and gives it a new name
    and phone; if *new_contact_number* or *new_contact_name* is empty, their values in None by default.
show - show the all phonebook contacts.
erase - erase all phonebook.
exit - exit application.
help - show this help message.
""")

        return result


if __name__ == '__main__':
    pass
