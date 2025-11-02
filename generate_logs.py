import json
import random
from datetime import datetime, timedelta

users = [f"U{i}" for i in range(1, 101)]
songs_artists = [
    ("Blinding Lights", "The Weeknd"),
    ("Levitating", "Dua Lipa"),
    ("Stay", "The Kid LAROI"),
    ("As It Was", "Harry Styles"),
    ("Heat Waves", "Glass Animals"),
    ("Bad Habits", "Ed Sheeran"),
    ("Easy On Me", "Adele"),
    ("Shivers", "Ed Sheeran"),
    ("Cold Heart", "Elton John & Dua Lipa"),
    ("About Damn Time", "Lizzo")
]

start_date = datetime(2025, 10, 1)
with open("listening_logs.json", "w") as f:
    for _ in range(5000):
        user = random.choice(users)
        song, artist = random.choice(songs_artists)
        ts = start_date + timedelta(days=random.randint(0, 30), seconds=random.randint(0, 86400))
        duration = random.randint(120, 300)
        log = {
            "user_id": user,
            "song": song,
            "artist": artist,
            "timestamp": ts.isoformat(),
            "duration_sec": duration
        }
        f.write(json.dumps(log) + "\n")

print("✅ Generated listening_logs.json")