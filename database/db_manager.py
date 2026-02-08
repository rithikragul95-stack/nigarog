import sqlite3
import time
import os

DB_NAME = 'database.db'

def init_db():
    """Initialize the database with the readings table."""
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS readings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp REAL,
            heart_rate REAL,
            spo2 REAL,
            temperature REAL
        )
    ''')
    conn.commit()
    conn.close()

def insert_reading(hr, spo2, temp):
    """Insert a new sensor reading."""
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('INSERT INTO readings (timestamp, heart_rate, spo2, temperature) VALUES (?, ?, ?, ?)',
              (time.time(), hr, spo2, temp))
    conn.commit()
    conn.close()

def get_recent_readings(limit=50):
    """Get the most recent readings."""
    conn = sqlite3.connect(DB_NAME)
    # Return row objects to access by column name if needed, though tuple is fine for now
    conn.row_factory = sqlite3.Row 
    c = conn.cursor()
    c.execute('SELECT * FROM readings ORDER BY timestamp DESC LIMIT ?', (limit,))
    rows = c.fetchall()
    conn.close()
    
    # Convert to list of dicts
    result = []
    for row in rows:
        result.append({
            'timestamp': row['timestamp'],
            'heart_rate': row['heart_rate'],
            'spo2': row['spo2'],
            'temperature': row['temperature']
        })
    # Return reversed so it is chronological for graphs
    return result[::-1]
