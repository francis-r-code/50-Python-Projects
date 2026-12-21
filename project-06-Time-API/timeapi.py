# Project 6: Time API
import requests

# Setup variables
timezone = -15
valid_time_zone = False

# Call API based on user specified UTC offset amount, prevent invalid input
while valid_time_zone == False:
    try:
        timezone = int(input("Enter a number between -12 and 14 for the UTC time offset: "))
        if timezone < -12 or timezone > 14:
            print("Invalid number. Try again.")
        else:
            valid_time_zone = True
    except TypeError, ValueError:
        print("Please enter a number between -14 and 12.")
if timezone > 0:
    r = requests.get(f"https://timeapi.io/api/v1/timezone/zone", params={"timeZone": f"Etc/GMT{-timezone}"})
else:
    r = requests.get(f"https://timeapi.io/api/v1/timezone/zone", params={"timeZone": f"Etc/GMT+{-timezone}"})

# Quits when HTTP/API errors occur
if r.status_code == 200:
    time = r.json()["local_time"]
else:
    print(f"An API error (HTTP Error {r.status_code}) occured. Please try again.")
    quit()

# Prints given time
if int(time[11:13]) > 12:
    print(f"Time for UTC offset {timezone}: {int(time[11:13]) - 12}{time[13:16]} P.M.")
else:
    print(f"Time for UTC offset {timezone}: {time[12:16]} A.M.")