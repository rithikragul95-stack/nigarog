import time
import threading
import random
from .max30102 import MAX30102
from .ds18b20 import DS18B20
from collections import deque
import numpy as np

class SensorManager:
    def __init__(self, db_insert_callback=None):
        self.max30102 = MAX30102()
        self.ds18b20 = DS18B20()
        self.running = False
        self.db_insert_callback = db_insert_callback
        
        # Buffers for moving average
        self.hr_buffer = deque(maxlen=5)
        self.spo2_buffer = deque(maxlen=10)
        self.temp_buffer = deque(maxlen=5)
        
        self.latest_data = {
            'heart_rate': 0,
            'spo2': 0,
            'temperature': 0,
            'status': 'Normal',
            'os': 'Raspberry Pi OS (Bullseye)',
            'device': 'Raspberry Pi 3B+',
            'cpu_load': 15,
            'ram_usage': 40
        }

    def start_monitoring(self):
        self.running = True
        self.thread = threading.Thread(target=self._monitor_loop)
        self.thread.daemon = True
        self.thread.start()

    def stop_monitoring(self):
        self.running = False

    def _monitor_loop(self):
        while self.running:
            # Acquisition
            hr, spo2 = self.max30102.get_data()
            temp = self.ds18b20.read_temp()
            
            # Processing (Moving Average)
            self.hr_buffer.append(hr)
            self.spo2_buffer.append(spo2)
            self.temp_buffer.append(temp)
            
            avg_hr = round(np.mean(self.hr_buffer), 1)
            avg_spo2 = round(np.mean(self.spo2_buffer), 1)
            avg_temp = round(np.mean(self.temp_buffer), 2)
            
            # Status determination (Simple Anomaly Detection)
            status = 'Normal'
            if avg_hr < 60 or avg_hr > 100 or avg_spo2 < 95 or avg_temp > 37.5:
                status = 'Warning'
            if avg_spo2 < 90 or avg_temp > 38.0:
                status = 'Critical'

            self.latest_data = {
                'heart_rate': avg_hr,
                'spo2': avg_spo2,
                'temperature': avg_temp,
                'status': status,
                'os': 'Raspberry Pi OS (Bullseye)',
                'device': 'Raspberry Pi 3B+',
                'cpu_load': round(random.uniform(5, 25), 1),
                'ram_usage': round(random.uniform(30, 45), 1)
            }

            # Storage
            if self.db_insert_callback:
                self.db_insert_callback(avg_hr, avg_spo2, avg_temp)
            
            time.sleep(1) # Collect data every second
