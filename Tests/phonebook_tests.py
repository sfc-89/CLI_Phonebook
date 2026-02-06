import unittest
import tempfile
import os

from Phonebook.contacts import Contact
from Phonebook.phonebook import Phonebook
from Phonebook.interface import Interface, NoContactFound, InvalidParams, NoCommandFound


class TestContact(unittest.TestCase):
    def setUp(self):
        Contact._set_id_to_1()
        self.tempfile = tempfile.NamedTemporaryFile(delete=False)
        self.filepath = self.tempfile.name
        self.tempfile.close()
        self.pb = Phonebook(self.filepath)

    def tearDown(self):
        os.remove(self.filepath)

    def test_contact_creation(self):
        c = Contact(name="Alice", phone_number="123")
        self.assertEqual(c.name, "Alice")
        self.assertEqual(c.phone_number, "123")
        self.assertEqual(c._id, 1)

    def test_contact_count(self):
        Contact._set_id_to_1()
        c1 = Contact()
        c2 = Contact()
        self.assertEqual(Contact.get_number_of_contacts(), 2)


class TestPhonebook(unittest.TestCase):
    def setUp(self):
        self.tempfile = tempfile.NamedTemporaryFile(delete=False)
        self.filepath = self.tempfile.name
        self.tempfile.close()
        self.pb = Phonebook(self.filepath)

    def tearDown(self):
        os.remove(self.filepath)

    def test_write_and_get_data(self):
        c = Contact(name="Bob", phone_number="555")
        self.pb.write_data([c])
        data = self.pb.get_data()
        self.assertEqual(len(data["contacts"]), 1)
        self.assertEqual(data["contacts"][0]["name"], "Bob")

    def test_delete_data(self):
        c = Contact(name="Charlie")
        self.pb.write_data([c])
        self.pb.delete_data()
        data = self.pb.get_data()
        self.assertEqual(data["contacts"], [])


class TestInterface(unittest.TestCase):
    def setUp(self):
        self.tempfile = tempfile.NamedTemporaryFile(delete=False)
        self.filepath = self.tempfile.name
        self.tempfile.close()

        self.interface = Interface(filepath=self.filepath)
        self.interface._data = Phonebook(self.filepath)
        self.interface._buffer_contacts.clear()

        Contact._set_id_to_1()

    def tearDown(self):
        os.remove(self.filepath)

    def test_add_contact(self):
        result = self.interface.add("Dave", "777")
        self.assertIn("Dave", result)
        self.assertEqual(len(self.interface._buffer_contacts), 1)

    def test_search_contact(self):
        self.interface.add("Eve", "888")
        result = self.interface.search("name", "Eve")
        self.assertIn("Eve", result)

    def test_delete_contact(self):
        self.interface.add("Frank", "999")
        contact_id = str(self.interface._buffer_contacts[-1]._id)
        result = self.interface.delete(contact_id)
        self.assertIn(contact_id, result)
        self.assertEqual(len(self.interface._buffer_contacts), 0)

    def test_update_contact(self):
        self.interface.add("Grace", "111")
        contact_id = str(self.interface._buffer_contacts[-1]._id)
        result = self.interface.update(contact_id, new_name="Gracie", new_phone_number="222")
        self.assertIn(contact_id, result)
        updated = self.interface._buffer_contacts[0]
        self.assertEqual(updated.name, "Gracie")
        self.assertEqual(updated.phone_number, "222")

    def test_erase_contacts(self):
        self.interface.add("Hank", "333")
        result = self.interface.erase()
        self.assertIn("erased", result)
        self.assertEqual(len(self.interface._buffer_contacts), 0)

    def test_invalid_command(self):
        with self.assertRaises(NoCommandFound):
            self.interface.execute("unknown")

    def test_search_not_found(self):
        with self.assertRaises(NoContactFound):
            self.interface.search("name", "Nobody")

    def test_invalid_params(self):
        with self.assertRaises(InvalidParams):
            self.interface.add("Dave", "777", "8")


if __name__ == "__main__":
    unittest.main()