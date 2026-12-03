class Event:
    """
    Abstract type of data for an event
    Domain:
        - event_id: int > 0
        - date: string, format "DD-MM-YYYY"
        - time: string, format "HH:MM"
        - description: string
    event_id, date and time are valid data
    """
    def __init__(self, event_id: int, date: str, time: str, description: str):
        self._event_id = event_id
        self._date = date
        self._time = time
        self._description = description

    def get_id(self):
        return self._event_id

    def get_date(self):
        return self._date

    def get_time(self):
        return self._time

    def get_description(self):
        return self._description

    def set_date(self, new_date: str):
        self._date = new_date

    def set_time(self, new_time: str):
        self._time = new_time

    def set_description(self, new_description: str):
        self._description = new_description

    def __str__(self):
        return f"Event ID: {self._event_id} | Date: {self._date} | Time: {self._time} | Description: {self._description}"

    def __eq__(self, other: object):
        if not isinstance(other, Event):
            return False
        return self._event_id == other.get_id()