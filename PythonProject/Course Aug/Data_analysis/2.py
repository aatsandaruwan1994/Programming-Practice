import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Load CSV
df = pd.read_csv("sample_sensor_data.csv")
print("Original data:\n", df.head())

# Step 2: Reshape wide → long (if your sensors are separate columns)
# If your CSV is already long, skip this step
# Suppose sensor columns are named 'Sensor1', 'Sensor2', 'Sensor3'
sensor_columns = [col for col in df.columns if col.startswith("Sensor")]
df_long = pd.melt(
    df,
    id_vars=["timestamp"],      # keep timestamp as identifier
    value_vars=sensor_columns,  # columns to reshape
    var_name="Sensor",
    value_name="Temperature"
)

print("\nLong format data:\n", df_long.head())

# Step 3: Clean data
df_long["timestamp"] = pd.to_datetime(df_long["timestamp"])
df_long["Temperature"] = df_long["Temperature"].fillna(df_long["Temperature"].mean())
df_long = df_long.drop_duplicates()
df_long = df_long.sort_values(by=["timestamp", "Sensor"]).reset_index(drop=True)

# Step 4: Add date column for daily aggregation
df_long["date"] = df_long["timestamp"].dt.date

# Step 5: Calculate daily averages per sensor
daily_avg = df_long.groupby(["date", "Sensor"]).agg(
    avg_temp=("Temperature", "mean")
).reset_index()
print("\nDaily averages:\n", daily_avg.head())

# Step 6: Plot temperature over time for each sensor
for sensor in df_long["Sensor"].unique():
    sensor_data = df_long[df_long["Sensor"] == sensor]
    plt.plot(sensor_data["timestamp"], sensor_data["Temperature"], label=sensor)

plt.xlabel("Time")
plt.ylabel("Temperature (°C)")
plt.title("Temperature Over Time")
plt.legend()
plt.show()

# Step 7: Export results to Excel
df_long.to_excel("sensor_data_long.xlsx", index=False)
daily_avg.to_excel("daily_avg.xlsx", index=False)

# Optional: Export both sheets in one Excel file
with pd.ExcelWriter("sensor_analysis.xlsx") as writer:
    df_long.to_excel(writer, sheet_name="Long Data", index=False)
    daily_avg.to_excel(writer, sheet_name="Daily Averages", index=False)
