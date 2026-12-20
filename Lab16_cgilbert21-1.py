"""
Program Name: Ohio Unemployment Data
Author: Claude Gilbert
Purpose: Read Ohio unemployment data from a CSV file and display the data using a line graph.
Starter Code: No starter code used.
Date: December 6, 2026
"""

import matplotlib.pyplot as plt
import csv
from datetime import datetime

filename = 'OHUR.csv'

with open(filename) as f:
    reader = csv.reader(f)
    header_row = next(reader)

    # Identify the column indexes.
    for index, column_header in enumerate(header_row):
        if column_header == 'DATE':
            date_index = index
        elif column_header == 'OHUR':
            rate_index = index

    # Extract dates and unemployment rates.
    dates = []
    unemployment_rates = []

    for row in reader:
        try:
            current_date = datetime.strptime(row[date_index], '%Y-%m-%d')
            unemployment_rate = float(row[rate_index])
        except ValueError:
            continue
        else:
            dates.append(current_date)
            unemployment_rates.append(unemployment_rate)

# Plot the unemployment data.
plt.style.use('seaborn-v0_8-darkgrid')
fig, ax = plt.subplots()

ax.plot(dates, unemployment_rates, color='blue')

# Format the plot.
ax.set_title("Ohio Unemployment (by Month): 1976 - 2022",
             fontsize=16)
ax.set_xlabel("Date", fontsize=12)
ax.set_ylabel("Unemp Rate", fontsize=12)
ax.tick_params(labelsize=10)

# Save the plot as an image.
plt.tight_layout()
plt.savefig('ohio_unemployment.png')

plt.show()