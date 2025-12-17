import requests
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime, timedelta
import os

longitude = -0.743370
latitude = 9.427720
# Calculate dates for the past week
today = datetime.now()  
week_ago = today - timedelta(days=7)

# Format dates as strings for API (YYYY-MM-DD)
start_date = week_ago.strftime("%Y-%m-%d")
end_date = today.strftime("%Y-%m-%d")

# get paris weather for the past week
url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&hourly=temperature_2m&start_date={start_date}&end_date={end_date}&timezone=Europe%2FBerlin"

response = requests.get(url)
data = response.json()
print(data)


# --------------------------------# Data Processing with Pandas --------------------------------#
#extract daily data
daily_temps = data['hourly']

#create a dataframe
df = pd.DataFrame({
    'date': daily_temps['time'],
    'max_temp': daily_temps['temperature_2m'],
    'min_temp': daily_temps['temperature_2m']
})


# convert date column to datetime
df['date'] = pd.to_datetime(df['date'])

print(df)

#Create the plot 
plt.figure(figsize=(10, 5))
plt.plot(df['date'], df['max_temp'], marker='o', label='Max Temp (°C)', color='r')
plt.plot(df['date'], df['min_temp'], marker='o', label='Min Temp (°C)', color='b')


## Add labels and title 
plt.title('Daily Temperature in Tamale (Past Week)')
plt.xlabel('Date')
plt.ylabel('Temperature (°C)')
plt.legend()

#Rotate x-labels for better readability
plt.xticks(rotation=45)
plt.tight_layout()

#Save the plot as an image
plt.savefig('data/Tamale_weekly_temperature.png')
# Show the plot
plt.show()


#Create data folder if it doesn't exist
if not os.path.exists('data'):
    os.makedirs('data')

# Save the DataFrame as a CSV file
df.to_csv('data/paris_weekly_temperature.csv', index=False)



