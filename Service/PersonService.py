from Domain.person import Person
from Repository.repository import Repository
from Validation.person_validation import PersonValidator

class PersonService:
    """
    Does the logic for the entities of type Person
    """
    def __init__(self, repository: Repository, validator: PersonValidator):
        self._repo = repository
        self._validator = validator

    def add_person(self, person_id: int, name: str, address: str):
        """
        Creates the object person, validates it then adds it to the repository
        Throws ValidationException if the data is not valid
        Throws DuplicateIDException if the person already exists
        """
        person = Person(person_id, name, address)
        self._validator.validate(person)
        self._repo.add(person)
        return person

    def find_person_by_id(self, person_id: int):
        """
        Searches a person by their id
        Throws EntityNotFoundException if the person does not exist.
        """
        return self._repo.find_by_id(person_id)

    def update_person(self, person_id: int, new_name: str, new_address: str):
        """
        Updates an existent person's data
        Throws ValidationException if the new data is not valid
        Throws EntityNotFoundException if the person does not exist.
        """
        updated_person = Person(person_id, new_name, new_address)
        self._validator.validate(updated_person)
        self._repo.update(updated_person)
        return updated_person

    def delete_person(self, person_id: int):
        """
        Deletes an existent person
        Throws EntityNotFoundException if the person does not exist.
        """
        self._repo.delete(person_id)

    def get_all_people(self):
        """
        Returns a list of all people
        """
        return self._repo.get_all()

    def search_people_by_name(self, name: str):
        """
        Searches and returns a list of people whose name contains the given text.
        """
        clean_name = name.strip().lower()
        matching_people = []
        all_people = self._repo.get_all()
        for person in all_people:
            person_name_lower = person.get_name().lower()
            if clean_name in person_name_lower:
                matching_people.append(person)
        return matching_people

    def search_people_by_address(self, address: str):
        """
        Searches and returns a list of people whose address contains the given text.
        """
        clean_address = address.strip().lower()
        matching_people = []
        all_people = self._repo.get_all()
        for person in all_people:
            person_address_lower = person.get_address().lower()
            if clean_address in person_address_lower:
                matching_people.append(person)
        return matching_people