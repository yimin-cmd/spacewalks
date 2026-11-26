# Import the plotting library for creating the EVA graph.
import matplotlib.pyplot as plt
# Import pandas for reading, cleaning, transforming, and exporting the EVA data.
import pandas as pd

# Data source: https://data.nasa.gov/resource/eva.json (with modifications)
# Open the source JSON file using ASCII encoding.
input_file = open('./eva-data.json', 'r', encoding='ascii')
# Open the destination CSV file using UTF-8 encoding.
output_file = open('./eva-data.csv', 'w', encoding='utf-8') #using csv as standard format for data analysis
# Set the file path where the generated graph will be saved.
graph_file = './cumulative_eva_graph.png'

# Load the JSON data into a pandas DataFrame and convert the date column to date values.
eva_df = pd.read_json(input_file, convert_dates=['date'], encoding='ascii')
# Convert EVA identifiers from their current type to floating-point numbers.
eva_df['eva'] = eva_df['eva'].astype(float)
# Remove rows that do not have a duration or date value.
eva_df.dropna(axis=0, subset=['duration', 'date'], inplace=True)

# Export the cleaned DataFrame to the CSV file without the DataFrame index.
eva_df.to_csv(output_file, index=False, encoding='utf-8')

# Sort the EVA records chronologically from the earliest date to the latest.
eva_df.sort_values('date', inplace=True)

# Convert each duration from HH:MM format into decimal hours.
eva_df['duration_hours'] = eva_df['duration'].str.split(":").apply(lambda x: int(x[0]) + int(x[1])/60)
# Calculate the running total of EVA hours for each record.
eva_df['cumulative_time'] = eva_df['duration_hours'].cumsum()
# Plot cumulative EVA time against date using black circle markers and lines.
plt.plot(eva_df['date'], eva_df['cumulative_time'], 'ko-')
# Label the horizontal axis as the year.
plt.xlabel('Year')
# Label the vertical axis with the cumulative time spent in space.
plt.ylabel('Total time spent in space to date (hours)')
# Adjust the graph layout so labels and elements fit cleanly.
plt.tight_layout()
# Save the completed graph to the configured PNG file.
plt.savefig(graph_file)
# Display the graph in a plot window.
plt.show()