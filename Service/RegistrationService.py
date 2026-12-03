from Domain.event import Event
from Domain.person import Person
from Domain.registration import Registration
from Validation.registration_validation import RegistrationValidation
from Repository.repository import Repository
from Repository.exceptions import DuplicateIDException
from datetime import datetime
from Domain.registration import EventParticipants

class RegistrationService:
    """
    Manages the registration to different events
    """
    def __init__(self, registration_repo: Repository, person_repo: Repository, event_repo: Repository, validator: RegistrationValidation):
        self._reg_repo = registration_repo
        self._person_repo = person_repo
        self._event_repo = event_repo
        self._validator = validator

    def enroll(self, registration_id: int, person_id: int, event_id: int):
        """
        Enrolls an existing person to an existing event
        """
        registration = Registration(registration_id, person_id, event_id)
        self._validator.validate(registration)

        # verific sa existe eventu si persoana
        self._person_repo.find_by_id(person_id)
        self._event_repo.find_by_id(event_id)
        for reg in self._reg_repo.get_all():
            if reg.get_person_id() == person_id and reg.get_event_id() == event_id:
                raise DuplicateIDException("This person is already enrolled to this event.")

        self._reg_repo.add(registration)
        return registration

    def get_all_registrations(self):
        return self._reg_repo.get_all()

    def delete_person(self, person_id: int):
        """
        Deletes a person and all its registrations
        """
        self._person_repo.delete(person_id)
        for reg in self._reg_repo.get_all():
            if reg.get_person_id() == person_id:
                self._reg_repo.delete(reg.get_id())

    def delete_event(self, event_id: int):
        """
        Deletes an event and all its registrations
        """
        self._event_repo.delete(event_id)
        for reg in self._reg_repo.get_all():
            if reg.get_event_id() == event_id:
                self._reg_repo.delete(reg.get_id())

    def get_events_for_person(self, person_id: int):
        """
        returns a list of all the events a person is registered to, sorted alphabetically
        by description, then chronologically by date
        """
        self._person_repo.find_by_id(person_id)

        person_events = []
        for reg in self._reg_repo.get_all():
            if reg.get_person_id() == person_id:
                event = self._event_repo.find_by_id(reg.get_event_id())
                person_events.append(event)

        person_events.sort(
            key=lambda events: (
                event.get_description().lower(),
                datetime.strptime(event.get_date(), "%d-%m-%Y")
            )
        )

        return person_events

    def max_registrations(self):
        """
        finds the person with the most registrations
        """
        all_regs = self._reg_repo.get_all()
        if not all_regs:
            return []
        event_count = {}
        for reg in all_regs:
            person_id = reg.get_person_id()
            if person_id not in event_count:
                event_count[person_id] = 1
            else:
                event_count[person_id] = event_count[person_id] + 1

        max_events = max(event_count.values())

        result = []
        for person_id, count in event_count.items():
            if count == max_events:
                person = self._person_repo.find_by_id(person_id)
                result.append(person)

        return result

    def events_with_most_participants(self):
        """
        returns a list of the first 20% events with the most participants
        """

        all_events = self._event_repo.get_all()
        if not all_events:
            return []
        participants_count = {}
        for event in all_events:
            participants_count[event.get_id()] = 0

        for reg in self._reg_repo.get_all():
            event_id = reg.get_event_id()
            if event_id in participants_count:
                participants_count[event_id] += 1

        result = []
        for event in all_events:
            count = participants_count[event.get_id()]
            event_part = EventParticipants(event.get_description(), count)
            result.append(event_part)
        result.sort(key=lambda event_part: event_part.get_participant_count(), reverse=True)

        limit = max(1, len(result) // 5)
        return result[:limit]

    def events_with_no_participants(self):
        all_events = self._event_repo.get_all()
        if not all_events:
            return []

        participation_count = {}
        for event in all_events:
            participation_count[event.get_id()] = 0

        for reg in self._reg_repo.get_all():
            event_id = reg.get_event_id()
            participation_count[event_id] += 1

        result = []
        for event in all_events:
            count = participation_count[event.get_id()]
            if count == 0:
                result.append(event)

        return result



