# Performance Monitoring Dashboard with Anomaly Detection

Real-time monitoring system to track performance across 100+ simulated MathWorks products. Uses ML (Isolation Forest) for anomaly detection to flag issues proactively.

## Installation
1. Ensure Python 3.8+ is installed.
2. Run `pip install -r requirements.txt`
3. Run `python setup_project.py` to create the project structure.
4. For C++ data generator: Compile `src/data_generator.cpp` with g++.

## Usage
### Via Python API
```python
from perf_monitor import PerformanceMonitor

monitor = PerformanceMonitor('config.json')
data = monitor.generate_sample_data(num_samples=1000)
data = monitor.train_anomaly_detector(data)
summary = monitor.generate_dashboard_data(data)
monitor.plot_metrics(data)
monitor.export_dashboard_json(summary)
```

### Via CLI
```bash
# Generate data
python perf_monitor_cli.py --generate-data

# Train and detect
python perf_monitor_cli.py --train-model --detect

# Generate plots and dashboard
python perf_monitor_cli.py --plot --dashboard
```

### Dashboard
Open `dashboard.html` in a browser to view interactive JS dashboard.

### C++ Data Generator
Compile and run `src/data_generator` to simulate real-time data feed:
```bash
g++ -o data_gen src/data_generator.cpp
./data_gen > data/raw_metrics.log
```

## Features
- Simulates 100+ products' performance metrics.
- ML-based anomaly detection (Isolation Forest).
- Generates plots and JSON for dashboard.
- JS dashboard for real-time visualization.
- Configurable via JSON.

## Limitations
- Simulated data; integrate with real sources.
- Basic JS dashboard; extend with Chart.js for advanced charts.
- C++ generator is simple; enhance for production.