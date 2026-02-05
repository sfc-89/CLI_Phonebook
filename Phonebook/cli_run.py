from interface import Interface
from interface import NoContactFound, NoCommandFound, InvalidParams

def cli_run():
    print('\nType "help" to see list of available commands')
    ui = Interface()

    while True:
        user_input = input("\nEnter command: ")
        user_command = user_input.split()
        try:
            print(ui.execute(*user_command))
        except (NoContactFound, InvalidParams, NoCommandFound) as e:
            print(f"{e}")

if __name__ == '__main__':
    cli_run()