
# Sotto - main.py

from Playlist import MyPlaylist
from Song import Song

playlist = MyPlaylist()  

while True:
    print("\n===== MUSIC PLAYLIST =====")
    print("[1] Add Song")
    print("[2] Search Song")
    print("[3] Display All Songs")
    print("[4] Remove Song")
    print("[5] Count Songs")
    print("[6] Exit")

    choice = input("\nEnter your  choice: ")

    if choice == "1":
        print("\n--- ADD SONG ---")

        title = input("Song Title: ")
        artist = input("Artist: ")
        album = input("Album: ")
        genre = input("Genre: ")
        duration = input("Duration: ")

        song = Song(title, artist, album,  genre, duration)
        playlist.add(song)
      
    elif  choice == "2":
        print("\n--- SEARCH SONG ---")

        title = input("Enter song title: ")
        song =  playlist.getBy(title)

        if song:
            print("\nSong Found!")
            print(song)
            print("Album:", song.album)
            print("Genre:", song.genre)
            print("Duration:", song.duration)
        else:
            print("Song not found.")

    elif choice == "3":
        print("\n--- YOUR PLAYLIST ---")

        songs  =  playlist.getAll()

        if songs:
            for song in songs:
                print(song)
        else:
            print("Your playlist is empty.")

    elif choice == "4":
        print("\n--- REMOVE SONG ---")

        title = input("Enter song title to remove: ")

        if playlist.removeBy(title):
            print("Song removed successfully!")
        else:
            print("Song not found.")

    elif choice == "5":
        print("\n--- PLAYLIST COUNT ---")
        print("Total songs:", playlist.count())

    elif choice == "6":
        print("\nThank you for using Music Playlist!")
        break

    else:
        print("Invalid choice. Please try again.")
