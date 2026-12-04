from Domain.person import Person
from Domain.registration import Registration
from Domain.event import Event

def line_to_person(line: str) -> Person:
    parts = line.split(",")
    return Person(int(parts[0]), parts[1], parts[2])

def person_to_line(person: Person) -> str:
    return f"{person.get_id()},{person.get_name()},{person.get_address()}"

def line_to_event(line: str) -> Event:
    parts = line.split(",")
    return Event(int(parts[0]), parts[1], parts[2], parts[3])

def event_to_line(event: Event) -> str:
    return f"{event.get_id()},{event.get_date()},{event.get_time()},{event.get_description()}"

def line_to_registration(line: str) -> Registration:
    parts = line.split(",")
    return Registration(int(parts[0]), int(parts[1]), int(parts[2]))

def registration_to_line(reg: Registration) -> str:
    return f"{reg.get_id()},{reg.get_person_id()},{reg.get_event_id()}"