'''
Henry Petzinger
IS 303 - A05

Playlist System
This program models a music playlist that holds a collection of songs.
It demonstrates object-oriented programming using two classes connected
through composition.

Inputs:
- Song title, artist, and duration in seconds (hardcoded for demonstration)

Processes:
- Song class: stores a song's title, artist, and duration in seconds;
  can check if a song is longer than 5 minutes; can format the duration
  as a readable minutes:seconds string; can display itself as a string
- Playlist class: stores a list of Song objects; can add a song to the list;
  can remove a song by title; can calculate the total duration of all songs;
  can find the longest song; can display the full playlist as a string

Outputs:
- Full playlist display with each song's info
- Total duration of the playlist in minutes and seconds
- The longest song in the playlist
- Updated playlist after a song is removed
'''



class Song:
    def __init__(self, title, artist, duration):
        self.title = title
        self.artist = artist
        self.duration = duration  # duration in seconds


    def is_long(self):
        """Return True if the song is longer than 5 minutes (300 seconds)."""
        return self.duration > 300

    def get_duration_str(self):
        """Return the duration formatted as minutes:seconds."""
        minutes = self.duration // 60
        seconds = self.duration % 60
        return f"{minutes}:{seconds:02d}"



    def __str__(self):
        label = "long" if self.is_long() else "short"
        return f'"{self.title}" by {self.artist} ({self.get_duration_str()}, {label})'


class Playlist:
    def __init__(self, name):
        self.name = name
        self.songs = []

    def add_song(self, song):
        """Add a Song object to the playlist."""
        self.songs.append(song)

    def remove_song(self, title):
        """Remove a song from the playlist by title. Returns True if found and removed."""
        for song in self.songs:
            if song.title == title:
                self.songs.remove(song)
                return True
        return False

    def get_total_duration(self):
        """Return the total duration of all songs in the playlist in seconds."""
        if len(self.songs) == 0:
            return 0
        total = 0
        for song in self.songs:
            total = total + song.duration
        return total

    def find_longest(self):
        """Return the Song object with the longest duration."""
        if len(self.songs) == 0:
            return None
        longest = self.songs[0]
        for song in self.songs:
            if song.duration > longest.duration:
                longest = song
        return longest

    def __str__(self):
        header = f"Playlist: {self.name} ({len(self.songs)} songs)"
        song_list = ""
        for song in self.songs:
            song_list = song_list + f"\n  - {song}"
        return header + song_list


# --- Main Flow ---


my_playlist = Playlist("Road Trip Mix")

my_playlist.add_song(Song("Bohemian Rhapsody", "Queen", 355))
my_playlist.add_song(Song("Imagine", "John Lennon", 183))
my_playlist.add_song(Song("Hotel California", "Eagles", 391))
my_playlist.add_song(Song("Blinding Lights", "The Weeknd", 200))

print(my_playlist)

total_seconds = my_playlist.get_total_duration()
total_minutes = total_seconds // 60
remaining_seconds = total_seconds % 60
print(f"\nTotal duration: {total_minutes}:{remaining_seconds:02d}")

longest = my_playlist.find_longest()
print(f"Longest song: {longest.title} by {longest.artist} ({longest.get_duration_str()})")

print("\nRemoving 'Imagine' from the playlist...")
my_playlist.remove_song("Imagine")

print(my_playlist)