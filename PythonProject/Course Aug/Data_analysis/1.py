import pandas as pd

# Load CSV file
df = pd.read_csv("sample_sensor_data.csv")

# Show first 5 rows
print(df.head())

df["timestamp"] = pd.to_datetime(df["timestamp"])

df["temperature"] = df["temperature"].fillna(df["temperature"].mean())
df["humidity"] = df["humidity"].fillna(df["humidity"].mean())

df = df.drop_duplicates()

df = df.sort_values(by=["timestamp", "sensor_id"]).reset_index(drop=True)

df["date"] = df["timestamp"].dt.date

daily_avg = df.groupby(["date", "sensor_id"]).agg(
    avg_temp=("temperature", "mean"),
    avg_hum=("humidity", "mean")
).reset_index()

print(daily_avg.head())

