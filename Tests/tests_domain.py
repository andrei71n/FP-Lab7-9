from Domain.person import Person
from Domain.event import Event
from Domain.registration import Registration

def test_person():
    p1 = Person(1, "Ionica", "Cluj")
    assert p1.get_id() == 1
    assert p1.get_name() == "Ionica"
    assert p1.get_address() == "Cluj"

    p1.set_name("Marcel")
    assert p1.get_name() == "Marcel"

    p1.set_address("Constanta")
    assert p1.get_address() == "Constanta"

    p2 = Person(1, "Alt Nume", "Alta Adresa")
    p3 = Person(2, "Ion Ionescu", "Str. Memorandumului 10")
    assert p1 == p2
    assert p1 != p3

    expected_str = "ID: 1 | Name: Marcel | Address: Constanta"
    assert str(p1) == expected_str

def test_event():
    e1 = Event(1, "12-6-2000", "12:30", "Test event")
    assert e1.get_id() == 1
    assert e1.get_date() == "12-6-2000"
    assert e1.get_time() == "12:30"
    assert e1.get_description() == "Test event"

    expected_str = "Event ID: 1 | Date: 12-6-2000 | Time: 12:30 | Description: Test event"
    assert str(e1) == expected_str

    e1.set_date("10-6-2010")
    assert e1.get_date() == "10-6-2010"

    e1.set_time("16:30")
    assert e1.get_time() == "16:30"

    e1.set_description("Changed description")
    assert e1.get_description() == "Changed description"

    e2 = Event(2, "12-6-2000", "12:30", "Test Event")
    assert e1 != e2

    e3 = Event(1, "12-6-1999", "12:30", "Test Event")
    assert e1 == e3

def test_registration():
    reg1 = Registration(1, 10, 100)
    assert reg1.get_id() == 1
    assert reg1.get_person_id() == 10
    assert reg1.get_event_id() == 100

    reg2 = Registration(1, 20, 200)
    reg3 = Registration(2, 10, 100)
    assert reg1 == reg2
    assert reg1 != reg3
    assert reg1 != "altceva"

    assert str(reg1) == "Registration ID: 1 | Person ID: 10 | Event ID: 100"

def run_domain_tests():
    test_event()
    test_person()
    test_registration()

