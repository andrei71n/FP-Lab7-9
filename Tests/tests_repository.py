from Domain.person import Person
from Domain.event import Event
from Repository.repository import   Repository
from Repository.exceptions import DuplicateIDException, EntityNotFoundException

def test_repository_person():
    repo = Repository()
    assert len(repo) == 0

    p1 = Person(1, "Radu", "Cluj")
    repo.add(p1)
    assert len(repo) == 1
    assert repo.find_by_id(1) == p1

    p_dup = Person(1, "Alt Radu", "Bucuresti")
    try:
        repo.add(p_dup)
        assert False
    except DuplicateIDException:
        assert True
    assert len(repo) == 1

    try:
        repo.find_by_id(999)
        assert False
    except EntityNotFoundException:
        assert True

    p1_modified = Person(1, "Radu Actualizat", "Str. Memorandumului")
    repo.update(p1_modified)
    assert repo.find_by_id(1).get_name() == "Radu Actualizat"
    assert repo.find_by_id(1).get_address() == "Str. Memorandumului"

    p_nonexistent = Person(50, "Nimeni", "Nicaieri")
    try:
        repo.update(p_nonexistent)
        assert False
    except EntityNotFoundException:
        assert True

    p2 = Person(2, "Elena", "Brasov")
    repo.add(p2)
    all_items = repo.get_all()
    assert len(all_items) == 2
    assert p1_modified in all_items
    assert p2 in all_items

    repo.delete(1)
    assert len(repo) == 1
    try:
        repo.delete(1)
        assert False
    except EntityNotFoundException:
        assert True

def test_repository_event():
    repo = Repository()
    e1 = Event(10, "12-06-2026", "18:00", "Concert")
    repo.add(e1)
    assert len(repo) == 1
    assert repo.find_by_id(10).get_description() == "Concert"

    e_dup = Event(10, "13-06-2026", "20:00", "Alt Concert")
    try:
        repo.add(e_dup)
        assert False
    except DuplicateIDException:
        assert True

    repo.delete(10)
    assert len(repo) == 0

def run_repository_tests():
    test_repository_person()
    test_repository_event()
