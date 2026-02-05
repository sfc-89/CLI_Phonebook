import contacts as api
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

    def __init__(self):
        pass

    @staticmethod
    def execute(command, *args):
        if not command in Interface.AVAILABLE_COMMANDS:
            raise NoContactFound('Invalid command')
        result = getattr(Interface, command)
        return result(*args)


    @staticmethod
    def add():
        pass

    @staticmethod
    def search():
        pass

    @staticmethod
    def delete():
        pass

    @staticmethod
    def update():
        pass

    @staticmethod
    def show():
        pass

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

