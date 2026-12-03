from Validation.person_validation import PersonValidator
from Validation.event_validation import EventValidator
from Validation.registration_validation import RegistrationValidation
from Repository.repository import Repository
from Service.PersonService import PersonService
from Service.EventService import EventService
from Service.RegistrationService import RegistrationService
from UI.console import UI
from Tests.run_tests import run_tests
from Service.Data import create_data

def main():
    person_validator = PersonValidator()
    event_validator = EventValidator()
    reg_validator = RegistrationValidation()

    person_repo = Repository()
    event_repo = Repository()
    reg_repo = Repository()

    person_service = PersonService(person_repo, person_validator)
    event_service = EventService(event_repo, event_validator)
    reg_service = RegistrationService(reg_repo, person_repo, event_repo, reg_validator)

    create_data(person_service, event_service, reg_service)

    ui = UI(person_service, event_service, reg_service)
    ui.run()

if __name__ == '__main__':
    run_tests()
    main()


#test