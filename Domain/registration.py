class Registration:
    """
    Abstract type of data for a registration
    """
    def __init__(self, registration_id: int, person_id: int, event_id: int):
        self._id = registration_id
        self._person_id = person_id
        self._event_id = event_id

    def get_id(self):
        return self._id

    def get_person_id(self):
        return self._person_id

    def get_event_id(self):
        return self._event_id

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Registration):
            return False
        return self._id == other._id

    def __str__(self) -> str:
        return f"Registration ID: {self._id} | Person ID: {self._person_id} | Event ID: {self._event_id}"

class EventParticipants:
    def __init__(self, description: str, participant_count: int):
        self._description = description
        self._participant_count = participant_count

    def get_description(self):
        return self._description

    def get_participant_count(self):
        return self._participant_count

    def __str__(self):
        return f"Event: {self._description} | Participants: {self._participant_count}"