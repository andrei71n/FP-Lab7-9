from Domain.person import Person
from Domain.event import Event
from Domain.registration import Registration
from Validation.person_validation import PersonValidator
from Validation.event_validation import EventValidator
from Validation.registration_validation import RegistrationValidation
from Validation.exceptions import ValidationException

def test_validation_person():
    validator = PersonValidator()
    valid_person = Person(12, "Marcel", "Str. Nufarului 210")
    try:
        validator.validate(valid_person)
    except ValidationException:
        assert False

    invalid_person = Person(-2, "Ana223", "")
    try:
        validator.validate(invalid_person)
        assert False
    except ValidationException as ex:
        error_msg = str(ex)
        assert "ID should be greater than 0." in error_msg
        assert "The name can't have integers in it." in error_msg
        assert "The address cannot be empty." in error_msg

def test_validation_event():
    validator = EventValidator()

    valid_event = Event(1, "12-06-2024", "14:30", "Concert rock")
    try:
        validator.validate(valid_event)
    except ValidationException:
        assert False

    invalid_event = Event(-5, "ab-13-2024", "25:70", "   ")
    try:
        validator.validate(invalid_event)
        assert False
    except ValidationException as ex:
        error_msg = str(ex)
        assert "The event ID should be greater than 0." in error_msg
        assert "Day, month and year must be integers." in error_msg
        assert "Hour must be between 0 and 23." in error_msg
        assert "Minutes must be between 0 and 59." in error_msg
        assert "The description cannot be empty." in error_msg

    format_error_event = Event(2, "12/06/2024", "1430", "Workshop")
    try:
        validator.validate(format_error_event)
        assert False
    except ValidationException as ex:
        error_msg = str(ex)
        assert "Date must have the format DD-MM-YYYY" in error_msg
        assert "Time must have the format HH:MM." in error_msg

def test_registration_validation():
    validator = RegistrationValidation()

    valid_reg = Registration(1, 10, 100)
    validator.validate(valid_reg)

    invalid_reg_id = Registration(-5, 10, 100)
    try:
        validator.validate(invalid_reg_id)
        assert False
    except ValidationException as ex:
        assert "Registration ID should be a positive integer" in str(ex)

    invalid_person_id = Registration(1, 0, 100)
    try:
        validator.validate(invalid_person_id)
        assert False
    except ValidationException as ex:
        assert "Person ID should be a positive integer" in str(ex)

    invalid_event_id = Registration(1, 10, -2)
    try:
        validator.validate(invalid_event_id)
        assert False
    except ValidationException as ex:
        assert "Event ID should be a positive integer" in str(ex)

    all_invalid = Registration(0, -1, -2)
    try:
        validator.validate(all_invalid)
        assert False
    except ValidationException as ex:
        error_msg = str(ex)
        assert "Registration ID should be a positive integer" in error_msg
        assert "Person ID should be a positive integer" in error_msg
        assert "Event ID should be a positive integer" in error_msg

def run_validation_tests():
    test_validation_person()
    test_validation_event()
    test_registration_validation()
