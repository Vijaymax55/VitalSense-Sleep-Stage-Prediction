import pandas as pd
import os

# Define the path to the folder containing the CSV files
folder_path = "/Users/vijayprakash/Downloads/Codes/Sleep_cycle/sleep_mat_data"

# Initialize an empty DataFrame to store the merged data
merged_data = pd.DataFrame()

# Iterate through the CSV files in the folder and concatenate them horizontally
for file in os.listdir(folder_path):
    if file.endswith('.csv'):
        file_path = os.path.join(folder_path, file)
        df = pd.read_csv(file_path)  # Read each CSV file into a DataFrame
        merged_data = pd.concat([merged_data, df], axis=0)  # Concatenate along rows

# Convert the "Timestamp" column to datetime format
merged_data['Time'] = pd.to_datetime(merged_data['Time'], format='%H:%M:%S')

# Add 12 hours to each value in the "Timestamp" column
merged_data['Time'] = merged_data['Time'] + pd.to_timedelta('12 hours')

# Format the "Timestamp" column as HH:mm:ss
merged_data['Time'] = merged_data['Time'].dt.strftime('%H:%M:%S')

# Merge df1 and merged_data on "Time" column
df1_path = "/Users/vijayprakash/Downloads/Codes/Sleep_cycle/SleepCycle_m_18-10-2023_11-56_1697610384.csv"
df1 = pd.read_csv(df1_path)

master_data = pd.merge(df1, merged_data, on="Time", how="inner")

# Save the merged data to a CSV file
master_data.to_csv("SC_master_data1.csv", index=False)
