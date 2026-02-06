import json


class Phonebook:
    JSON_BEGIN = '{\n"contacts":\n['
    JSON_END = ']\n}'

    def __init__(self, filepath):
        self.filepath = filepath

    def get_data(self):
        "Retrieves and returns dara from contact_database.json"
        with open(self.filepath, "r") as file:
            try:
                data = json.load(file)
            except json.JSONDecodeError:
                data = {"contacts":[]}
        return data

    def write_data(self, data: list | object):
        """Saves contacts dara to contacts_database.json"""
        with open(self.filepath, "w") as file:
            #file.truncate()
            buffer = ",\n".join(json.dumps(con.__dict__, indent=4) for con in data)
            file.write(f"{self.JSON_BEGIN}{buffer}{self.JSON_END}")

    def delete_data(self):
        """Erases contacts_database.json"""
        with open(self.filepath, "w") as file:
            file.truncate()