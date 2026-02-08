import random

class DS18B20:
    def __init__(self):
        self.simulated_temp = 36.6

    def read_temp(self):
        """
        Simulate reading temperature.
        """
        # Drift slightly
        drift = random.uniform(-0.1, 0.1)
        self.simulated_temp += drift
        
        # Keep within realistic bounds
        if self.simulated_temp < 36.0: self.simulated_temp = 36.2
        if self.simulated_temp > 37.8: self.simulated_temp = 37.5
        
        return round(self.simulated_temp, 2)
