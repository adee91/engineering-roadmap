
#creatomg a program that converts seconds into minutes. The program will ask the user for the data and then convert it and display the data in minutes

seconds = int(input("Enter in the songs duration in seconds: "))
minutes = seconds // 60
remaining_seconds = seconds % 60
print(f"The song duration is {minutes} minutes and {remaining_seconds} seconds.")

