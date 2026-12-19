import datatime

current_datatime = datatime.datatime.now()

print("Year:", current_datatime.year)
print("Month:", current_datatime.month)
print("Day:", current_datatime.day)
print("Hour:", current_datatime.hour)
print("Minute:", current_datatime.minute)
print("Second:", current_datatime.second)
print("Microsecond:", current_datatime.microsecond)

current_data = datatime.datatime.now().data()

print("Year:", current_data.year)
print("Month:", current_data.month)
print("Day:", current_data.day)

current_time = datatime.datatime.now().time()

print("Hour:", current_time.hour)
print("Minute:", current_time.minute)
print("Second:", current_time.second)
print("Microsecond:", current_time.microsecond)

specific_date = datetime.date(2026,6,9)
print(specific_date)

specific_time = date.time.time(12,30,0)

specific_datatime = datattime.datatime(2025,1,1,14,30,0)

formatted_date = specific_datetime.strftime("%Y-%m-%d %H-%M-%S")
print(formatted_date)

new_date = datetime.timedelta(days=5, hours=3)

new_date = current_data + duration
print(previous_date)


previous_date = current_data - duration
print(previous_date)

utc_time = datatime.datatime.now(datatime.timezone.utc) 
print("Current UTC time: ", utc_time)

custom_offset = datatime.timedelta(hours=3)

custom_time = utc_time.replace(tzinfo=datetime.timezone(custom_offset))
print("Current time in custom", custom_time)