from Repository.exceptions import EntityNotFoundException, DuplicateIDException

class Repository:
    """
    Responsible with storing data in memory
    """

    def __init__(self):
        self._entities = {}

    def add(self, entity):
        """
        Adds an entity in the repository
        If the entity already exists, the program throws DuplicateIDException
        """
        entity_id = entity.get_id()
        if entity_id in self._entities:
            raise DuplicateIDException(f"The element with the ID {entity_id} already exists.")
        self._entities[entity_id] = entity

    def find_by_id(self, entity_id: int):
        """
        Finds the entity by its ID
        If the entity does not exist the program throws EntityNotFoundException
        """
        if entity_id not in self._entities:
            raise EntityNotFoundException("Entity not found!")
        return self._entities[entity_id]

    def update(self, entity):
        """
        Updates the entity based on its ID
        If the entity does not exist, the program throws EntityNotFoundException
        """
        entity_id = entity.get_id()
        if entity_id not in self._entities:
            raise EntityNotFoundException("Entity not found!")
        self._entities[entity_id] = entity

    def delete(self, entity_id: int):
        """
        Deletes the entity based on its ID
        If the entity does not exist, the program throws EntityNotFoundException
        """
        if entity_id not in self._entities:
            raise EntityNotFoundException("Entity not found!")
        del self._entities[entity_id]

    def get_all(self):
        """
        Returns a list with all the saved entities
        """
        return list(self._entities.values())

    def __len__(self):
        """
        Returns the number of saved entities
        """
        return len(self._entities)