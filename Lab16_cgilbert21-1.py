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

    for index, column_header in enumerate(header_row):
        print(index, column_header)