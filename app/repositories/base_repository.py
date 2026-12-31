from abc import ABC, abstractmethod


class BaseRepository(ABC):
    def __init__(self, cursor):
        self.cursor = cursor

    @abstractmethod
    def get_all(self):
        pass

    @abstractmethod
    def get_by_id(self, id):
        pass
