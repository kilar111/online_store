from app.database.connection import transaction


class StoreError(Exception):
    def __init__(self, code, message):
        self.code = code
        super().__init__(message)


def require(record, name):
    if record is None:
        raise StoreError(404, f"{name} not found")
    return record


class CrudService:
    def __init__(self, repository, name):
        self._repository = repository
        self._name = name

    def validate(self, cursor, data):
        """Override when a resource needs extra database checks."""

    def create(self, data):
        with transaction() as cursor:
            self.validate(cursor, data)
            return self._repository(cursor).create(data)

    def get_all(self):
        with transaction() as cursor:
            return self._repository(cursor).get_all()

    def get_by_id(self, id):
        with transaction() as cursor:
            return require(self._repository(cursor).get_by_id(id), self._name)

    def update(self, id, data):
        with transaction() as cursor:
            self.validate(cursor, data)
            return require(self._repository(cursor).update(id, data), self._name)

    def delete(self, id):
        with transaction() as cursor:
            require(self._repository(cursor).delete(id), self._name)
