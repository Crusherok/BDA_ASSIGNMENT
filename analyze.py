import pandas as pd
from datetime import datetime

# Read local JSON file
df = pd.read_json("listening_logs.json", lines=True)

# Top 10 songs
top_songs = df.groupby('song').size().sort_values(ascending=False).head(10).reset_index(name='count')

# Most active users
active_users = df.groupby('user_id').size().sort_values(ascending=False).head(10).reset_index(name='count')

# Artist popularity by week
df['timestamp'] = pd.to_datetime(df['timestamp'])
df['week_start'] = df['timestamp'].dt.to_period('W').dt.start_time
artist_by_week = df.groupby(['week_start', 'artist']).size().reset_index(name='count')

# Save results as CSV
top_songs.to_csv("output/top_songs.csv", index=False)
active_users.to_csv("output/active_users.csv", index=False)
artist_by_week.to_csv("output/artist_by_week.csv", index=False)

print("✅ Analysis done! Results in /output")