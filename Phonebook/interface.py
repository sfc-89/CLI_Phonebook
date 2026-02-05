import contacts as con_api
import phonebook as phon_api
import json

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

    _buffer_contacts = []
    _data = phon_api.Phonebook(filepath="contacts_database.json")

    def __init__(self):
        pass

    def get_data(self):
        return self._data.get_data()

    def _load_data_from_database(self):
        pass

    def execute(self, command, *args):
        if not command in self.AVAILABLE_COMMANDS:
            raise NoContactFound('Invalid command')
        result = getattr(self, command)
        return result(*args)


    def add(self, *args):
        self._buffer_contacts.append(con_api.Contact(*args))
        self._data.write_data(self._buffer_contacts)
        print(con_api.Contact.get_number_of_contacts())

    @staticmethod
    def search():
        pass

    def delete(self):
        self._data.delete_data()

    @staticmethod
    def update():
        pass

    def show(self):
        for con in self._buffer_contacts:
            print(con)

    @staticmethod
    def erase():
        pass

    @staticmethod
    def exit():
        pass

    @staticmethod
    def help():
        return """
        List of available commands:
        add *contact_name *contact_number - adds a contact with id, name and phone number to the phonebook;
            add *contact_name - adds a contact with id, name and empty phone number to the phonebook;
            add - adds a empty contact with id.
        search *key(id or name or number) *value - search for a specific contact by key and value;
            by default if *value is None.
        delete *id  - delete a contact from the phonebook by id.
        update *id *new_contact_name *new_contact_number - update a specific contact by id and gives it a new name
            and phone; if *new_contact_number* or *new_contact_name* is empty, their values in None by default.
        show - show the all phonebook contacts.
        erase - erase all phonebook.
        exit - exit application.
        help - show this help message.
        """

if __name__ == '__main__':
    pass
    #ui = Interface()
    #ui.execute('add', 'contact_name', 'contact_number')
    #ui.execute('add', 'contact_name', 'contact_number')
    #ui.execute('add', 'contact_name', 'contact_number')
    #ui.execute('show')
    #data = ui.get_data()
    #for contact in data["contacts"]:
    #    if contact["_id"] == 0:
    #        print(contact)
    #ui.execute('erase')
    #ui.execute('show')
    #for contact in ui.get_data()["contacts"]:

