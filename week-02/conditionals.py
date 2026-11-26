
#creating a tempo identifaction program that tells the user if their song is slow, fast, moderate, or very fast based on the bpm of their song. The program will ask the user for the bpm of their song and then tell them if their song is slow, fast, moderate, or very fast.

bpm = int(input("Enter the bpm of your song: "))

if bpm >= 150:
    print("Your song is a very fast tempo")
elif bpm >= 120:
    print("Your song is a fast tempo")
elif bpm <= 79:
    print("Your song is slow tempo")
else:
    print("Your song is a moderate tempo")

