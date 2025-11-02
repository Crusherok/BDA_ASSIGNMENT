import gevent.monkey
gevent.monkey.patch_all()

from flask import Flask, jsonify
from cassandra.cluster import Cluster

app = Flask(__name__, static_folder='static')

# --- Connect to Cassandra ---
try:
    cluster = Cluster(['127.0.0.1'])  # Assumes Cassandra is on localhost
    session = cluster.connect('music_analytics')
    print("Connected to Cassandra cluster.")
except Exception as e:
    print(f"Failed to connect to Cassandra: {e}")
    cluster = None
    session = None

@app.route('/dashboard')
def dashboard():
    return app.send_static_file('index.html')

@app.route('/')
def home():
    return "Music Analytics API is running! Visit <a href='/dashboard'>/dashboard</a> for the web UI."

@app.route('/api/top-songs')
def get_top_songs():
    if not session:
        return jsonify({"error": "Database connection failed"}), 500

    query = "SELECT rank, song, play_count FROM top_songs"
    rows = session.execute(query)
    return jsonify([{"rank": row.rank, "song": row.song, "play_count": row.play_count} for row in rows])

@app.route('/api/artists')
def get_artists():
    if not session:
        return jsonify({"error": "Database connection failed"}), 500

    query = "SELECT artist FROM artist_popularity_by_week"
    rows = session.execute(query)
    artists = list(set(row.artist for row in rows))
    return jsonify(sorted(artists))

@app.route('/api/artist-stats/<artist_name>')
def get_artist_stats(artist_name):
    if not session:
        return jsonify({"error": "Database connection failed"}), 500

    query = "SELECT week_start, artist, play_count FROM artist_popularity_by_week"
    rows = session.execute(query)
    filtered_rows = [row for row in rows if row.artist.lower() == artist_name.lower()]
    if not filtered_rows:
        return jsonify({"error": "Artist not found"}), 404
    return jsonify([{"week_start": str(row.week_start), "artist": row.artist, "play_count": row.play_count} for row in filtered_rows])

if __name__ == '__main__':
    app.run(debug=True, port=5000)
