from interface import Interface
from interface import NoContactFound, NoCommandFound, InvalidParams

def cli_run():
    print('\nPhonebook\n\nEnter path to phonebook database (./contacts_database.json by default, leave empty for it.)')
    file_path = input()
    try:
        ui = Interface(file_path if file_path else "./contacts_database.json")
    except FileNotFoundError:
        file_path = input("No such file or directory\n")
        ui = Interface(file_path if file_path else "./contacts_database.json")

    print("\nType 'help' to see available commands'")
    while True:
        user_input = input("\nEnter command: ")
        user_command = user_input.split()
        try:
            print(ui.execute(*user_command))
        except (NoContactFound, InvalidParams, NoCommandFound) as e:
            print(f"{e}")

if __name__ == '__main__':
    cli_run()
