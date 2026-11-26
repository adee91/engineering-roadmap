
#this program will ask the user for their artst name and song info. Then it will generate an analysis report.

#Classiying bpm function
def classify_bpm(bpm):
    if bpm <= 0:
        return ("Invalid bpm input. Please enter a valid bpm.")
    elif bpm >= 120:
        return ("Your song is fast tempo")
    elif bpm <= 79:
        return ("Your song is slow tempo")
    elif bpm >= 150:
        return ("Your song is very fast tempo")
    else:
        return ("Your song is a moderate tempo")

#user input for artist info
artist_name = input("Enter your artist name? ")
song_title = input("Enterthe title of your latest song? ")
bpm = int(input("Enter the bpm of your song? "))
song_duration = int(input("Enter your song's duration in seconds? "))
print()

#converting song duration from seconds to minutes
minutes = song_duration // 60
remaining_seconds = song_duration % 60

#bpm value error handling
if bpm <= 0:
    print("Invalid bpm input. Please enter a valid bpm.")
else:
    #printing the analysis report
    print("Analysis Report Complete")
    print()
    print("Artist Name: " + artist_name)
    print("Track: " + song_title)
    print(f"The song duration is {minutes} minutes and {remaining_seconds} seconds.")
    print(f"BPM: {bpm}")
    print(classify_bpm(bpm))


