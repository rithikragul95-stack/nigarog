import random
import time

class MAX30102:
    def __init__(self):
        self.simulated_hr = 75
        self.simulated_spo2 = 98

    def read_sensor(self):
        """
        Simulate reading from the sensor.
        Returns a tuple: (red, ir)
        """
        # In a real sensor, we'd return raw IR/Red values.
        # Here we just mock it enough so the manager can calculate BPM/SpO2
        # or we can just have a method that returns the calculated values directly for simplicity in the mock.
        return (0, 0) 
        
    def get_data(self):
        """
        Helper for the mock to just return processed values directly
        to avoid implementing complex DSP algorithms in the mock.
        """
        # Drift slightly
        self.simulated_hr += random.choice([-1, 0, 1])
        if self.simulated_hr < 60: self.simulated_hr = 60
        if self.simulated_hr > 100: self.simulated_hr = 100

        self.simulated_spo2 += random.choice([-0.1, 0, 0.1])
        if self.simulated_spo2 > 99: self.simulated_spo2 = 99
        if self.simulated_spo2 < 95: self.simulated_spo2 = 95
        
        return self.simulated_hr, self.simulated_spo2
