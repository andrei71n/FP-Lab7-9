from Domain.event import Event
from Validation.event_validation import EventValidator
from Repository.repository import Repository

class EventService:
    """
    Does the logic for the entities of type Event
    """

    def __init__(self, repo: Repository, validator: EventValidator):
        self._validator = validator
        self._repo = repo

    def add_event(self, event_id: int, date: str, time: str, description: str):
        """
        Creates the object Event, it validates it and adds it to the repo
        Throws DuplicateIDException if the event already exists
        Throws ValidationException if the data is not valid
        """
        event = Event(event_id, date, time, description)
        self._validator.validate(event)
        self._repo.add(event)
        return event

    def find_event_by_id(self, event_id: int):
        """
        Finds an event by its id.
        Throws EntityNotFoundException if the event does not exist
        """
        return self._repo.find_by_id(event_id)

    def update_event(self, event_id: int, new_date: str, new_time: str, new_description: str):
        """
        Updates an existing event.
        Throws ValidationException if the new data is not valid
        Throws EntityNotFoundException if the event does not exist
        """
        updated_event = Event(event_id, new_date, new_time, new_description)
        self._validator.validate(updated_event)
        self._repo.update(updated_event)
        return updated_event

    def delete_event(self, event_id: int):
        """
        Deletes an existing event
        Throws EntityNotFoundException if the event does not exist
        """
        self._repo.delete(event_id)

    def get_all_events(self):
        """
        Returns a list of all events
        """
        return self._repo.get_all()

    def search_event_by_description(self, description: str):
        """
        Searches and returns a list of events whose description contains the given text.
        """
        clean_desc = description.strip().lower()
        matching_events = []
        all_events = self._repo.get_all()

        for event in all_events:
            event_desc_lower = event.get_description().lower()
            if clean_desc in event_desc_lower:
                matching_events.append(event)

        return matching_events

    def search_event_by_date(self, date: str):
        """
        Searches and returns a list of events scheduled on a specific date (or partial date, e.g., '-08-2026').
        """
        clean_date = date.strip()
        matching_events = []
        all_events = self._repo.get_all()

        for event in all_events:
            if clean_date in event.get_date():
                matching_events.append(event)

        return matching_events
