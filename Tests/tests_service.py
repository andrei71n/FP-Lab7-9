import unittest

from Service.EventService import EventService
from Domain.person import Person
from Domain.event import Event
from Service.PersonService import PersonService
from Service.RegistrationService import RegistrationService
from Repository.repository import Repository
from Repository.exceptions import DuplicateIDException, EntityNotFoundException
from Validation.event_validation import EventValidator
from Validation.person_validation import PersonValidator
from Validation.registration_validation import RegistrationValidation
from Validation.exceptions import ValidationException


class TestService(unittest.TestCase):
    def test_person_service(self):
        repo = Repository()
        validator = PersonValidator()
        service = PersonService(repo, validator)

        p = service.add_person(1, "Marcel", "Str. Observatorului")
        self.assertEqual(len(service.get_all_people()), 1)
        self.assertEqual(p.get_id(), 1)
        self.assertEqual(p.get_name(), "Marcel")
        self.assertEqual(p.get_address(), "Str. Observatorului")

        with self.assertRaises(ValidationException):
            service.add_person(-10, "Marcel123", "")
        self.assertEqual(len(service.get_all_people()), 1)

        with self.assertRaises(DuplicateIDException):
            service.add_person(1, "Ionel", "Str. Memorandumului")
        self.assertEqual(len(service.get_all_people()), 1)

        found_person = service.find_person_by_id(1)
        self.assertEqual(found_person.get_id(), 1)
        self.assertEqual(found_person.get_name(), "Marcel")

        with self.assertRaises(EntityNotFoundException):
            service.find_person_by_id(999)

        updated = service.update_person(1, "Marcel Pop", "Str. Nufarului 10")
        self.assertEqual(updated.get_name(), "Marcel Pop")
        self.assertEqual(updated.get_address(), "Str. Nufarului 10")
        self.assertEqual(service.find_person_by_id(1).get_name(), "Marcel Pop")

        with self.assertRaises(ValidationException):
            service.update_person(1, "Marcel22", "")

        with self.assertRaises(EntityNotFoundException):
            service.update_person(500, "Vasile", "Str. Teodor Mihali")

        service.delete_person(1)
        self.assertEqual(len(service.get_all_people()), 0)

        with self.assertRaises(EntityNotFoundException):
            service.delete_person(1)

    def test_event_service(self):
        repo = Repository()
        validator = EventValidator()
        service = EventService(repo, validator)

        e = service.add_event(10, "15-08-2026", "20:00", "Concert Rock")
        self.assertEqual(len(service.get_all_events()), 1)
        self.assertEqual(e.get_id(), 10)
        self.assertEqual(e.get_date(), "15-08-2026")
        self.assertEqual(e.get_time(), "20:00")
        self.assertEqual(e.get_description(), "Concert Rock")

        with self.assertRaises(ValidationException):
            service.add_event(-5, "32-13-2026", "25:70", "   ")
        self.assertEqual(len(service.get_all_events()), 1)

        with self.assertRaises(DuplicateIDException):
            service.add_event(10, "20-09-2026", "18:00", "Alt Eveniment")

        found_event = service.find_event_by_id(10)
        self.assertEqual(found_event.get_description(), "Concert Rock")

        with self.assertRaises(EntityNotFoundException):
            service.find_event_by_id(999)

        updated = service.update_event(10, "16-08-2026", "21:30", "Concert Acustic")
        self.assertEqual(updated.get_date(), "16-08-2026")
        self.assertEqual(updated.get_time(), "21:30")
        self.assertEqual(updated.get_description(), "Concert Acustic")
        self.assertEqual(service.find_event_by_id(10).get_description(), "Concert Acustic")

        with self.assertRaises(ValidationException):
            service.update_event(10, "format-gresit", "99:00", "")

        with self.assertRaises(EntityNotFoundException):
            service.update_event(404, "10-10-2026", "12:00", "Hackathon")

        service.delete_event(10)
        self.assertEqual(len(service.get_all_events()), 0)

        with self.assertRaises(EntityNotFoundException):
            service.delete_event(10)

    def test_registration_service(self):
        person_repo = Repository()
        event_repo = Repository()
        reg_repo = Repository()
        validator = RegistrationValidation()
        service = RegistrationService(reg_repo, person_repo, event_repo, validator)

        person_repo.add(Person(1, "Ana", "Cluj"))
        person_repo.add(Person(2, "Ion", "Sibiu"))
        event_repo.add(Event(10, "20-11-2026", "18:00", "Concert"))
        event_repo.add(Event(20, "25-11-2026", "19:30", "Teatru"))

        r1 = service.enroll(100, 1, 10)
        self.assertEqual(len(service.get_all_registrations()), 1)
        self.assertEqual(r1.get_id(), 100)
        self.assertEqual(r1.get_person_id(), 1)
        self.assertEqual(r1.get_event_id(), 10)

        with self.assertRaises(ValidationException):
            service.enroll(-1, 1, 10)

        with self.assertRaises(EntityNotFoundException):
            service.enroll(101, 999, 10)

        with self.assertRaises(EntityNotFoundException):
            service.enroll(102, 1, 888)

        with self.assertRaises(DuplicateIDException):
            service.enroll(100, 2, 20)

        with self.assertRaises(DuplicateIDException):
            service.enroll(103, 1, 10)

        service.enroll(104, 1, 20)
        service.enroll(105, 2, 10)
        self.assertEqual(len(service.get_all_registrations()), 3)

        service.delete_person(1)
        self.assertEqual(len(person_repo), 1)
        self.assertEqual(len(service.get_all_registrations()), 1)
        self.assertEqual(service.get_all_registrations()[0].get_id(), 105)

        service.delete_event(10)
        self.assertEqual(len(event_repo), 1)
        self.assertEqual(len(service.get_all_registrations()), 0)

    def test_search_people_service(self):
        repo = Repository()
        validator = PersonValidator()
        service = PersonService(repo, validator)

        service.add_person(1, "Ana Pop", "Str. Observatorului, Cluj")
        service.add_person(2, "Bogdan Ionescu", "Str. Memorandumului, Cluj")
        service.add_person(3, "Anamaria Rusu", "Bd. Eroilor, Brasov")

        res_name = service.search_people_by_name("  ana ")
        self.assertEqual(len(res_name), 2)
        self.assertEqual(res_name[0].get_id(), 1)
        self.assertEqual(res_name[1].get_id(), 3)

        res_addr = service.search_people_by_address("CLUJ")
        self.assertEqual(len(res_addr), 2)
        self.assertEqual(res_addr[0].get_id(), 1)
        self.assertEqual(res_addr[1].get_id(), 2)

        res_empty = service.search_people_by_name("Zorro")
        self.assertEqual(len(res_empty), 0)

    def test_search_events_service(self):
        repo = Repository()
        validator = EventValidator()
        service = EventService(repo, validator)

        service.add_event(10, "15-08-2026", "20:00", "Concert Rock")
        service.add_event(20, "20-08-2026", "18:00", "Festival Jazz")
        service.add_event(30, "10-09-2026", "19:30", "Concert Simfonic")

        res_desc = service.search_event_by_description("concert")
        self.assertEqual(len(res_desc), 2)
        self.assertEqual(res_desc[0].get_id(), 10)
        self.assertEqual(res_desc[1].get_id(), 30)

        res_date = service.search_event_by_date("-08-2026")
        self.assertEqual(len(res_date), 2)
        self.assertEqual(res_date[0].get_id(), 10)
        self.assertEqual(res_date[1].get_id(), 20)

        res_empty = service.search_event_by_description("Teatru")
        self.assertEqual(len(res_empty), 0)
