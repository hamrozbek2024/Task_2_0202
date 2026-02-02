class Song:
    def __init__(self, title, artist):
        self.title = title
        self.artist = artist
        self.played = 0

    def play(self):
        self.played += 1


class Playlist:
    def __init__(self, name):
        self.name = name
        self.songs = []

    def add_song(self, song):
        self.songs.append(song)

    def play_song(self, index):
        song = self.songs[index]
        song.play()
        print("Hozir ijro etilmoqda:", song.title)

    def show(self):
        for i, s in enumerate(self.songs):
            print(i, s.title, "-", s.artist, "|", s.played)


pl = Playlist("My Playlist")

while True:
    print("\n1.Qo‘shiq 2.Play 3.Ro‘yxat 0.Exit")
    c = input(">>> ")

    if c == "1":
        pl.add_song(Song(input("Nomi: "), input("Ijrochi: ")))
    elif c == "2":
        pl.play_song(int(input("Index: ")))
    elif c == "3":
        pl.show()
    elif c == "0":
        break
