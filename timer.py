import time

time_to_count = input("Insert time to count down (h:m:s) ")
print("To stop the timer, press Ctrl + C")

# Split hours, minutes and seconds
hours, minutes, seconds = time_to_count.split(":")

# Convert strings to integers
hours = int(hours)
minutes = int(minutes)
seconds = int(seconds)

# Loop
while hours != -1 or minutes != 59 or seconds != 59:
    print(f"{hours:02}:{minutes:02}:{seconds:02}")
    seconds = seconds - 1
    time.sleep(1)
    if seconds == -1:
        minutes = minutes - 1
        seconds = 59
        if minutes == -1:
            hours = hours - 1
            minutes = 59
