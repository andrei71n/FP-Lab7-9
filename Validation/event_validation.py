from Domain.event import Event
from Validation.exceptions import ValidationException

class EventValidator:
    """
    Validates an event instance
    """
    def validate(self, event: Event):
        errors = []
        id_event = event.get_id()
        date = event.get_date()
        time = event.get_time()
        desc = event.get_description()

        if id_event <= 0:
            errors.append("The event ID should be greater than 0.")

        parts_time = time.split(":")
        if len(parts_time) != 2:
            errors.append("Time must have the format HH:MM.")
        else:
            try:
                hour = int(parts_time[0])
                mins = int(parts_time[1])
                if not (0 <= hour <= 23):
                    errors.append("Hour must be between 0 and 23.")
                if not (0 <= mins <= 59):
                    errors.append("Minutes must be between 0 and 59.")
            except ValueError:
                errors.append("Hour and minutes must be integers.")

        parts_date = date.split("-")
        if len(parts_date) != 3:
            errors.append("Date must have the format DD-MM-YYYY")
        else:
            try:
                day = int(parts_date[0])
                month = int(parts_date[1])
                year = int(parts_date[2])
                if not (1 <= month <= 12):
                    errors.append("Month must be between 1 and 12.")
                if not (1 <= day <= 31):
                    errors.append("Day must be between 1 and 31.")
                if year <= 0:
                    errors.append("Year must be greater than 0.")
            except ValueError:
                errors.append("Day, month and year must be integers.")

        if desc.strip() == "":
            errors.append("The description cannot be empty.")

        if len(errors) > 0:
            message = '\n'.join(errors)
            raise ValidationException(message)