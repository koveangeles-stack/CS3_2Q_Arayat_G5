# Kobe Chanrec R. Angeles - Playlist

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
    
class MyPlaylist(Playlist):
    
    def __init__(self):
        self.songs  = []
        
    def add(self, song):
        self.songs.append(song)
        
    def getBy(self, title):
        for song in self.songs:
            if song.title.lower() == title.lower():
                return song
        return None

    def getAll(self):
        return self.songs

    def removeBy(self, title):
        for song in self.songs:
            if song.title.lower() == title.lower():
                self.songs.remove(song)
                return True
        return False

    def count(self):
        return len(self.songs)