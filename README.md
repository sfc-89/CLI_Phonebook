# CLI_Phonebook

**CLI_Phonebook** is my first learning pet-project, that allows to create a phonebook database, using simple CLI commands.

## Installation

Use this command to get files of this project:
```bash
git clone https://github.com/sfc-89/CLI_Phonebook.git
``` 

## Usage
```commandline
python cli_run.py
```
Just type one of available command in CLI. \
To see what commands available, type a `help` command:

**Example of usage:**
```commandline
Phonebook

Enter path to phonebook database (./contacts_database.json by default, leave empty for it.)


Type 'help' to see available commands'

Enter command: show


There is 3 contacts: 
ID: 1, NAME: TestContact, PHONE NUMBER: 12881322
ID: 2, NAME: TestContact2, PHONE NUMBER: 099653242
ID: 3, NAME: TestContact3, PHONE NUMBER: None


Enter command: 

```
**List of availible commands:**

```commandline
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
```
Result of ach change of contact will be automatically saved to specified file. \
\
This database looks like:
```json
{
"contacts":
[{
    "_id": 1,
    "name": "TestContact",
    "phone_number": "12881322"
},
{
    "_id": 2,
    "name": "TestContact2",
    "phone_number": "099653242"
},
{
    "_id": 3,
    "name": "TestContact3",
    "phone_number": null
}]
}
```
## Contributors

Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.

Please make sure to update tests as appropriate.

## License

This code is open and free to use.