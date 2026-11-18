def seconds_to_minutes(seconds):
    """
    Convert seconds to minutes.

    Parameters:
    seconds (int): The number of seconds to convert.

    Returns:
    float: The equivalent number of minutes.
    """
    if seconds < 0:
        raise ValueError("Seconds cannot be negative.")
    
    minutes = round(seconds / 60 , 2)
    print(f"Your song length is {minutes} minutes.")
    return minutes

seconds=int(input("Enter your song length in seconds: "))
seconds_to_minutes(seconds)
