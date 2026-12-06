from abc import ABC, abstractmethod

class Playlist(ABC):

    def __init__(self):
        self.songs = ()

    @abstractmethod
    def add(self, song):
        pass

    @abstractmethod
    def getBy(self, title):
        pass

    @abstractmethod
    def getAll(self):
        pass

    @abstractmethod
    def removeBy(self, title):
        pass

    @abstractmethod
    def count(self):
        pass
  