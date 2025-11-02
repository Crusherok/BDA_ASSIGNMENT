# Music Listening Habit Analyzer

A data pipeline project simulating music streaming analytics (like Spotify). Processes user listening logs to compute top songs, active users, and artist popularity by week. Stores results in Apache Cassandra and exposes them via a REST API with a web dashboard.

## Tech Stack
- **Data Processing**: Pandas (simulates Hadoop MapReduce/Spark for aggregations)
- **Storage**: Apache Cassandra (NoSQL for time-series data)
- **API**: Flask (REST endpoints)
- **Frontend**: HTML/JS (simple dashboard)
- **Language**: Python 3.8+

## Prerequisites
- Python 3.8+ (tested on 3.12)
- Apache Cassandra installed and running on `localhost:9042` (download from [cassandra.apache.org](https://cassandra.apache.org), start with `cassandra.bat`)
- Git (for cloning)

## Installation
1. **Clone the Repository**:
   ```
   git clone <your-repo-url>
   cd music-analyzer
   ```

2. **Create Virtual Environment**:
   ```
   python -m venv venv
   ```

3. **Activate Virtual Environment**:
   - Windows: `venv\Scripts\activate`
   - macOS/Linux: `source venv/bin/activate`

4. **Install Dependencies**:
   ```
   pip install -r requirements.txt
   ```

## How to Run
Follow these steps to set up and run the project:

1. **Activate Virtual Environment** (if not already):
   ```
   venv\Scripts\activate  # Windows
   ```

2. **Generate Sample Data** (Optional - already included):
   ```
   python generate_logs.py
   ```
   - Creates `listening_logs.json` with 5,000 fake listens.

3. **Analyze Data**:
   ```
   python analyze.py
   ```
   - Computes top 10 songs, top 10 users, artist popularity by week.
   - Saves CSVs in `output/`.

4. **Load Data into Cassandra**:
   ```
   python load_to_cassandra.py
   ```
   - Inserts results into Cassandra tables.

5. **Run the API and Dashboard**:
   ```
   python app.py
   ```
   - Starts server on http://localhost:5000.
   - Dashboard: http://localhost:5000/dashboard

6. **Access the Dashboard**:
   - Top songs load automatically.
   - Select an artist from dropdown to view weekly stats.

## API Endpoints
- `GET /`: Home message.
- `GET /api/top-songs`: JSON list of top songs.
- `GET /api/artists`: JSON list of artists.
- `GET /api/artist-stats/<artist_name>`: Weekly stats for an artist.
- `GET /dashboard`: Web dashboard.

Example API Response (`/api/top-songs`):
```json
[
  {"rank": 1, "song": "Shivers", "play_count": 532},
  ...
]
```

## Project Structure
```
music-analyzer/
├── analyze.py              # Data processing with pandas
├── app.py                  # Flask API and dashboard
├── generate_logs.py        # Fake data generator
├── load_to_cassandra.py    # Cassandra loader
├── listening_logs.json     # Raw data (generated)
├── output/                 # CSV results
│   ├── top_songs.csv
│   ├── active_users.csv
│   └── artist_by_week.csv
├── static/
│   └── index.html          # Dashboard HTML
├── requirements.txt        # Python dependencies
├── venv/                   # Virtual environment (ignored)
└── README.md               # This file
```

## Troubleshooting
- **Cassandra Not Running**: Start Cassandra (`cassandra.bat`). Check with `netstat -ano | findstr 9042`.
- **Connection Errors**: Ensure Cassandra is on localhost:9042.
- **Packages Missing**: Run `pip install -r requirements.txt`.
- **Port 5000 Busy**: Edit `app.py` to use `port=5001`.
- **Dashboard Not Loading**: Check browser console; ensure API returns 200.
- **Data Empty**: Re-run `analyze.py` and `load_to_cassandra.py`.

## Why This Project?
- **Easy**: Simple data, basic aggregations, beginner-friendly.
- **Unique**: User behavior analytics in music, uses Cassandra for time-series.
- **Scalable**: Add real Spark/HDFS for larger datasets.
- **Real-World**: Mimics streaming service pipelines (e.g., Spotify analytics).

## License
MIT License. Feel free to contribute!

For questions, open an issue or email [your-email].
