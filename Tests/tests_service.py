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

def test_person_service():
    repo = Repository()
    validator = PersonValidator()
    service = PersonService(repo, validator)

    p = service.add_person(1, "Marcel", "Str. Observatorului")
    assert len(service.get_all_people()) == 1
    assert p.get_id() == 1
    assert p.get_name() == "Marcel"
    assert p.get_address() == "Str. Observatorului"

    try:
        service.add_person(-10, "Marcel123", "")
        assert False
    except ValidationException:
        assert True
    assert len(service.get_all_people()) == 1

    try:
        service.add_person(1, "Ionel", "Str. Memorandumului")
        assert False
    except DuplicateIDException:
        assert True
    assert len(service.get_all_people()) == 1

    found_person = service.find_person_by_id(1)
    assert found_person.get_id() == 1
    assert found_person.get_name() == "Marcel"

    try:
        service.find_person_by_id(999)
        assert False
    except EntityNotFoundException:
        assert True

    updated = service.update_person(1, "Marcel Pop", "Str. Nufarului 10")
    assert updated.get_name() == "Marcel Pop"
    assert updated.get_address() == "Str. Nufarului 10"
    assert service.find_person_by_id(1).get_name() == "Marcel Pop"

    try:
        service.update_person(1, "Marcel22", "")
        assert False
    except ValidationException:
        assert True

    try:
        service.update_person(500, "Vasile", "Str. Teodor Mihali")
        assert False
    except EntityNotFoundException:
        assert True

    service.delete_person(1)
    assert len(service.get_all_people()) == 0

    try:
        service.delete_person(1)
        assert False
    except EntityNotFoundException:
        assert True


def test_event_service():
    repo = Repository()
    validator = EventValidator()
    service = EventService(repo, validator)

    e = service.add_event(10, "15-08-2026", "20:00", "Concert Rock")
    assert len(service.get_all_events()) == 1
    assert e.get_id() == 10
    assert e.get_date() == "15-08-2026"
    assert e.get_time() == "20:00"
    assert e.get_description() == "Concert Rock"

    try:
        service.add_event(-5, "32-13-2026", "25:70", "   ")
        assert False
    except ValidationException:
        assert True
    assert len(service.get_all_events()) == 1

    try:
        service.add_event(10, "20-09-2026", "18:00", "Alt Eveniment")
        assert False
    except DuplicateIDException:
        assert True

    found_event = service.find_event_by_id(10)
    assert found_event.get_description() == "Concert Rock"

    try:
        service.find_event_by_id(999)
        assert False
    except EntityNotFoundException:
        assert True

    updated = service.update_event(10, "16-08-2026", "21:30", "Concert Acustic")
    assert updated.get_date() == "16-08-2026"
    assert updated.get_time() == "21:30"
    assert updated.get_description() == "Concert Acustic"
    assert service.find_event_by_id(10).get_description() == "Concert Acustic"

    try:
        service.update_event(10, "format-gresit", "99:00", "")
        assert False
    except ValidationException:
        assert True

    try:
        service.update_event(404, "10-10-2026", "12:00", "Hackathon")
        assert False
    except EntityNotFoundException:
        assert True

    service.delete_event(10)
    assert len(service.get_all_events()) == 0

    try:
        service.delete_event(10)
        assert False
    except EntityNotFoundException:
        assert True

def test_registration_service():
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
    assert len(service.get_all_registrations()) == 1
    assert r1.get_id() == 100
    assert r1.get_person_id() == 1
    assert r1.get_event_id() == 10

    try:
        service.enroll(-1, 1, 10)
        assert False
    except ValidationException:
        assert True

    try:
        service.enroll(101, 999, 10)
        assert False
    except EntityNotFoundException:
        assert True

    try:
        service.enroll(102, 1, 888)
        assert False
    except EntityNotFoundException:
        assert True

    try:
        service.enroll(100, 2, 20)
        assert False
    except DuplicateIDException:
        assert True

    try:
        service.enroll(103, 1, 10)
        assert False
    except DuplicateIDException:
        assert True

    service.enroll(104, 1, 20)
    service.enroll(105, 2, 10)
    assert len(service.get_all_registrations()) == 3

    service.delete_person(1)
    assert len(person_repo) == 1
    assert len(service.get_all_registrations()) == 1
    assert service.get_all_registrations()[0].get_id() == 105

    service.delete_event(10)
    assert len(event_repo) == 1
    assert len(service.get_all_registrations()) == 0

def test_search_people_service():
    repo = Repository()
    validator = PersonValidator()
    service = PersonService(repo, validator)

    service.add_person(1, "Ana Pop", "Str. Observatorului, Cluj")
    service.add_person(2, "Bogdan Ionescu", "Str. Memorandumului, Cluj")
    service.add_person(3, "Anamaria Rusu", "Bd. Eroilor, Brasov")

    res_name = service.search_people_by_name("  ana ")
    assert len(res_name) == 2
    assert res_name[0].get_id() == 1
    assert res_name[1].get_id() == 3

    res_addr = service.search_people_by_address("CLUJ")
    assert len(res_addr) == 2
    assert res_addr[0].get_id() == 1
    assert res_addr[1].get_id() == 2

    res_empty = service.search_people_by_name("Zorro")
    assert len(res_empty) == 0

def test_search_events_service():
    repo = Repository()
    validator = EventValidator()
    service = EventService(repo, validator)

    service.add_event(10, "15-08-2026", "20:00", "Concert Rock")
    service.add_event(20, "20-08-2026", "18:00", "Festival Jazz")
    service.add_event(30, "10-09-2026", "19:30", "Concert Simfonic")

    res_desc = service.search_event_by_description("concert")
    assert len(res_desc) == 2
    assert res_desc[0].get_id() == 10
    assert res_desc[1].get_id() == 30

    res_date = service.search_event_by_date("-08-2026")
    assert len(res_date) == 2
    assert res_date[0].get_id() == 10
    assert res_date[1].get_id() == 20

    res_empty = service.search_event_by_description("Teatru")
    assert len(res_empty) == 0


def run_service_tests():
    test_person_service()
    test_event_service()
    test_registration_service()
    test_search_events_service()
    test_search_people_service()
