class Person:
    """
        Abstract type of data for a person
        Domain: person_id (int > 0), name (string), address (string)
    """
    def __init__(self, person_id: int, name: str, address: str):
        self._person_id = person_id
        self._name = name
        self._address = address

    def __str__(self):
        return f"ID: {self._person_id} | Name: {self._name} | Address: {self._address}"

    def get_id(self):
        return self._person_id

    def get_name(self):
        return self._name

    def get_address(self):
        return self._address

    def set_name(self, new_name: str):
        self._name = new_name

    def set_address(self, new_address: str):
        self._address = new_address

    def __eq__(self, other: object):
        if not isinstance(other, Person):
            return False
        return self._person_id == other.get_id()