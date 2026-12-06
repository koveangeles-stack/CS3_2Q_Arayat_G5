# Pineda - song.py
class Song:
    def __init__(self, title, artist, album, genre, duration):
        self.title = title
        self.artist = artist
        self.album = album
        self.genre = genre
        self.duration = duration
        
    def __str__(self):
        return f"{self.title} - {self.artist}"
