
#Created variables that will be used in the program. These variables will be used to store information about the artist and their latest song. The variables will be used to display information about the artist and their latest song.

artist_name = input("What is your artist name? ")
latest_song = input("What is the title of your latest song? ")
bpm = int(input("What is the bpm of your song? "))
song_duration = int(input("What is your songs duration in seconds? "))
song_complete = bool(input("Is your song completed? "))

#Created variables that were static for testing purposes. Uncomment the below code to use them instead of the input function.

"""
artist_name = "John Doe"
latest_song = "My Latest Hit"
bpm = 120
song_duration = 180
song_complete = True
"""
#printing all the information that was inputted by the user. This will be used to display information about the artist and their latest song.

print("----------------------------------")

print("Artist Name: " + artist_name)    
print(type(artist_name))
print("Latest Song: " + latest_song)
print(type(latest_song))
print(f"BPM: {bpm}")
print(type(bpm))
print(f"Song Duration: {song_duration}")
print(type(song_duration))
print(f"Song Complete: {song_complete}")
print(type(song_complete))
