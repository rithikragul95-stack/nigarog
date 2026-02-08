# NIGAROG

NIGAROG is a Raspberry Pi-based physiological monitoring system designed to acquire, process, and visualize real-time health data (Heart Rate, SpO₂, and Body Temperature).

## Features

- **Real-time Monitoring**:
  - Heart Rate & SpO₂ via MAX30102 (I²C)
  - Body Temperature via DS18B20 (1-Wire)
- **Data Processing**:
  - Moving average filtering for noise reduction.
- **Local Storage**:
  - SQLite database for historical recording.
- **Analytics**:
  - Trend analysis and anomaly detection (threshold-based).
- **Web Dashboard**:
  - Flask-based interface for visualizing live graphs and health status.
- **Alerts**:
  - Audio/Visual alerts (Buzzer/LED) and on-screen warnings.

## Hardware Requirements

- Raspberry Pi 3B+
- MAX30102 Sensor
- DS18B20 Sensor
- Buzzer/LED (optional)

## Software Stack

- **Language**: Python 3
- **Web Framework**: Flask
- **Database**: SQLite
