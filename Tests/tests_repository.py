import unittest

from Domain.person import Person
from Domain.event import Event
from Repository.repository import Repository
from Repository.exceptions import DuplicateIDException, EntityNotFoundException


class TestRepository(unittest.TestCase):
    def test_repository_person(self):
        repo = Repository()
        self.assertEqual(len(repo), 0)

        p1 = Person(1, "Radu", "Cluj")
        repo.add(p1)
        self.assertEqual(len(repo), 1)
        self.assertEqual(repo.find_by_id(1), p1)

        p_dup = Person(1, "Alt Radu", "Bucuresti")
        with self.assertRaises(DuplicateIDException):
            repo.add(p_dup)
        self.assertEqual(len(repo), 1)

        with self.assertRaises(EntityNotFoundException):
            repo.find_by_id(999)

        p1_modified = Person(1, "Radu Actualizat", "Str. Memorandumului")
        repo.update(p1_modified)
        self.assertEqual(repo.find_by_id(1).get_name(), "Radu Actualizat")
        self.assertEqual(repo.find_by_id(1).get_address(), "Str. Memorandumului")

        p_nonexistent = Person(50, "Nimeni", "Nicaieri")
        with self.assertRaises(EntityNotFoundException):
            repo.update(p_nonexistent)

        p2 = Person(2, "Elena", "Brasov")
        repo.add(p2)
        all_items = repo.get_all()
        self.assertEqual(len(all_items), 2)
        self.assertIn(p1_modified, all_items)
        self.assertIn(p2, all_items)

        repo.delete(1)
        self.assertEqual(len(repo), 1)
        with self.assertRaises(EntityNotFoundException):
            repo.delete(1)

    def test_repository_event(self):
        repo = Repository()
        e1 = Event(10, "12-06-2026", "18:00", "Concert")
        repo.add(e1)
        self.assertEqual(len(repo), 1)
        self.assertEqual(repo.find_by_id(10).get_description(), "Concert")

        e_dup = Event(10, "13-06-2026", "20:00", "Alt Concert")
        with self.assertRaises(DuplicateIDException):
            repo.add(e_dup)

        repo.delete(10)
        self.assertEqual(len(repo), 0)
