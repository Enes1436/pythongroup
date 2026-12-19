from datetime import datetime, timedelta

# 1. get the current date and time
now = date time.now()

print("Year:", current_datatime.year)
print("Month:", current_datatime.month)
print("Day:", current_datatime.day)
print("Hour:", current_datatime.hour)
print("Minute:", current_datatime.minute)
print("Second:", current_datatime.second)
print("Microsecond:", current_datatime.microsecond)

# 2. calculate 100 days in the future and past
future_date = now + timedelta(days=100)
past_date = now + timedelta(days=100)

print("\n100 days in the future:", future_date)
print("\n100 days in the past:", past_date)

# 3. create a specific datetime object
specific_date = datetime(2026,12,18,7,0,0)

print("\nspecific date:", specific_date)

# 4. write formatted dates to a text file

with open("formatted_dates.txt", "w") as file:
    file.write("current date:" + now.strftime("%y-%m-%d %h:%m-%s") + "\n")

