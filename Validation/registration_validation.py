from Domain.registration import Registration
from Validation.exceptions import ValidationException

class RegistrationValidation:
    def validate(self, registration: Registration):
        errors = []
        if not isinstance(registration.get_id(), int) or registration.get_id() <= 0:
            errors.append("Registration ID should be a positive integer")
        if not isinstance(registration.get_person_id(), int) or registration.get_person_id() <= 0:
            errors.append("Person ID should be a positive integer")
        if not isinstance(registration.get_event_id(), int) or registration.get_event_id() <= 0:
            errors.append("Event ID should be a positive integer")

        if errors:
            raise ValidationException('\n'.join(errors))