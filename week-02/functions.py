
#creating a program that uses functions to classify bpms into slow, moderate, fast, and very fast

def classify_bpm(bpm):
    if bpm >= 150:
        return ("Your song is very fast tempo")
    elif bpm >= 120:
        return ("Your song is fast tempo")
    elif bpm <= 79:
        return ("Your song is slow tempo")
    else:
        return ("Your song is a moderate tempo")

bpm = int(input("Enter the bpm of your song: "))
print(classify_bpm(bpm))
