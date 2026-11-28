# Import datetime module
import datetime

# Get current date
current_date = datetime.date.today()

# Get current date and time
current_time = datetime.datetime.now()

# Display date and time
print("Current Date:", current_date)
print("Current Time:", current_time)

# Display individual date components
print("Year:", current_date.year)
print("Month:", current_date.month)
print("Day:", current_date.day)

# Display time components
print("Hour:", current_time.hour)
print("Minute:", current_time.minute)

# Display date in formatted form
print("Formatted Date:",
      current_date.strftime("%d-%m-%Y"))

# Calculate date after 10 days
future_date = current_date + datetime.timedelta(days=10)

print("Date After 10 Days:", future_date)