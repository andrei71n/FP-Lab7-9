import unittest

from Domain.person import Person
from Domain.event import Event
from Domain.registration import Registration


class TestDomain(unittest.TestCase):
    def test_person(self):
        p1 = Person(1, "Ionica", "Cluj")
        self.assertEqual(p1.get_id(), 1)
        self.assertEqual(p1.get_name(), "Ionica")
        self.assertEqual(p1.get_address(), "Cluj")

        p1.set_name("Marcel")
        self.assertEqual(p1.get_name(), "Marcel")

        p1.set_address("Constanta")
        self.assertEqual(p1.get_address(), "Constanta")

        p2 = Person(1, "Alt Nume", "Alta Adresa")
        p3 = Person(2, "Ion Ionescu", "Str. Memorandumului 10")
        self.assertEqual(p1, p2)
        self.assertNotEqual(p1, p3)

        expected_str = "ID: 1 | Name: Marcel | Address: Constanta"
        self.assertEqual(str(p1), expected_str)

    def test_event(self):
        e1 = Event(1, "12-6-2000", "12:30", "Test event")
        self.assertEqual(e1.get_id(), 1)
        self.assertEqual(e1.get_date(), "12-6-2000")
        self.assertEqual(e1.get_time(), "12:30")
        self.assertEqual(e1.get_description(), "Test event")

        expected_str = "Event ID: 1 | Date: 12-6-2000 | Time: 12:30 | Description: Test event"
        self.assertEqual(str(e1), expected_str)

        e1.set_date("10-6-2010")
        self.assertEqual(e1.get_date(), "10-6-2010")

        e1.set_time("16:30")
        self.assertEqual(e1.get_time(), "16:30")

        e1.set_description("Changed description")
        self.assertEqual(e1.get_description(), "Changed description")

        e2 = Event(2, "12-6-2000", "12:30", "Test Event")
        self.assertNotEqual(e1, e2)

        e3 = Event(1, "12-6-1999", "12:30", "Test Event")
        self.assertEqual(e1, e3)

    def test_registration(self):
        reg1 = Registration(1, 10, 100)
        self.assertEqual(reg1.get_id(), 1)
        self.assertEqual(reg1.get_person_id(), 10)
        self.assertEqual(reg1.get_event_id(), 100)

        reg2 = Registration(1, 20, 200)
        reg3 = Registration(2, 10, 100)
        self.assertEqual(reg1, reg2)
        self.assertNotEqual(reg1, reg3)
        self.assertNotEqual(reg1, "altceva")

        self.assertEqual(str(reg1), "Registration ID: 1 | Person ID: 10 | Event ID: 100")
