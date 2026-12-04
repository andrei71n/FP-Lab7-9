from Repository.repository import Repository

class FileRepository(Repository):
    """
    generic repository that manages entities in a file
    """
    def __init__(self, filename: str, line_to_entity, entity_to_line):
        super().__init__()
        self._filename = filename
        self._line_to_entity = line_to_entity
        self._entity_to_line = entity_to_line
        self._load_from_file()

    def _load_from_file(self):
        try:
            with open(self._filename, "r") as file:
                for line in file:
                    line = line.strip()
                    if not line:
                        continue
                    entity = self._line_to_entity(line)
                    super().add(entity)
        except FileNotFoundError:
            with open(self._filename, "w"):
                pass

    def _save_to_file(self):
        with open(self._filename, "w") as file:
            for entity in self.get_all():
                file.write(self._entity_to_line(entity) + '\n')

    def add(self, entity):
        super().add(entity)
        self._save_to_file()

    def delete(self, entity_id):
        super().delete(entity_id)
        self._save_to_file()

    def update(self, entity):
        super().update(entity)
        self._save_to_file()

