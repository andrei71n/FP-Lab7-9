import unittest

from Domain.person import Person
from Domain.event import Event
from Domain.registration import Registration
from Validation.person_validation import PersonValidator
from Validation.event_validation import EventValidator
from Validation.registration_validation import RegistrationValidation
from Validation.exceptions import ValidationException


class TestValidation(unittest.TestCase):
    def test_validation_person(self):
        validator = PersonValidator()
        valid_person = Person(12, "Marcel", "Str. Nufarului 210")
        validator.validate(valid_person)

        invalid_person = Person(-2, "Ana223", "")
        with self.assertRaises(ValidationException) as context:
            validator.validate(invalid_person)
        error_msg = str(context.exception)
        self.assertIn("ID should be greater than 0.", error_msg)
        self.assertIn("The name can't have integers in it.", error_msg)
        self.assertIn("The address cannot be empty.", error_msg)

    def test_validation_event(self):
        validator = EventValidator()

        valid_event = Event(1, "12-06-2024", "14:30", "Concert rock")
        validator.validate(valid_event)

        invalid_event = Event(-5, "ab-13-2024", "25:70", "   ")
        with self.assertRaises(ValidationException) as context:
            validator.validate(invalid_event)
        error_msg = str(context.exception)
        self.assertIn("The event ID should be greater than 0.", error_msg)
        self.assertIn("Day, month and year must be integers.", error_msg)
        self.assertIn("Hour must be between 0 and 23.", error_msg)
        self.assertIn("Minutes must be between 0 and 59.", error_msg)
        self.assertIn("The description cannot be empty.", error_msg)

        format_error_event = Event(2, "12/06/2024", "1430", "Workshop")
        with self.assertRaises(ValidationException) as context:
            validator.validate(format_error_event)
        error_msg = str(context.exception)
        self.assertIn("Date must have the format DD-MM-YYYY", error_msg)
        self.assertIn("Time must have the format HH:MM.", error_msg)

    def test_registration_validation(self):
        validator = RegistrationValidation()

        valid_reg = Registration(1, 10, 100)
        validator.validate(valid_reg)

        invalid_reg_id = Registration(-5, 10, 100)
        with self.assertRaises(ValidationException) as context:
            validator.validate(invalid_reg_id)
        self.assertIn("Registration ID should be a positive integer", str(context.exception))

        invalid_person_id = Registration(1, 0, 100)
        with self.assertRaises(ValidationException) as context:
            validator.validate(invalid_person_id)
        self.assertIn("Person ID should be a positive integer", str(context.exception))

        invalid_event_id = Registration(1, 10, -2)
        with self.assertRaises(ValidationException) as context:
            validator.validate(invalid_event_id)
        self.assertIn("Event ID should be a positive integer", str(context.exception))

        all_invalid = Registration(0, -1, -2)
        with self.assertRaises(ValidationException) as context:
            validator.validate(all_invalid)
        error_msg = str(context.exception)
        self.assertIn("Registration ID should be a positive integer", error_msg)
        self.assertIn("Person ID should be a positive integer", error_msg)
        self.assertIn("Event ID should be a positive integer", error_msg)
