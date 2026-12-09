# Basic 2: Move through a playlist and wrap to the beginning
songs = ["Song A", "Song B", "Song C"]
index = 0

for _ in range(8):
    print("Now playing:", songs[index])
    index = (index + 1) % len(songs)
