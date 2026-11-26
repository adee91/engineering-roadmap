
#creating a program that prints a list of bpms and then prints the average bpm of the list.

bpm_list = [69, 100, 90, 95, 66, 69, 75, 77, 120, 69, 88]

for bpm in bpm_list:
    print(bpm)

total_avg = sum(bpm_list) // len(bpm_list)
print(f"The average bpm of the list is: {total_avg}")

