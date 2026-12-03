from Domain.person import Person
from Validation.exceptions import ValidationException

class PersonValidator:
    """
    Validates a person instance
    """
    def validate(self, person: Person):
        errors = []
        id_person = person.get_id()
        name = person.get_name()
        address = person.get_address()

        if id_person <= 0:
            errors.append("ID should be greater than 0.")

        if name.strip() == "":
            errors.append("The name cannot be empty.")
        else:
            for char in name:
                if char in "0123456789":
                    errors.append("The name can't have integers in it.")
                    break

        if address.strip() == "":
            errors.append("The address cannot be empty.")
        if len(errors) > 0:
            message = '\n'.join(errors)
            raise ValidationException(message)
