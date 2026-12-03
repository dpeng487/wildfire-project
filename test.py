import pandas as pd
from pathlib import Path

folder = Path(__file__).parent #the folder this script is in, so the csv is found no matter where you run it from
data = pd.read_csv(folder / "simi_valley_pm25_nov2024.csv") #stores the table into a variable called data

print(data.head(8)) #shows the first 8 rows
print(list(data.columns)) #lists the names of all the columns


print(f"\nAverage PM2.5: {data['pm2.5'].mean():.2f}") # avg
print("Highest PM2.5:", data["pm2.5"].max()) #maximum
print("Lowest PM2.5:", data["pm2.5"].min()) #minimum

import matplotlib.pyplot as plt

data["date"] = pd.to_datetime(data["date"]) #changes the data column into real dates python can understand

fig, (line_graph, bar_graph) = plt.subplots(1, 2, figsize=(13, 5)) #one window with two graphs side by side, so closing it once ends the program

line_graph.plot(data["date"], data["pm2.5"], marker="o") #puts a dot on each point
line_graph.axvline(pd.Timestamp("2024-11-06"), color="red", linestyle="--", label="Mountain Fire starts") #marks the day the fire started
line_graph.legend() #shows the label for the red line
line_graph.set_xlabel("Date") #titles the x axis date
line_graph.set_ylabel("PM2.5 (µg/m³)") #titles the y axis with pm2.5 and its units
line_graph.set_title("Simi Valley Air Quality During the Mountain Fire (Nov 2024)") #titles the graph
line_graph.tick_params(axis="x", rotation=45) #tilts the dates so they are easier to read



period_averages = data.groupby("period")["pm2.5"].mean().reindex(["before", "during", "after"]) #puts the periods in time order instead of alphabetical

print("\nAverage PM2.5 by period:")

for period, average in period_averages.items():
    print(f"{period.capitalize()}: {average:.2f}")
print("\n")


period_averages.plot(kind="bar", ax=bar_graph) #draws the bar chart on the right side of the same window
bar_graph.set_xlabel("Fire Period")
bar_graph.set_ylabel("Average PM2.5 (µg/m³)")
bar_graph.set_title("PM2.5 Before, During, and After the Mountain Fire")
bar_graph.tick_params(axis="x", rotation=0)

plt.tight_layout() #automatically fixes spacing
plt.show() #displays the window; the program ends when you close it
  
