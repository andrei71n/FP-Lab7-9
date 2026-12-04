from Validation.person_validation import PersonValidator
from Validation.event_validation import EventValidator
from Validation.registration_validation import RegistrationValidation
from Repository.repository import Repository
from Service.PersonService import PersonService
from Service.EventService import EventService
from Service.RegistrationService import RegistrationService
from UI.console import UI
from Tests.run_tests import run_tests
from Repository.file_repository import FileRepository
from Repository.convertors import (
    line_to_person, person_to_line,
    line_to_event, event_to_line,
    line_to_registration, registration_to_line
)

def main():
    use_files = True
    if use_files:
        person_repo = FileRepository("people.txt", line_to_person, person_to_line)
        event_repo = FileRepository("events.txt", line_to_event, event_to_line)
        reg_repo = FileRepository("registrations.txt", line_to_registration, registration_to_line)
    else:
        person_repo = Repository()
        event_repo = Repository()
        reg_repo = Repository()

    person_validator = PersonValidator()
    event_validator = EventValidator()
    reg_validator = RegistrationValidation()

    person_service = PersonService(person_repo, person_validator)
    event_service = EventService(event_repo, event_validator)
    reg_service = RegistrationService(reg_repo, person_repo, event_repo, reg_validator)

    ui = UI(person_service, event_service, reg_service)
    ui.run()

if __name__ == '__main__':
    run_tests()
    main()