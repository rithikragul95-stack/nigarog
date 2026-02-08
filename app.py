from flask import Flask, render_template, jsonify
from sensors.manager import SensorManager
from database.db_manager import init_db, insert_reading, get_recent_readings
import atexit

app = Flask(__name__)

# Initialize Database
init_db()

# Initialize Sensor Manager
sensor_manager = SensorManager(db_insert_callback=insert_reading)
sensor_manager.start_monitoring()

def cleanup():
    sensor_manager.stop_monitoring()

atexit.register(cleanup)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/data')
def get_data():
    return jsonify(sensor_manager.latest_data)

@app.route('/api/history')
def get_history():
    data = get_recent_readings()
    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=True, port=5000, use_reloader=False) 
    # use_reloader=False to prevent double sensor threads
