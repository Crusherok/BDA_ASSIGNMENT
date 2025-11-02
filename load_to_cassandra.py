# --- MUST be the VERY FIRST lines in the file ---
import os
import gevent.monkey
gevent.monkey.patch_all()
# Now import
import csv
from cassandra.cluster import Cluster

# Rest of your code (unchanged)
cluster = Cluster(['127.0.0.1'])
session = cluster.connect()

session.execute("""
    CREATE KEYSPACE IF NOT EXISTS music_analytics 
    WITH replication = {'class': 'SimpleStrategy', 'replication_factor': 1}
""")
session.set_keyspace('music_analytics')

session.execute("""
    CREATE TABLE IF NOT EXISTS top_songs (
        rank int PRIMARY KEY,
        song text,
        play_count int
    )
""")

session.execute("""
    CREATE TABLE IF NOT EXISTS artist_popularity_by_week (
        week_start date,
        artist text,
        play_count int,
        PRIMARY KEY (week_start, artist)
    )
""")

# Load top_songs
top_songs_file = "output/top_songs.csv"

with open(top_songs_file, newline='', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for i, row in enumerate(reader, 1):
        session.execute(
            "INSERT INTO top_songs (rank, song, play_count) VALUES (%s, %s, %s)",
            (i, row['song'], int(row['count']))
        )

# Load artist_by_week
artist_file = "output/artist_by_week.csv"

with open(artist_file, newline='', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        session.execute(
            "INSERT INTO artist_popularity_by_week (week_start, artist, play_count) VALUES (%s, %s, %s)",
            (row['week_start'], row['artist'], int(row['count']))
        )

print("✅ Data loaded into Cassandra!")
cluster.shutdown()